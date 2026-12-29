import D4Bridge.GraphLimit
import XuGap.RowAssembly

/-! Recover every smooth vector from every inverse energy weight by summing the lifted spectral bands. The domain is the original rapid domain. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
def bandLift (J : JointSpectrum H) (m : ℕ) (x : H) (j : ℕ) :=
  J.powerCut m (↑(j+1:ℕ)) (J.resolution.band j x)

theorem band_cancel (J : JointSpectrum H) (m : ℕ) (x : H) (j : ℕ) :
    J.damp m (bandLift J m x j) = J.resolution.band j x := by
  rw [bandLift,← ContinuousLinearMap.mul_apply,J.damp_cancel _ (by positivity),
    J.intervals (j+1) (Nat.succ_pos _)]
  simp [UnitResolution.slice,ContinuousLinearMap.sum_apply,J.resolution.diagonal]

theorem band_lifts [CompleteSpace H] (J : JointSpectrum H) (m : ℕ)
    (x : J.resolution.smooth) : Summable (bandLift J m x) := by
  obtain ⟨C,hC⟩ := x.property (m+2)
  apply Summable.of_norm_bounded _ (square_weight_sum.mul_left ((2:ℝ)^m * C))
  intro j
  refine ((J.powerCut m _).le_of_opNorm_le (J.power_cost m (by positivity)) _).trans ?_
  have h : (1+(↑(j+1:ℕ):ℝ))^m ≤ ((2:ℝ)*(1+j))^m := by
    apply pow_le_pow_left₀ (by positivity)
    push_cast
    linarith [(Nat.cast_nonneg (α := ℝ) j)]
  refine (mul_le_mul_of_nonneg_right h (norm_nonneg _)).trans ?_
  rw [← mul_div_assoc,mul_one,le_div_iff₀ (by positivity)]
  apply le_trans _ (mul_le_mul_of_nonneg_left (hC j) (by positivity : 0 ≤ (2:ℝ)^m))
  rw [mul_pow,pow_add]
  exact le_of_eq (by ring)

theorem lift_smooth [CompleteSpace H] (J : JointSpectrum H) (m : ℕ)
    (x : J.resolution.smooth) : ∃ u, J.damp m u = (x:H) := by
  refine ⟨∑' j, bandLift J m x j,?_⟩
  have h := ((band_lifts J m x).hasSum.mapL (J.damp m)).tendsto_sum_nat
  simp only [Function.comp_apply,band_cancel] at h
  exact tendsto_nhds_unique h (J.resolution.exhaustive x)

#print axioms XuGap.NativeSchwartz.bandLift
#print axioms XuGap.NativeSchwartz.band_cancel
#print axioms XuGap.NativeSchwartz.band_lifts
#print axioms XuGap.NativeSchwartz.lift_smooth
end XuGap.NativeSchwartz

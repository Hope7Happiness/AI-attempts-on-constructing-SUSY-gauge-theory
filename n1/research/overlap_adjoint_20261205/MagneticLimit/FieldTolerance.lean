import FieldControl
import WideDelay

/-!
# A single widening radius for the prescribed probes and tolerance
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators
set_option maxHeartbeats 1200000
set_option maxRecDepth 4000

open Finset
open XuGap.ActualFiniteSU2OverlapU01 (Config Site Op Slot SU2 advance coord)
open XuGap.ActualMagneticSignedPaths (Step stepVector opposite stepVector_opposite opposite_opposite)
open XuGap.ActualNativeTorusWeight (torusShift torusShift_add torusShift_zero)
open XuGap.ActualNativeSpinColorLift
open XuGap.ActualMagneticPathTransport (displacement)
open XuGap.ActualNativeFinitePath (gridPath)
open XuGap.ActualNativeHaarWeights (Index indexLength)
open XuGap.MagneticSpin947 (Spin)
open XuGap.ActualNativeBandKernel (KOp KOp_weighted_summable KOp_weighted_uniform)
variable {n : ℕ} [NeZero n] {A : Config n} {δ D B C r : ℝ} {u v : Fields n}
open XuGap.NativePTransitions947 (Vec)
open XuGap.MagneticMixedDerivatives947 (e)
variable {m : ℕ} [NeZero m] {ε : ℝ}
open Module Submodule
variable {s : Selection} {K : ℕ} {F : Op n} {G : Op (n*m)}
open MeasureTheory Filter Topology
open XuGap.NativeGridCells947 (Position corner gridCell unitCell unitMeasure gridCell_cover
  gridCell_corner_distance gridCell_subset unitMeasure_probability)
open XuGap.NativeGridStep947 (step step_on_cell step_memLp step_norm_sq_integral)
local instance : IsProbabilityMeasure unitMeasure := unitMeasure_probability
variable {x y : CellSpace}
open scoped ComplexConjugate
open scoped ENNReal
variable {h k : C(UnitBox,ℝ)}
open Matrix
open XuGap.ActualMagneticGraphBound XuGap.ActualMagneticGraphClosure
variable {d : Band A B} {β : ℝ}
open XuGap.MagneticFock947
open XuGap.ActualNativePhysicalSignMatrix (FullIndex)
variable {p : PatchChoice} {W : ℝ}
open XuGap.MagneticMixedDerivatives947 (MagCoord)
variable {ρ : ℝ} {M : ℕ}
theorem choose_read_error (D : ℝ) (p : 0 < ε) :
    ∃ δ : ℝ, 0 < δ ∧ 7*δ < 1 ∧ pairError δ D (14*δ) < ε := by
  have a : Continuous (fun t : ℝ => pairError t D (14*t)) := by
    unfold pairError
    fun_prop
  have b : Tendsto (fun j : ℕ => pairError (1/(j:ℝ)) D (14*(1/(j:ℝ)))) atTop (𝓝 0) := by
    simpa only [Function.comp_def,mul_zero,show pairError 0 D 0 = 0 by unfold pairError;ring]
      using (a.tendsto 0).comp tendsto_one_div_atTop_nhds_zero_nat
  obtain ⟨i,c,d⟩ := ((eventually_gt_atTop 7).and (b.eventually (gt_mem_nhds p))).exists
  have j : 0 < i := by omega
  have v : (7:ℝ) < i := by exact_mod_cast c
  exact ⟨1/(i:ℝ),by positivity,by rw [←mul_div_assoc,mul_one,div_lt_one (by positivity)];exact v,d⟩

theorem choose_ball_radius (s : Selection) (z : 0 < δ) :
    ∃ M : ℕ, 0 < M ∧ narrow s (M:ℝ)⁻¹ ∧ (1536/s.ε)*meshSlope*(M:ℝ)⁻¹ < δ/2 := by
  obtain ⟨K,a,b⟩ := narrow_exists s
  have u := (tendsto_natCast_atTop_atTop (R:=ℝ)).inv_tendsto_atTop.const_mul
    ((1536/s.ε)*meshSlope)
  rw [mul_zero] at u
  obtain ⟨M,v,p⟩ := ((eventually_ge_atTop K).and
    (u.eventually (gt_mem_nhds (half_pos z)))).exists
  have m := a.trans_le v
  have y : (M:ℝ)⁻¹ ≤ (K:ℝ)⁻¹ :=
    by
      rw [←one_div,←one_div]
      exact one_div_le_one_div_of_le (by exact_mod_cast a) (Nat.cast_le.mpr v)
  have r := slope_positive
  have l := flatPrice_pos
  exact ⟨M,m,⟨by positivity,(mul_le_mul_of_nonneg_left y (by positivity)).trans b.2.1,
    (mul_le_mul_of_nonneg_left y (by positivity)).trans b.2.2⟩,p⟩

theorem ball_tolerance (s : Selection) (C : ℝ) (q : 0 ≤ C) (h k : C(UnitBox,ℝ))
    (p : 0 < ε) :
    ∃ M : ℕ, 0 < M ∧ narrow s (M:ℝ)⁻¹ ∧ ∃ δ : ℝ, 7*δ < 1 ∧
      pairError δ (max ‖h‖ ‖k‖) (14*δ) < ε ∧
      ∀ᶠ n : ℕ in atTop, resolves n h δ ∧ resolves n k δ ∧
        readRate s (meshCost C (M:ℝ)⁻¹ n)*(n:ℝ)⁻¹ ≤ δ := by
  obtain ⟨t,a,b,g⟩ := choose_read_error (max ‖h‖ ‖k‖) p
  obtain ⟨M,m,d,u⟩ := choose_ball_radius s a
  have v := (tendsto_natCast_atTop_atTop (R:=ℝ)).inv_tendsto_atTop.const_mul
    (readRate s (fineCost*uniform_color.choose*C))
  rw [mul_zero] at v
  refine ⟨M,m,d,t,b,g,?_⟩
  filter_upwards [resolves_late h a,resolves_late k a,eventually_gt_atTop 0,
    v.eventually (gt_mem_nhds (half_pos a))] with n h₀ k₀ e r₀
  haveI : NeZero n := ⟨e.ne'⟩
  refine ⟨h₀,k₀,?_⟩
  rw [ball_rate s _ _ q d.1.le]
  exact (add_le_add r₀.le u.le).trans_eq (add_halves t)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.choose_read_error
#print axioms XuGap.MagneticGrid.choose_ball_radius
#print axioms XuGap.MagneticGrid.ball_tolerance

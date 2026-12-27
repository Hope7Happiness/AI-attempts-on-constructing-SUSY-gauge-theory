import XuGap.TimeShift

/-!
# Two orders of time smearing

For a compact average followed by a transfer cutoff, either factor
can approach a point. The fixed factor supplies the derivatives
needed for summing all intermediate energy intervals.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap
variable {D H : Type*} [AddCommGroup D] [Module ℂ D]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H] {E : EnergyPieces D H}
variable {m : ℕ} {C : ℝ} {T S : TimeField E m C}

def timeBlock (T : TimeField E m C) (f : TimeTest) (j k : ℕ) : H →L[ℂ] H :=
  ∫ t, f t • T.block j k t

structure TimeAverageOf (S T : TimeField E m C) (f : TimeTest) : Prop where
  mass : (∫ t, f t) = 1
  flow : S.flow = T.flow
  translate : ∀ j k t, S.block j k t = ∫ h, f h • T.block j k (h+t)

variable [CompleteSpace H] {f : TimeTest}

omit [CompleteSpace H] in
theorem TimeAverageOf.zero (a : TimeAverageOf S T f) (j k : ℕ) :
    S.block j k 0 = timeBlock T f j k := by
  simp only [a.translate j k 0,add_zero,timeBlock]

theorem TimeAverageOf.block_difference (a : TimeAverageOf S T f) (j k : ℕ) (t : ℝ) :
    ‖S.block j k t - T.block j k t‖ ≤
      (2*C*timeMoment f) * (1+(j:ℝ)+k)^(m+1) := by
  rw [a.translate]
  refine (timeMoment_error f a.mass
    (smear_integrable volume f ((T.cont j k).comp (continuous_id.add continuous_const))
      (U := fun h => T.block j k (h+t)) (fun h => T.point j k (h+t)))
    (T.block j k t) (2*C*(1+(j:ℝ)+k)^(m+1))
      (fun h => by rw [add_comm h t]; exact T.shift_bound j k t h)).trans_eq ?_
  ring

def momentConstant (N : ℕ) (C : ℝ) : ℝ :=
  3^N * weightIntegral (volume : Measure ℝ) * (2*C)

theorem momentConstant_nonneg (N : ℕ) (hc : 0 ≤ C) : 0 ≤ momentConstant N C := by
  have h := weightIntegral_nonneg (volume : Measure ℝ)
  unfold momentConstant
  positivity

theorem TimeAverageOf.outer_bound (a : TimeAverageOf S T f) (g : TimeTest) (j k N : ℕ) :
    ‖timeBlock S g j k - timeBlock T g j k‖ ≤
    momentConstant N C * (1+(j:ℝ)+k)^(m+1) / (1+|(j:ℝ)-k|)^N *
      (blockTest volume (1:ℝ) N g * timeMoment f) := by
  have diff (x : ℝ) : HasLineDerivAt ℝ (fun t => S.block j k t - T.block j k t)
      (timeAction 1 (T.flow j) (T.flow k) (S.block j k x - T.block j k x)) x 1 := by
    have h := S.derivative j k x
    rw [a.flow] at h
    rw [map_sub]
    exact HasDerivAt.sub h (T.derivative j k x)
  unfold timeBlock
  rw [← integral_sub (smear_integrable volume g (S.cont j k) (S.point j k))
    (smear_integrable volume g (T.cont j k) (T.point j k))]
  simp_rw [← smul_sub]
  refine (unit_smear volume g N (m+1) (T.unit j) (T.unit k)
    ((S.cont j k).sub (T.cont j k)) (a.block_difference j k) diff).trans_eq ?_
  unfold momentConstant
  ring

theorem TimeAverageOf.inner_shift (a : TimeAverageOf S T f) (j k N : ℕ) (t : ℝ) :
    ‖S.block j k t - S.block j k 0‖ ≤
    (momentConstant N C * (1+(j:ℝ)+k)^(m+1) / (1+|(j:ℝ)-k|)^N *
      blockTest volume (1:ℝ) N f) * ‖t‖ := by
  have diff (x : ℝ) : HasLineDerivAt ℝ (fun s => T.block j k (s+t) - T.block j k s)
      (timeAction 1 (T.flow j) (T.flow k) (T.block j k (x+t) - T.block j k x)) x 1 := by
    rw [map_sub]
    unfold HasLineDerivAt
    simp only [add_right_comm x _ t]
    exact HasDerivAt.sub (T.derivative j k (x+t)) (T.derivative j k x)
  have hm (s : ℝ) : ‖T.block j k (s+t) - T.block j k s‖ ≤
      (2*C*‖t‖)*(1+(j:ℝ)+k)^(m+1) := (T.shift_bound j k s t).trans_eq (by ring)
  have hc : Continuous (fun s => T.block j k (s+t)) :=
    (T.cont j k).comp (continuous_id.add continuous_const)
  rw [a.zero,a.translate,timeBlock,← integral_sub
    (smear_integrable volume f hc (fun s => T.point j k (s+t)))
    (smear_integrable volume f (T.cont j k) (T.point j k))]
  simp_rw [← smul_sub]
  refine (unit_smear volume f N (m+1) (T.unit j) (T.unit k) (hc.sub (T.cont j k)) hm diff).trans_eq ?_
  unfold momentConstant
  ring

theorem TimeAverageOf.inner_bound (a : TimeAverageOf S T f) (g : TimeTest)
    (hm : (∫ t, g t) = 1) (j k N : ℕ) :
    ‖timeBlock S g j k - timeBlock T f j k‖ ≤
    momentConstant N C * (1+(j:ℝ)+k)^(m+1) / (1+|(j:ℝ)-k|)^N *
      (blockTest volume (1:ℝ) N f * timeMoment g) := by
  rw [← a.zero,← mul_assoc]
  exact timeMoment_error g hm (smear_integrable volume g (S.cont j k) (S.point j k))
    _ _ (a.inner_shift j k N)

#print axioms XuGap.TimeAverageOf.zero
#print axioms XuGap.TimeAverageOf.block_difference
#print axioms XuGap.momentConstant_nonneg
#print axioms XuGap.TimeAverageOf.outer_bound
#print axioms XuGap.TimeAverageOf.inner_shift
#print axioms XuGap.TimeAverageOf.inner_bound

end XuGap

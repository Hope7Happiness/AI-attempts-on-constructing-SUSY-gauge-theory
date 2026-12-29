import D4Bridge.GraphLifts
import XuGap.PairSlice

/-! Apply the energy identity to different left and right cutoffs. The mixed corner is obtained from one large energy by compression, without a cutoff inside the field. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable [CompleteSpace H] {m : ℕ} {D : H →L[ℂ] H} {A : CoreField J.resolution.smooth}
    {x y : J.resolution.smooth} {u v : H}
theorem pair_weights {e : ℝ} (he : 0 < e) (f : ℝ)
    (hr : ∀ c, 0 < c → J.restore m D c = A.corner physicalUnit c)
    (hu : J.damp m u = (x:H)) (hv : J.damp m v = (y:H)) :
    ⟪J.cut e (x:H),(A.act ((J.input f).includeBand (y:H)) : H)⟫_ℂ =
    ⟪J.cut e u,D (J.cut f v)⟫_ℂ := by
  let r := max e f
  have h₁ : e ≤ r := le_max_left _ _
  have h₂ : f ≤ r := le_max_right _ _
  have hp := he.trans_le h₁
  have h : J.lower m (A.corner physicalUnit r) = compressed (J.cut r) D := by
    rw [← hr _ hp,J.lower_restore _ _ hp]
  have a : ⟪J.cut e u,compressed (J.cut r) D (J.cut f v)⟫_ℂ = ⟪J.cut e u,D (J.cut f v)⟫_ℂ := by
    rw [compressed,ContinuousLinearMap.mul_apply,ContinuousLinearMap.mul_apply,
      ← (J.cut_band r).hermitian,← ContinuousLinearMap.mul_apply (J.cut r),J.larger _ _ h₁,
      ← ContinuousLinearMap.mul_apply (J.cut r),J.larger _ _ h₂]
  rw [← a,← h,J.lower_eq,ContinuousLinearMap.mul_apply,ContinuousLinearMap.mul_apply,
    ← damp_inner,← ContinuousLinearMap.mul_apply (J.damp m),(J.damp_cut m e).eq,
    ← ContinuousLinearMap.mul_apply (J.damp m),(J.damp_cut m f).eq,
    ContinuousLinearMap.mul_apply,ContinuousLinearMap.mul_apply,hu,hv,A.corner_value,
    show (physicalUnit:ℝ) = 1 by rfl,mul_one,J.include_twice h₁,J.include_twice h₂]
  rfl

#print axioms XuGap.NativeSchwartz.pair_weights
end XuGap.NativeSchwartz

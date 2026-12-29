import D4Bridge.RapidGraph

/-! Bounds on the product of two closed unit balls give the operator norm, including the trivial Hilbert space. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
theorem ball_normalize (u : H) (hu : u ≠ 0) :
    ‖((‖u‖ : ℂ)⁻¹) • u‖ ≤ 1 := by
  rw [norm_smul,norm_inv,Complex.norm_real,Real.norm_of_nonneg (norm_nonneg u),
    inv_mul_cancel₀ (norm_ne_zero_iff.mpr hu)]

theorem ball_forms (D : H →L[ℂ] H) {b : ℝ} (hb : 0 ≤ b)
    (h : ∀ x y : H, ‖x‖ ≤ 1 → ‖y‖ ≤ 1 → ‖⟪x,D y⟫_ℂ‖ ≤ b) : ‖D‖ ≤ b := by
  apply D.opNorm_le_bound hb
  intro y
  by_cases hy : y = 0
  · simp [hy]
  by_cases hd : D y = 0
  · rw [hd,norm_zero]
    exact mul_nonneg hb (norm_nonneg _)
  have a := h _ _ (ball_normalize _ hd) (ball_normalize _ hy)
  rw [map_smul,inner_smul_left,inner_smul_right,norm_mul,Complex.norm_conj,norm_inv,Complex.norm_real,
    Real.norm_of_nonneg (norm_nonneg _),norm_mul,norm_inv,Complex.norm_real,
    Real.norm_of_nonneg (norm_nonneg _),inner_self_eq_norm_sq_to_K] at a
  simp only [norm_pow,RCLike.norm_ofReal,abs_of_nonneg (norm_nonneg _)] at a
  have he : ‖D y‖⁻¹ * (‖y‖⁻¹ * ‖D y‖^2) = ‖D y‖ / ‖y‖ := by
    have hdy := norm_ne_zero_iff.mpr hd
    have hyy := norm_ne_zero_iff.mpr hy
    field_simp
    ring
  rw [he,div_le_iff₀ (norm_pos_iff.mpr hy)] at a
  exact a

#print axioms XuGap.NativeSchwartz.ball_normalize
#print axioms XuGap.NativeSchwartz.ball_forms
end XuGap.NativeSchwartz

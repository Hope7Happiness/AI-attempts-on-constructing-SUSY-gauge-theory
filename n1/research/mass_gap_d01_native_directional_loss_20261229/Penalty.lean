import Residual

/-!
# Sharp observations in the kernel and with a quadratic penalty

u is the low part and w the orthogonal remainder. The map is
a contraction on the whole space. The lower bound is only
needed at the low part. All formulas are homogeneous.
-/
noncomputable section
open scoped InnerProductSpace
namespace Overlap.Direction

variable {H K : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
  [NormedAddCommGroup K] [InnerProductSpace ℝ K]

theorem norm_scaled (a : ℝ) (v : H) :
    ‖a • v‖ ^ 2 = a^2 * ‖v‖^2 := by
  rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]

theorem two_components (N : H →ₗ[ℝ] K) (hc : ∀ v, ‖N v‖ ≤ ‖v‖)
    (u w : H) (hw : ⟪u,w⟫_ℝ = 0) (r d : ℝ) :
    ‖r • N u - d • N w‖^2 ≤ r^2 * ‖u‖^2 + d^2 * ‖w‖^2 := by
  have h := pow_le_pow_left₀ (norm_nonneg _) (hc (r • u - d • w)) 2
  rw [map_sub, map_smul, map_smul] at h
  calc
    _ ≤ ‖r • u - d • w‖^2 := h
    _ = _ := by
      rw [norm_sub_sq_real, norm_scaled, norm_scaled, real_inner_smul_left,
        real_inner_smul_right, hw]
      ring

theorem in_kernel (N : H →ₗ[ℝ] K) (hc : ∀ v, ‖N v‖ ≤ ‖v‖)
    (u w : H) (hw : ⟪u,w⟫_ℝ = 0) (η : ℝ) (hη : 0 ≤ η)
    (h : (1-η) * ‖u‖^2 ≤ ‖N u‖^2) (hz : N (u+w) = 0) :
    (1-η) * ‖u+w‖^2 ≤ ‖w‖^2 := by
  rw [norm_add_sq_real, hw, mul_zero, add_zero]
  by_cases he : ‖u‖^2 = 0
  · rw [he, zero_add]
    linarith [mul_nonneg hη (sq_nonneg ‖w‖)]
  have hp : 0 < ‖u‖^2 := lt_of_le_of_ne (sq_nonneg _) (Ne.symm he)
  have hk : N w = -N u := by rw [map_add] at hz; exact eq_neg_of_add_eq_zero_right hz
  have hl := two_components N hc u w hw (‖w‖^2) (‖u‖^2)
  rw [hk, smul_neg, sub_neg_eq_add, ← add_smul, norm_scaled] at hl
  apply le_of_mul_le_mul_left _ (show 0 < (‖w‖^2+‖u‖^2)*‖u‖^2 by positivity)
  linarith [mul_le_mul_of_nonneg_left h (sq_nonneg (‖w‖^2+‖u‖^2))]

theorem square_completion (U W : K) (c q η : ℝ) :
    let d := q+c*η
    let r := c*(1-η)
    c*d^2*‖U+W‖^2 + q*‖r • U - d • W‖^2 =
    c*q*(q+c)*‖U‖^2 + (q+c)*‖(c*η) • U + d • W‖^2 := by
  dsimp only
  simp only [norm_add_sq_real, norm_sub_sq_real, norm_scaled, real_inner_smul_left,
    real_inner_smul_right]
  ring

theorem soft_bound (N : H →ₗ[ℝ] K) (hc : ∀ v, ‖N v‖ ≤ ‖v‖)
    (u w : H) (hw : ⟪u,w⟫_ℝ = 0) (η : ℝ) (hη : 0 ≤ η)
    (h : (1-η) * ‖u‖^2 ≤ ‖N u‖^2) (c q : ℝ) (hc' : 0 ≤ c) (hq : 0 < q) :
    c*q*(1-η)*‖u‖^2 ≤ (q+c*η)*(q*‖w‖^2+c*‖N (u+w)‖^2) := by
  let d := q+c*η
  let r := c*(1-η)
  have hd : 0 < d := by unfold d; positivity
  have he : c*d^2*‖N u+N w‖^2 + q*‖r • N u - d • N w‖^2 =
      c*q*(q+c)*‖N u‖^2 + (q+c)*‖(c*η) • N u + d • N w‖^2 :=
    square_completion (N u) (N w) c q η
  have hv := mul_le_mul_of_nonneg_left (two_components N hc u w hw r d) hq.le
  have hu := mul_le_mul_of_nonneg_left h (show 0 ≤ c*q*(q+c) by positivity)
  have hp := mul_nonneg (show 0 ≤ q+c by positivity)
    (sq_nonneg ‖(c*η) • N u + d • N w‖)
  rw [map_add]
  apply le_of_mul_le_mul_left _ hd
  unfold r d at *
  linarith only [he, hv, hu, hp]

theorem penalized_gap (N : H →ₗ[ℝ] K) (hc : ∀ v, ‖N v‖ ≤ ‖v‖)
    (u w : H) (hw : ⟪u,w⟫_ℝ = 0) (η : ℝ) (hη : 0 ≤ η)
    (h : (1-η) * ‖u‖^2 ≤ ‖N u‖^2) (a c s : ℝ) (hc' : 0 ≤ c) (hs : s < a)
    (root : a*c*η ≤ (a-s)*(c-s)) :
    s*‖u+w‖^2 ≤ a*‖w‖^2 + c*‖N (u+w)‖^2 := by
  have hq : 0 < a-s := sub_pos.mpr hs
  have h1 := soft_bound N hc u w hw η hη h c (a-s) hc' hq
  have h2 := mul_le_mul_of_nonneg_right root (sq_nonneg ‖u‖)
  rw [norm_add_sq_real,hw]
  apply le_of_mul_le_mul_left _ (show 0 < a-s+c*η by positivity)
  linarith only [h1,h2]

#print axioms Overlap.Direction.norm_scaled
#print axioms Overlap.Direction.two_components
#print axioms Overlap.Direction.in_kernel
#print axioms Overlap.Direction.square_completion
#print axioms Overlap.Direction.soft_bound
#print axioms Overlap.Direction.penalized_gap

end Overlap.Direction

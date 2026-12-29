import Penalty
import Mathlib.Analysis.Complex.Basic

/-!
# Joint lower bounds from pairs of scalar readings

The Fourier reduction supplies the scalar readings for
each of the charged and neutral characters separately.
-/
noncomputable section
namespace Overlap.Direction

theorem paired_norm (a b x y : ℂ) (ha : ‖a‖ ≤ 1) (hb : ‖b‖ ≤ 1) :
    ‖a*x - b*y‖^2 ≤ 2*(‖x‖^2+‖y‖^2) := by
  have h : ‖a*x - b*y‖ ≤ ‖x‖+‖y‖ := by
    refine (norm_sub_le _ _).trans ?_
    rw [norm_mul,norm_mul]
    exact add_le_add (mul_le_of_le_one_left (norm_nonneg _) ha)
      (mul_le_of_le_one_left (norm_nonneg _) hb)
  linarith [pow_le_pow_left₀ (norm_nonneg _) h 2, sq_nonneg (‖x‖-‖y‖)]

theorem paired_frame (a b c d g h : ℂ)
    (ha : ‖a‖ ≤ 1) (hb : ‖b‖ ≤ 1) (hc : ‖c‖ ≤ 1) (hd : ‖d‖ ≤ 1) :
    ‖a*d-c*b‖^2 * (‖g‖^2 + ‖h‖^2) ≤ 4*(‖a*g+b*h‖^2 + ‖c*g+d*h‖^2) := by
  have h₁ := paired_norm d b (a*g+b*h) (c*g+d*h) hd hb
  have h₂ := paired_norm a c (c*g+d*h) (a*g+b*h) ha hc
  rw [show d*(a*g+b*h)-b*(c*g+d*h) = (a*d-c*b)*g by ring, norm_mul, mul_pow] at h₁
  rw [show a*(c*g+d*h)-c*(a*g+b*h) = (a*d-c*b)*h by ring, norm_mul, mul_pow] at h₂
  linarith

theorem sector_det (a b c d z : ℂ) (P : ℝ) (hP : 0 ≤ P)
    (ha : ‖a‖ = 1) (hc : ‖c‖ = 1) (hs : 3/4 ≤ ‖a-c‖) (hz : 3*P/8 ≤ ‖z‖)
    (hb : ‖b-z‖ ≤ P/10) (hd : ‖d-z‖ ≤ P/10) :
    P/16 ≤ ‖a*d-c*b‖ := by
  have h₀ : (a-c)*z = (a*d-c*b) - (a*(d-z)-c*(b-z)) := by ring
  have ht : ‖(a-c)*z‖ ≤ ‖a*d-c*b‖ + (‖a*(d-z)‖+‖c*(b-z)‖) := by
    rw [h₀]
    exact (norm_sub_le _ _).trans (add_le_add le_rfl (norm_sub_le _ _))
  rw [norm_mul, norm_mul a, norm_mul c, ha, hc] at ht
  have hu := mul_le_mul hs hz (show 0 ≤ 3*P/8 by positivity) (norm_nonneg _)
  linarith

theorem spline_constants :
    (1+(48:ℝ)/2187)^4 - 1 < 1/10 ∧ (2187:ℝ)/4096 < 5/8 ∧
    (2:ℝ)/2187 < 1/3-1/4096 := by norm_num

theorem disjoint_pairs {ι : Type*} (pairs : Finset ι)
    (a b c d : ι → ℂ) (g h : ℂ) (s : ℝ) (hs : 0 ≤ s)
    (ha : ∀ i ∈ pairs, ‖a i‖ ≤ 1) (hb : ∀ i ∈ pairs, ‖b i‖ ≤ 1)
    (hc : ∀ i ∈ pairs, ‖c i‖ ≤ 1) (hd : ∀ i ∈ pairs, ‖d i‖ ≤ 1)
    (he : ∀ i ∈ pairs, s ≤ ‖a i*d i-c i*b i‖) :
    (pairs.card : ℝ) * (s^2 * (‖g‖^2 + ‖h‖^2)) ≤
      4 * ∑ i ∈ pairs, (‖a i*g + b i*h‖^2 + ‖c i*g + d i*h‖^2) := by
  rw [← nsmul_eq_mul, ← Finset.sum_const, Finset.mul_sum]
  refine Finset.sum_le_sum ?_
  intro i hi
  exact (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hs (he i hi) 2)
    (show 0 ≤ ‖g‖^2 + ‖h‖^2 by positivity)).trans
      (paired_frame _ _ _ _ g h (ha i hi) (hb i hi) (hc i hi) (hd i hi))

#print axioms Overlap.Direction.paired_norm
#print axioms Overlap.Direction.paired_frame
#print axioms Overlap.Direction.sector_det
#print axioms Overlap.Direction.spline_constants
#print axioms Overlap.Direction.disjoint_pairs

end Overlap.Direction

import ScatterContrast

/-!
# The two-step transition and half the first transition dominate independent sampling
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped BigOperators
open Finset
set_option maxHeartbeats 1250000
variable {ι : Type*} [Fintype ι] {W : ι → ι → ℝ}

theorem row_product_step {T p q r a b c : ℝ} (t : 0 ≤ T) (u : 0 < p) (v : 0 < q)
    (w : 0 < r) (h : T*(q*a-p*b)^2 ≤ 2*p*q*c*r^2) :
    2*T*(q*a+p*b) ≤ T*c*r + 2*T^2*(a*b/r) + 2*p*q*r := by
  apply le_of_mul_le_mul_right _ (show 0 < 2*p*q*r by positivity)
  rw [show (T*c*r + 2*T^2*(a*b/r) + 2*p*q*r)*(2*p*q*r) =
    2*T*c*r^2*p*q+4*T^2*a*b*p*q+4*(p*q*r)^2 by field_simp;ring]
  nlinarith only [mul_le_mul_of_nonneg_left h t,sq_nonneg (T*(q*a+p*b)-2*p*q*r)]

def viaSite (W : ι → ι → ℝ) (i j k : ι) := W i k * W j k / oneEnd W k

theorem via_nonneg (s : PairSign W) (i j k : ι) : 0 ≤ viaSite W i j k :=
  div_nonneg (mul_nonneg (s.pos i k) (s.pos j k)) (end_nonneg s.pos k)

theorem end_zero (s : PairSign W) {k : ι} (h : oneEnd W k = 0) (i : ι) : W i k = 0 := by
  rw [s.sym]
  exact le_antisymm ((end_dominates s.pos k i).1.trans_eq h) (s.pos _ _)

theorem product_step (s : PairSign W) {i j : ι} (p : 0 < oneEnd W i) (q : 0 < oneEnd W j)
    (k : ι) :
    2*bothEnds W*(oneEnd W j*W i k + oneEnd W i*W j k) ≤
      bothEnds W*W i j*oneEnd W k + 2*bothEnds W^2*viaSite W i j k +
        2*oneEnd W i*oneEnd W j*oneEnd W k := by
  rcases (end_nonneg s.pos k).eq_or_lt with a|a
  · simp [viaSite,←a,end_zero s a.symm]
  exact row_product_step (ends_nonneg s.pos) p q a (row_difference s i j k a)

theorem independent_step (s : PairSign W) (i j : ι) :
    2*oneEnd W i*oneEnd W j ≤ bothEnds W*(W i j + 2*∑ k, viaSite W i j k) := by
  have nn := mul_nonneg (ends_nonneg s.pos) (add_nonneg (s.pos i j)
    (mul_nonneg (by norm_num : (0:ℝ) ≤ 2) (sum_nonneg (s:=univ) fun k _ => via_nonneg s i j k)))
  rcases (end_nonneg s.pos i).eq_or_lt with a|a
  · rw [←a,mul_zero,zero_mul]; exact nn
  rcases (end_nonneg s.pos j).eq_or_lt with b|b
  · rw [←b,mul_zero]; exact nn
  have p := a.trans_le (end_dominates s.pos i i).2
  have h := sum_le_sum (s:=univ) fun k _ => product_step s a b k
  simp only [sum_add_distrib,←mul_sum] at h
  apply le_of_mul_le_mul_left _ p
  change 2*bothEnds W*(oneEnd W j*oneEnd W i + oneEnd W i*oneEnd W j) ≤
      bothEnds W*W i j*bothEnds W + 2*bothEnds W^2*(∑ k, viaSite W i j k) +
        2*oneEnd W i*oneEnd W j*bothEnds W at h
  nlinarith only [h]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.row_product_step
#print axioms XuGap.MagneticGrid.via_nonneg
#print axioms XuGap.MagneticGrid.end_zero
#print axioms XuGap.MagneticGrid.product_step
#print axioms XuGap.MagneticGrid.independent_step

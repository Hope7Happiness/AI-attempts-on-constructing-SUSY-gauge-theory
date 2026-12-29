import ScatterForm

/-!
# Covariance for the difference of two conditioned rows
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped BigOperators
open Finset
set_option maxHeartbeats 1250000
variable {ι : Type*} [Fintype ι] {W : ι → ι → ℝ}

theorem centered_square_bound (s : PairSign W) (f g : ι → ℝ)
    (e : siteForm W f 1 = 0) (t : 0 < bothEnds W) (p : 0 < siteForm W g 1)
    (h : 0 ≤ siteForm W g g) :
    bothEnds W * siteForm W f g ^ 2 ≤ -siteForm W f f * siteForm W g 1 ^ 2 := by
  let a := siteForm W g 1
  let b := siteForm W f g
  let T := bothEnds W
  have r := s.cov (fun i => a^2*f i + (T*b)*g i)
  rw [form_square s.sym,form_comb,e,mul_zero,zero_add] at r
  have z : 0 ≤ T * ((T*b)^2 * siteForm W g g) :=
    mul_nonneg t.le (mul_nonneg (sq_nonneg _) h)
  apply le_of_mul_le_mul_left _ (show 0 < T*a^2 from mul_pos t (sq_pos_of_pos p))
  dsimp only [a,b,T] at *
  nlinarith only [r,z]

theorem row_difference (s : PairSign W) (i j k : ι) (p : 0 < oneEnd W k) :
    bothEnds W * (oneEnd W j * W i k - oneEnd W i * W j k)^2 ≤
      2 * oneEnd W i * oneEnd W j * W i j * oneEnd W k ^ 2 := by
  classical
  let f := fun x => oneEnd W j * (Pi.single i (1:ℝ) : ι → ℝ) x + -oneEnd W i * (Pi.single j (1:ℝ) : ι → ℝ) x
  have h : siteForm W f 1 = 0 := by
    unfold f
    rw [form_comb,form_basis_one,form_basis_one]
    ring
  have t := p.trans_le (end_dominates s.pos k k).2
  have u := centered_square_bound s f (Pi.single k 1) h t
    (by rwa [form_basis_one]) (by rw [form_basis_eq];exact s.pos k k)
  unfold f at u
  rw [form_square s.sym,form_comb,form_basis_one,form_basis_eq,form_basis_eq,form_basis_eq,
    form_basis_eq,form_basis_eq] at u
  have a := mul_nonneg (mul_nonneg (sq_nonneg (oneEnd W j)) (s.pos i i)) (sq_nonneg (oneEnd W k))
  have b := mul_nonneg (mul_nonneg (sq_nonneg (oneEnd W i)) (s.pos j j)) (sq_nonneg (oneEnd W k))
  nlinarith only [u,a,b]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.centered_square_bound
#print axioms XuGap.MagneticGrid.row_difference

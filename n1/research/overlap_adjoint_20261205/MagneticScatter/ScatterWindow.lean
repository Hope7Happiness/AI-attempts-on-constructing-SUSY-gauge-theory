import ScatterForm

/-!
# Covariance survives a common nonnegative source window
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped BigOperators
open Finset
set_option maxHeartbeats 1250000
variable {ι : Type*} [Fintype ι] {W : ι → ι → ℝ}

def windowPair (W : ι → ι → ℝ) (h : ι → ℝ) (i j : ι) := h i*h j*W i j

theorem window_form (W : ι → ι → ℝ) (h f g : ι → ℝ) :
    siteForm (windowPair W h) f g = siteForm W (h*f) (h*g) := by
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  simp only [windowPair,Pi.mul_apply]
  ring

theorem window_ends (W : ι → ι → ℝ) (h : ι → ℝ) :
    bothEnds (windowPair W h) = siteForm W h h := rfl

theorem form_nonneg (p : ∀ i j, 0 ≤ W i j) {f g : ι → ℝ} (u : 0 ≤ f) (v : 0 ≤ g) :
    0 ≤ siteForm W f g := sum_nonneg fun i _ => sum_nonneg fun j _ =>
      mul_nonneg (mul_nonneg (u i) (v j)) (p i j)

theorem crossed_covariance (s : PairSign W) {h : ι → ℝ} (p : 0 ≤ h) (f : ι → ℝ) :
    siteForm W h h * siteForm W f f ≤ siteForm W f h ^ 2 := by
  have a := form_nonneg s.pos p p
  rcases a.eq_or_lt with y|y
  · rw [←y,zero_mul]
    exact sq_nonneg _
  have u : 0 < bothEnds W := by
    rcases (ends_nonneg s.pos).eq_or_lt with b|b
    · have c (i j : ι) : W i j = 0 := le_antisymm ((end_dominates s.pos i j).1.trans
        ((end_dominates s.pos i j).2.trans_eq b.symm)) (s.pos i j)
      simp [siteForm,c] at y
    exact b
  have j : 0 < siteForm W h 1 ^ 2 := (mul_pos u y).trans_le (s.cov h)
  have r := s.cov (fun i => siteForm W h 1*f i + -siteForm W f 1*h i)
  rw [form_square s.sym,form_comb,show siteForm W h 1 * siteForm W f 1 +
      -siteForm W f 1 * siteForm W h 1 = 0 by ring,zero_pow (by decide : 2 ≠ 0)] at r
  have q := nonpos_of_mul_nonpos_right r u
  apply le_of_mul_le_mul_left _ j
  nlinarith only [mul_nonpos_of_nonneg_of_nonpos a q,
    sq_nonneg (siteForm W h 1 * siteForm W f h - siteForm W f 1 * siteForm W h h)]

theorem window_covariance (s : PairSign W) {h : ι → ℝ} (p : 0 ≤ h) :
    PairSign (windowPair W h) := by
  refine ⟨fun i j => mul_nonneg (mul_nonneg (p i) (p j)) (s.pos i j),?_,?_⟩
  · intro i j
    rw [windowPair,windowPair,s.sym i j,mul_comm (h i)]
  intro f
  rw [window_ends,window_form,window_form,mul_one]
  exact crossed_covariance s p _

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.window_form
#print axioms XuGap.MagneticGrid.window_ends
#print axioms XuGap.MagneticGrid.form_nonneg
#print axioms XuGap.MagneticGrid.crossed_covariance
#print axioms XuGap.MagneticGrid.window_covariance

import XuGap.UniformDamping
import XuGap.DampTail

/-! The literal physical coherent cut of a separated pair has a single
weighted kernel from its original polynomial cut growth. The same
argument works uniformly for the genuine compact approximating words.
No new point-product matrix fit is used. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] {S : JointSpectrum H}
    {A : ℝ → H →L[ℂ] H} {p : ℕ} {C : ℝ}

omit [CompleteSpace H] in
theorem originalPair_damped_increment
    (h : CoherentSlice S physicalUnit A) (g : SliceGrowth A p C) (n : ℕ) :
    ‖S.dampedCut (p+2) A (n+1)-S.dampedCut (p+2) A n‖ ≤
      2*C / (2+(n:ℝ))^2 := by
  have hc : 0 < 1+(n:ℝ) := by positivity
  have hd : 1+(n:ℝ) ≤ 1+((n+1:ℕ):ℝ) := by push_cast; linarith
  have he : compressed (S.cut (1+(n:ℝ))) (A (1+((n+1:ℕ):ℝ))) = A (1+(n:ℝ)) := by
    simpa only [physicalUnit,mul_one] using h hc hd
  have hb := S.lower_error (A (1+((n+1:ℕ):ℝ))) (p+2) hc.le
  rw [he] at hb
  change ‖S.lower (p+2) (A (1+((n+1:ℕ):ℝ))) -
    S.lower (p+2) (A (1+(n:ℝ)))‖ ≤ 2*C/(2+(n:ℝ))^2
  refine hb.trans ?_
  have hg := g.poly (n+1)
  refine (div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_left hg (by norm_num : 0≤(2:ℝ))) (by positivity)).trans_eq ?_
  push_cast
  rw [show (1+((n:ℝ)+1)) = 2+(n:ℝ) by ring,
      show (1+(1+(n:ℝ))) = 2+(n:ℝ) by ring,pow_add]
  have hx : (2+(n:ℝ))^p ≠ 0 := by positivity
  have hy : (2+(n:ℝ))^2 ≠ 0 := by positivity
  field_simp [hx,hy]
  ring

omit [CompleteSpace H] in
theorem originalPair_damped_uniform
    (h : CoherentSlice S physicalUnit A) (g : SliceGrowth A p C) :
    ∀ n, ‖S.dampedCut (p+2) A n‖ ≤ 3*C := by
  have e (n : ℕ) : ‖S.dampedCut (p+2) A n‖ ≤ C+2*C*(1-(1+(n:ℝ))⁻¹) := by
    induction n with
    | zero =>
      have hb := S.lower_cost (A 1) (p+2)
      have hg := g.poly 0
      simpa [JointSpectrum.dampedCut] using hb.trans (by simpa using hg)
    | succ n ih =>
      have hb := originalPair_damped_increment h g n
      have he : S.dampedCut (p+2) A (n+1) =
          (S.dampedCut (p+2) A (n+1)-S.dampedCut (p+2) A n) +
            S.dampedCut (p+2) A n := by abel
      calc
        ‖S.dampedCut (p+2) A (n+1)‖ ≤ 2*C/(2+(n:ℝ))^2+
            (C+2*C*(1-(1+(n:ℝ))⁻¹)) := by
          rw [he]
          exact (norm_add_le _ _).trans (add_le_add hb ih)
        _ ≤ C+2*C*(1-(1+((n+1:ℕ):ℝ))⁻¹) := by
          have h1 : 0 < (1+(n:ℝ)) := by positivity
          have h2 : 0 < (2+(n:ℝ)) := by positivity
          have hf : 1/(2+(n:ℝ))^2 ≤ (1+(n:ℝ))⁻¹-(2+(n:ℝ))⁻¹ := by
            have hne1 : (1+(n:ℝ)) ≠ 0 := h1.ne'
            have hne2 : (2+(n:ℝ)) ≠ 0 := h2.ne'
            have heq : (1+(n:ℝ))⁻¹-(2+(n:ℝ))⁻¹ =
                1/((1+(n:ℝ))*(2+(n:ℝ))) := by
              field_simp [hne1,hne2]
              ring
            rw [heq]
            apply div_le_div_of_nonneg_left (by norm_num) (mul_pos h1 h2)
            rw [pow_two]
            nlinarith
          have hh := mul_le_mul_of_nonneg_left hf (mul_nonneg (by norm_num : 0 ≤ (2:ℝ)) g.nonneg)
          push_cast
          rw [show (1+((n:ℝ)+1)) = 2+(n:ℝ) by ring]
          rw [mul_one_div] at hh
          linarith
  intro n
  have hn : 0 ≤ (1+(n:ℝ))⁻¹ := inv_nonneg.mpr (by positivity)
  have hp' := mul_nonneg g.nonneg hn
  exact (e n).trans (by nlinarith)

theorem originalPair_polynomial_kernel
    (h : CoherentSlice S physicalUnit A) (g : SliceGrowth A p C) :
    ∃ D : H →L[ℂ] H, ‖D‖ ≤ 3*C ∧
      ∀ c, 0<c → S.restore (p+2) D c = A c :=
  (CoherentSlice.kernel_iff (m := p+2) (C := 3*C) h).mp
    (originalPair_damped_uniform h g)

#print axioms XuGap.originalPair_damped_increment
#print axioms XuGap.originalPair_damped_uniform
#print axioms XuGap.originalPair_polynomial_kernel
end XuGap

import XuGap.UnitBlocks

/-!
# Uniform bounds in the dilated units of Appendix C.1

The physical low-energy exponent is real. Choose a single integer above
it before the dilation, and keep the same unit-interval seminorm in all
the dilated coordinates.
-/
noncomputable section
open MeasureTheory Measure
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {Δ C : ℝ} {m p : ℕ} {D : ℝ → H →L[ℂ] H}

/-- The field is specified by its origin compressions. -/
structure FieldGrowth (D : ℝ → H →L[ℂ] H) (Δ C : ℝ) (m : ℕ) : Prop where
  nonneg : 0 ≤ Δ
  constant : 0 ≤ C
  low : ∀ E, 0 < E → E ≤ 1 → ‖D E‖ ≤ C * E^Δ
  high : ∀ E, 1 ≤ E → ‖D E‖ ≤ C * (1+E)^m

theorem FieldGrowth.scaled (w : FieldGrowth D Δ C m) (hp : Δ ≤ p)
    {r L : ℝ} (hr : 1 ≤ r) (hl : 0 < L) :
    ‖(↑(r^Δ) : ℂ) • D (L/r)‖ ≤ C * (1+L)^(p+m) := by
  have hr' : 0 < r := by linarith
  have hC := w.constant
  have hΔ := w.nonneg
  have h₁ : 1 ≤ 1+L := by linarith
  have h₂ : (1+L)^Δ ≤ (1+L)^p :=
    (Real.rpow_le_rpow_of_exponent_le h₁ hp).trans_eq (Real.rpow_natCast _ _)
  rw [show ‖(↑(r^Δ) : ℂ) • D (L/r)‖ = ‖(↑(r^Δ) : ℂ)‖ * ‖D (L/r)‖ from norm_smul (↑(r^Δ) : ℂ) (D (L/r)),
    Complex.norm_real, Real.norm_of_nonneg (by positivity : 0 ≤ r^Δ), pow_add]
  rcases le_total L r with hlr | hlr
  · have h := w.low _ (div_pos hl hr') ((div_le_one hr').mpr hlr)
    have h₃ : L^Δ ≤ (1+L)^p := (Real.rpow_le_rpow hl.le (by linarith : L ≤ 1+L) hΔ).trans h₂
    refine (mul_le_mul_of_nonneg_left h (by positivity : 0 ≤ r^Δ)).trans ?_
    rw [Real.div_rpow hl.le hr'.le, mul_left_comm,
      mul_div_cancel₀ _ (by positivity : r^Δ ≠ 0)]
    exact mul_le_mul_of_nonneg_left (h₃.trans
      (le_mul_of_one_le_right (by positivity) (one_le_pow₀ h₁))) hC
  · have h := w.high _ ((one_le_div hr').mpr hlr)
    have h₃ := (Real.rpow_le_rpow hr'.le (by linarith : r ≤ 1+L) hΔ).trans h₂
    have h₄ : L/r ≤ L := div_le_self hl.le hr
    refine (mul_le_mul_of_nonneg_left h (by positivity : 0 ≤ r^Δ)).trans ?_
    rw [mul_left_comm]
    gcongr

variable [CompleteSpace H] {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
  [MeasurableSpace X] [BorelSpace X] [FiniteDimensional ℝ X]
  (ν : Measure X) [IsAddHaarMeasure ν]

set_option synthInstance.maxHeartbeats 90000 in
theorem FieldGrowth.unit_blocks (w : FieldGrowth D Δ C m) (hp : Δ ≤ p)
    {r : ℝ} (hr : 1 ≤ r) (j k : ℕ) (f : 𝓢(X, ℂ)) (N : ℕ) (v : X)
    (P Q : X → H →L[ℂ] H) (A B : H →L[ℂ] H)
    (ha : UnitInterval A j) (hb : UnitInterval B k)
    (cp : Continuous P) (cq : Continuous Q) (lp : ∀ x, ‖P x‖ ≤ 1) (lq : ∀ x, ‖Q x‖ ≤ 1)
    (dp : ∀ x, HasLineDerivAt ℝ P (Complex.I • (A * P x)) x v)
    (dq : ∀ x, HasLineDerivAt ℝ Q (-Complex.I • (Q x * B)) x v) :
    let U := (↑(r^Δ) : ℂ) • D ((1+j+k : ℝ)/r)
    ‖∫ x, f x • (P x * U * Q x) ∂ν‖ ≤
      (3^N * weightIntegral ν * (C * 2^(p+m))) * (1+j+k : ℝ)^(p+m) /
        (1+|(j : ℝ)-k|)^N * blockTest ν v N f := by
  intro U
  apply unit_smear ν f N (p+m) ha hb ((cp.mul continuous_const).mul cq)
  · intro x
    refine (block_norm _ U _ (lp x) (lq x)).trans ?_
    refine (w.scaled hp hr (by positivity : 0 < (1+j+k : ℝ))).trans ?_
    rw [mul_assoc C, ← mul_pow]
    have := w.constant
    gcongr
    linarith [Nat.cast_nonneg (α := ℝ) j, Nat.cast_nonneg (α := ℝ) k]
  · intro x
    have hl := dp x
    have hq := dq x
    unfold HasLineDerivAt at hl hq ⊢
    change HasDerivAt (fun t : ℝ => P (x + t • v) * U * Q (x + t • v))
      ((Complex.I * (↑(1:ℝ) : ℂ)) • (A * (P x * U * Q x) - P x * U * Q x * B)) _
    simpa only [Complex.ofReal_one, mul_one, zero_smul, add_zero, smul_mul_assoc,
      mul_smul_comm, neg_smul, smul_sub, sub_eq_add_neg, mul_assoc, mul_neg, smul_add,
      smul_neg] using (hl.mul_const U).mul hq

#print axioms XuGap.FieldGrowth.scaled
#print axioms XuGap.FieldGrowth.unit_blocks

end XuGap

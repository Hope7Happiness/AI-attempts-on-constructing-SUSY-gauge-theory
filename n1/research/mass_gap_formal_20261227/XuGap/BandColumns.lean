import XuGap.UnitBlocks

/-!
# From C.1 to untruncated output columns

For bounded input energy sum over every unit output interval. Two
extra time derivatives give an explicit telescoping majorant. The
strong exhaustion on vectors need not converge in norm a priori.
-/
noncomputable section
open MeasureTheory Real Filter Topology
namespace XuGap

theorem band_telescope (j : ℕ) :
    1 / (1+(j : ℝ))^2 ≤ 2 * (1 / (1+j) - 1 / (1+((j+1 : ℕ) : ℝ))) := by
  push_cast
  field_simp
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [Nat.cast_nonneg (α := ℝ) j]

theorem unit_column_weight (j k : ℕ) (m : ℕ) :
    (1+(j : ℝ)+k)^m / (1+|(j : ℝ)-k|)^(m+2) ≤
      ((1+2*(k : ℝ))^m * (1+(k : ℝ))^2) * (1/(1+(j : ℝ))^2) := by
  have h₁ : 1+(j : ℝ)+k ≤ (1+2*(k : ℝ))*(1+|(j : ℝ)-k|) := by
    nlinarith [le_abs_self ((j : ℝ)-k),
      mul_nonneg (Nat.cast_nonneg (α := ℝ) k) (abs_nonneg ((j : ℝ)-k))]
  have h₂ : 1+(j : ℝ) ≤ (1+(k : ℝ))*(1+|(j : ℝ)-k|) := by
    nlinarith [le_abs_self ((j : ℝ)-k),
      mul_nonneg (Nat.cast_nonneg (α := ℝ) k) (abs_nonneg ((j : ℝ)-k))]
  rw [pow_add,← mul_div_assoc,mul_one,div_le_div_iff₀ (by positivity) (by positivity)]
  refine le_trans (mul_le_mul
    (pow_le_pow_left₀ (by positivity) h₁ m)
    (pow_le_pow_left₀ (by positivity) h₂ 2) (by positivity) (by positivity)) ?_
  rw [mul_pow,mul_pow]
  exact le_of_eq (by ring)

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

theorem column_sum_bound {B : ℕ → H →L[ℂ] H} {K : ℝ} (hk : 0 ≤ K)
    (hb : ∀ j, ‖B j‖ ≤ K * (1 / (1+(j : ℝ))^2)) (v : H) (n : ℕ) :
    ‖∑ j ∈ Finset.range n, B j v‖ ≤ 2*K * ‖v‖ := by
  let u (j : ℕ) := 2*K * ‖v‖ * (1/(1+(j : ℝ)))
  have h (j : ℕ) : ‖B j v‖ ≤ u j - u (j+1) := by
    refine ((B j).le_opNorm v).trans ((mul_le_mul_of_nonneg_right
      ((hb j).trans (mul_le_mul_of_nonneg_left (band_telescope j) hk))
      (norm_nonneg v)).trans_eq ?_)
    unfold u
    ring
  refine (norm_sum_le _ _).trans ((Finset.sum_le_sum (fun j _ => h j)).trans ?_)
  rw [Finset.sum_range_sub']
  exact (sub_le_self _ (by unfold u; positivity)).trans_eq (by simp [u])

theorem full_column_bound {D : H →L[ℂ] H} {B : ℕ → H →L[ℂ] H}
    {K : ℝ} (hk : 0 ≤ K) (k m : ℕ)
    (hb : ∀ j : ℕ, ‖B j‖ ≤ K * (1+(j : ℝ)+k)^m / (1+|(j : ℝ)-k|)^(m+2))
    (exhaust : ∀ v, Tendsto (fun n => ∑ j ∈ Finset.range n, B j v) atTop (𝓝 (D v))) :
    ‖D‖ ≤ 2 * (K * ((1+2*(k : ℝ))^m * (1+(k : ℝ))^2)) := by
  apply D.opNorm_le_bound (by positivity)
  intro v
  apply le_of_tendsto (exhaust v).norm
  refine Eventually.of_forall fun n => column_sum_bound (by positivity) ?_ v n
  intro j
  refine (hb j).trans ?_
  rw [mul_div_assoc, mul_assoc K]
  exact mul_le_mul_of_nonneg_left (unit_column_weight j k m) hk

theorem finite_input_band {n m : ℕ} {K : ℝ} (hk : 0 ≤ K)
    (A : Fin n → H →L[ℂ] H) (B : Fin n → ℕ → H →L[ℂ] H)
    (hb : ∀ (k : Fin n) (j : ℕ),
      ‖B k j‖ ≤ K * (1+(j : ℝ)+(k.val : ℝ))^m / (1+|(j : ℝ)-(k.val : ℝ)|)^(m+2))
    (exhaust : ∀ k v, Tendsto (fun r => ∑ j ∈ Finset.range r, B k j v)
      atTop (𝓝 (A k v))) :
    ‖∑ k, A k‖ ≤ ∑ k : Fin n, 2 * (K * ((1+2*(k.val : ℝ))^m * (1+(k.val : ℝ))^2)) :=
  (norm_sum_le _ _).trans (Finset.sum_le_sum fun k _ =>
    full_column_bound hk k.val m (hb k) (exhaust k))

#print axioms XuGap.band_telescope
#print axioms XuGap.unit_column_weight
#print axioms XuGap.column_sum_bound
#print axioms XuGap.full_column_bound
#print axioms XuGap.finite_input_band

end XuGap

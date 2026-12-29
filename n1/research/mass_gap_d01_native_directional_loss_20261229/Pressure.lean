import Orders

/-!
# Scalar and counting arguments in the physical pressure comparison

These finite lemmas assume the supplied loop or curvature forms.
They make no assertion of a continuum limit.
-/
noncomputable section
open scoped BigOperators
namespace Overlap.Direction

variable {ι H : Type*} [NormedAddCommGroup H]

theorem path_energy (z : ℕ → H) (m : H) (r : ℝ) (n : ℕ)
    (h : ∀ i < n, r ≤ ‖z (i+1) - z i‖^2) :
    (n : ℝ)*r + 2*‖z 0 - m‖^2 + 2*‖z n - m‖^2 ≤
      4*∑ i ∈ Finset.range (n+1), ‖z i - m‖^2 := by
  induction n with
  | zero => simp; linarith
  | succ n ih =>
    have h₁ := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h₂ : r ≤ (‖z (n+1) - m‖ + ‖z n - m‖)^2 := by
      apply (h n (Nat.lt_succ_self _)).trans
      apply pow_le_pow_left₀ (norm_nonneg _)
      simpa only [sub_sub_sub_cancel_right] using norm_sub_le (z (n+1)-m) (z n-m)
    rw [Finset.sum_range_succ, Nat.cast_succ]
    linarith [sq_nonneg (‖z (n+1)-m‖ - ‖z n-m‖)]

theorem kinetic (z : ℕ → H) (m : H) (r x : ℝ) (n : ℕ)
    (hn : 2 ≤ (n : ℝ)) (hr : 0 ≤ r) (hx : 0 ≤ x) (hx1 : x ≤ 1)
    (h : ∀ i < n, r ≤ ‖z (i+1) - z i‖^2)
    (hs : (∑ i ∈ Finset.range (n+1), ‖z i-m‖^2) = ((n : ℝ)+1)*(1-x)) :
    r ≤ 6*(1-x^3) := by
  have he := path_energy z m r n h
  rw [hs] at he
  have hi : x^3 ≤ x := by
    have hp : x^2 ≤ 1 := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_right hp hx]
  apply le_of_mul_le_mul_left _ (show 0 < (n : ℝ)+1 by linarith)
  linarith [sq_nonneg ‖z 0-m‖, sq_nonneg ‖z n-m‖, mul_nonneg (sub_nonneg.mpr hn) hr,
    mul_le_mul_of_nonneg_left hi (show 0 ≤ (n : ℝ)+1 by positivity)]

theorem signed_obstruction (q h s k c t : ℝ)
    (hc : 0 < c) (hk : 0 ≤ k) (hq : q ≤ 14*h+s) (hh : h ≤ t)
    (hl : 1/4 < c*(q-14*t)) :
    1/4 < c*s+k := by
  have hu : q-14*t ≤ s := by linarith
  linarith [mul_le_mul_of_nonneg_left hu hc.le]

theorem counting_cs (s : Finset ι) (f : ι → ℝ) :
    (∑ i ∈ s, f i)^2 ≤ (s.card : ℝ) * ∑ i ∈ s, f i ^ 2 := by
  simpa using Finset.sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) f

theorem split_mass (s b : Finset ι) (f : ι → ℝ) (V : ℝ)
    (hv : (b.card : ℝ) ≤ V) (hs : (∑ i ∈ s, f i^2) ≤ 1) :
    ((∑ i ∈ s, f i) + ∑ i ∈ b, f i)^2 ≤
      2*(s.card : ℝ) + 2*V*∑ i ∈ b, f i^2 := by
  have ha := mul_le_mul_of_nonneg_left hs (show (0 : ℝ) ≤ s.card by positivity)
  have hb := mul_le_mul_of_nonneg_right hv
    (show 0 ≤ ∑ i ∈ b, f i^2 from Finset.sum_nonneg fun _ _ => sq_nonneg _)
  linarith [counting_cs s f, counting_cs b f, sq_nonneg ((∑ i ∈ s, f i) - ∑ i ∈ b, f i)]

theorem visible_loss (s b : Finset ι) (f : ι → ℝ) (V d x q : ℝ)
    (hV : 0 ≤ V) (hv : (b.card : ℝ) ≤ V)
    (hs : (∑ i ∈ s, f i^2) ≤ 1)
    (he : d^2 * V ≤ ((∑ i ∈ s, f i) + ∑ i ∈ b, f i)^2)
    (hx : 0 < x) (hq : q ≤ 12*x)
    (hl : 4608*x*(∑ i ∈ b, f i^2) ≤ 48*d^2*q) :
    d^2*V/4 ≤ (s.card : ℝ) := by
  have h1 : (∑ i ∈ b, f i^2) ≤ d^2 / 8 := by
    apply le_of_mul_le_mul_left _ hx
    linarith [mul_le_mul_of_nonneg_left hq (sq_nonneg d)]
  have hm := mul_le_mul_of_nonneg_left h1 hV
  linarith [split_mass s b f V hv hs, mul_nonneg (sq_nonneg d) hV]

theorem interior (s : Finset ι) (f : ι → ℝ) (t : ℝ)
    (ht : 0 < t) (h : ∀ i ∈ s, 0 ≤ f i)
    (hu : (∑ i ∈ s, f i) ≤ s.card*t/2) :
    (s.card : ℝ)/2 ≤ (s.filter (fun i => f i ≤ t)).card := by
  have hl : (s.card : ℝ)*t - ((s.filter (fun i => f i ≤ t)).card : ℝ)*t ≤
      ∑ i ∈ s, f i := by
    have hi : ∀ i ∈ s, t - (if f i ≤ t then t else 0) ≤ f i := by
      intro i hi
      split
      · exact sub_self t ▸ h i hi
      · linarith
    have he := Finset.sum_le_sum hi
    rw [Finset.sum_sub_distrib, ← Finset.sum_filter] at he
    simpa only [Finset.sum_const, nsmul_eq_mul] using he
  apply le_of_mul_le_mul_right _ ht
  linarith

#print axioms Overlap.Direction.path_energy
#print axioms Overlap.Direction.kinetic
#print axioms Overlap.Direction.signed_obstruction
#print axioms Overlap.Direction.counting_cs
#print axioms Overlap.Direction.split_mass
#print axioms Overlap.Direction.visible_loss
#print axioms Overlap.Direction.interior

end Overlap.Direction

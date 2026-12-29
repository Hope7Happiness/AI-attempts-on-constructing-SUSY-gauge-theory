import Residual

/-!
# Sharp one-axis sandwich for the four-box comparison

Absorb any restriction phases in v. The signed box
multipliers d satisfy the row identity ∑ d² = 1.
-/
noncomputable section
open scoped InnerProductSpace BigOperators
namespace Overlap.Direction

variable {ι H : Type*} [Fintype ι] [NormedAddCommGroup H] [InnerProductSpace ℝ H]

def prefilter (d : ι → ℝ) (v : ι → H) (i : ι) : H := (d i ^ 3) • v i

def sample (d : ι → ℝ) (v : ι → H) : H := ∑ i, (d i ^ 4) • v i

theorem mix_prefilter (d : ι → ℝ) (v : ι → H) :
    mix d (prefilter d v) = sample d v := by
  unfold mix prefilter sample
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [smul_smul, ← pow_succ']

theorem digit_bound (d : ι → ℝ) (hd : ∑ i, d i ^ 2 = 1) (i : ι) :
    d i ^ 2 ≤ 1 :=
  (Finset.single_le_sum (f := fun j => d j ^ 2) (fun _ _ => sq_nonneg _)
    (Finset.mem_univ i)).trans_eq hd

theorem cubic_bound (x : ℝ) (hx : 0 ≤ x) :
    (1-x)*x^3 ≤ x*((1-x^3)/3) := by
  have hp : 0 ≤ x*(1-x)^2*(1+2*x)/3 := by positivity
  linarith

theorem young {a b z : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hz : z^2 ≤ a*b) :
    2 * z ≤ a + b := by
  by_contra! h
  nlinarith [sq_nonneg (a-b), mul_pos (sub_pos.mpr h) (show 0 < 2*z+(a+b) by linarith)]

theorem residual_young (r y v : H) (x K : ℝ)
    (hx : 0 ≤ x) (ht : x ≤ 1) (hK : 0 ≤ K)
    (hr : ‖r‖ ^ 2 ≤ (1-x)*K) (hy : ‖y‖ ^ 2 = x^3 * ‖v‖^2) :
    2 * ⟪r, y⟫_ℝ ≤ x*K + (‖v‖^2 - ‖y‖^2)/3 := by
  have hu : x^3 ≤ 1 := by simpa using pow_le_pow_left₀ hx ht 3
  have hn : 0 ≤ ‖v‖ ^ 2 - ‖y‖ ^ 2 := by
    rw [hy]
    exact sub_nonneg.mpr (mul_le_of_le_one_left (sq_nonneg _) hu)
  apply young (mul_nonneg hx hK) (by positivity)
  calc
    _ ≤ (‖r‖ * ‖y‖)^2 := by
      rw [← sq_abs]
      exact pow_le_pow_left₀ (abs_nonneg _) (abs_real_inner_le_norm r y) 2
    _ ≤ ((1-x)*K) * ‖y‖^2 := by
      rw [mul_pow]
      exact mul_le_mul_of_nonneg_right hr (sq_nonneg _)
    _ = ((1-x)*x^3) * (K*‖v‖^2) := by rw [hy]; ring
    _ ≤ (x*((1-x^3)/3)) * (K*‖v‖^2) :=
      mul_le_mul_of_nonneg_right (cubic_bound x hx) (by positivity)
    _ = _ := by rw [hy]; ring

theorem residual_estimate (d : ι → ℝ) (hd : ∑ i, d i ^ 2 = 1) (v : ι → H) :
    energy (res d (prefilter d v)) ≤ (energy v - energy (prefilter d v))/3 := by
  let y := prefilter d v
  let r := res d y
  have hp (i : ι) : ‖y i‖^2 = (d i ^ 2)^3 * ‖v i‖^2 := by
    simp only [y, prefilter, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
    ring
  have h (i : ι) : 2 * ⟪r i, y i⟫_ℝ ≤
      d i ^ 2 * energy r + (‖v i‖^2 - ‖y i‖^2)/3 :=
    residual_young _ _ _ _ _ (sq_nonneg _) (digit_bound d hd i)
      (energy_nonneg r) (residual_component d hd r (mix_orth d hd y) i) (hp i)
  have hs := Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)
  rw [← Finset.mul_sum, Finset.sum_add_distrib, ← Finset.sum_mul, hd,
    ← Finset.sum_div, Finset.sum_sub_distrib] at hs
  change 2 * (∑ i, ⟪res d y i, y i⟫_ℝ) ≤
    1 * energy r + (energy v - energy y)/3 at hs
  rw [res_pair d hd] at hs
  change energy (res d y) ≤ (energy v - energy y)/3
  unfold r at hs
  linarith

theorem one_axis (d : ι → ℝ) (hd : ∑ i, d i ^ 2 = 1) (v : ι → H) :
    energy v - energy (prefilter d v) ≤ energy v - ‖sample d v‖^2 ∧
    energy v - ‖sample d v‖^2 ≤ (4/3) * (energy v - energy (prefilter d v)) := by
  have e := res_energy d hd (prefilter d v)
  rw [mix_prefilter] at e
  constructor
  · linarith [energy_nonneg (res d (prefilter d v))]
  · linarith [residual_estimate d hd v]
theorem sharp (k : ℝ) (hk : 0 ≤ k) (hlt : k < 4/3) :
    ∃ x : ℝ, 0 < x ∧ x < 1 ∧ k * (1-x^3) < 1-x^4 := by
  let e := min (1/2 : ℝ) ((4-3*k)/12)
  have he : 0 < e := lt_min (by norm_num) (by linarith)
  have e1 : e ≤ 1/2 := min_le_left _ _
  have e2 : e ≤ (4-3*k)/12 := min_le_right _ _
  let x := 1-e
  have hx : 0 < x := by unfold x; linarith
  have hx1 : x < 1 := by unfold x; linarith
  refine ⟨x, hx, hx1, ?_⟩
  have h3 : 1+x+x^2 ≤ 3 := by nlinarith
  have h4 : 4-6*e ≤ 1+x+x^2+x^3 := by
    have h0 := mul_nonneg (sq_nonneg (x-1)) (show 0 ≤ x+3 by linarith)
    have hex : e = 1-x := by unfold x; ring
    rw [hex]
    linarith
  have hp : k*(1+x+x^2) < 1+x+x^2+x^3 := by
    linarith [mul_le_mul_of_nonneg_left h3 hk]
  linarith [mul_lt_mul_of_pos_left hp (sub_pos.mpr hx1)]

#print axioms Overlap.Direction.prefilter
#print axioms Overlap.Direction.sample
#print axioms Overlap.Direction.mix_prefilter
#print axioms Overlap.Direction.digit_bound
#print axioms Overlap.Direction.cubic_bound
#print axioms Overlap.Direction.young
#print axioms Overlap.Direction.residual_young
#print axioms Overlap.Direction.residual_estimate
#print axioms Overlap.Direction.one_axis
#print axioms Overlap.Direction.sharp

end Overlap.Direction

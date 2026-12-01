import Shooting
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Analysis.Real.Sqrt

/-!
# Stability of the two-coordinate shooting problem

The rectangle is the domain on which the corner estimates hold. All conclusions
apply to the residuals given to `Bounds`. The parameter in the final theorem
can itself range over a subtype, including a disconnected compact set.
-/

namespace L1Shooting

open Set Filter
open scoped Topology

variable {B : Box} {μ₁ μ₂ ε₁₂ ε₂₁ : ℝ} {F G : ℝ × ℝ → ℝ}

/-- Componentwise inverse estimate at any two trials, with the two rows of the
inverse M-matrix displayed separately. -/
theorem Bounds.inverse_bounds (h : Bounds B μ₁ μ₂ ε₁₂ ε₂₁ F G)
    (hK : ε₁₂ * ε₂₁ < μ₁ * μ₂) {p q : ℝ × ℝ}
    (hp : p ∈ B.carrier) (hq : q ∈ B.carrier) :
    |p.1 - q.1| ≤ (μ₂ * |F p - F q| + ε₁₂ * |G p - G q|) /
      (μ₁ * μ₂ - ε₁₂ * ε₂₁) ∧
    |p.2 - q.2| ≤ (ε₂₁ * |F p - F q| + μ₁ * |G p - G q|) /
      (μ₁ * μ₂ - ε₁₂ * ε₂₁) := by
  obtain ⟨h₁, h₂⟩ := h.coordinate_bounds hp hq
  have hD := sub_pos.mpr hK
  constructor
  · apply (le_div_iff₀ hD).mpr
    nlinarith only [mul_le_mul_of_nonneg_left h₁ h.mu2_pos.le,
      mul_le_mul_of_nonneg_left h₂ h.eps12_nonneg]
  · apply (le_div_iff₀ hD).mpr
    nlinarith only [mul_le_mul_of_nonneg_left h₁ h.eps21_nonneg,
      mul_le_mul_of_nonneg_left h₂ h.mu1_pos.le]

private theorem quadratic_nonneg {a b c : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : c ^ 2 ≤ 4 * a * b) (x y : ℝ) : 0 ≤ a * x ^ 2 + b * y ^ 2 - c * x * y := by
  rcases ha.eq_or_lt with ha | ha
  · have hc' : c = 0 := by
      apply sq_eq_zero_iff.mp
      exact le_antisymm (by simpa [← ha] using hc) (sq_nonneg _)
    simpa [← ha, hc'] using mul_nonneg hb (sq_nonneg y)
  · have hprod : 0 ≤ (4 * a) * (a * x ^ 2 + b * y ^ 2 - c * x * y) := by
      nlinarith only [sq_nonneg (2 * a * x - c * y),
        mul_nonneg (sub_nonneg.mpr hc) (sq_nonneg y)]
    by_contra! hneg
    exact (not_lt_of_ge hprod) (mul_neg_of_pos_of_neg (by linarith) hneg)

/-- The W6 weighted Euclidean inverse estimate, in squared form. For a weight
`w = ρ²`, the final scalar hypothesis is the determinant test for subtracting
`gain` from the symmetric response matrix. It also covers a zero cross term. -/
theorem Bounds.weighted_inverse (h : Bounds B μ₁ μ₂ ε₁₂ ε₂₁ F G)
    {w gain : ℝ} (hw : 0 < w) (hgain : 0 < gain) (h₁ : gain ≤ μ₁) (h₂ : gain ≤ μ₂)
    (hcert : (w * ε₁₂ + ε₂₁) ^ 2 ≤ 4 * (w * (μ₁ - gain)) * (μ₂ - gain))
    {p q : ℝ × ℝ} (hp : p ∈ B.carrier) (hq : q ∈ B.carrier) :
    gain ^ 2 * (w * (p.1 - q.1) ^ 2 + (p.2 - q.2) ^ 2) ≤
      w * (F p - F q) ^ 2 + (G p - G q) ^ 2 := by
  let x := |p.1 - q.1|
  let y := |p.2 - q.2|
  let P := |F p - F q|
  let Q := |G p - G q|
  obtain ⟨hₓ, hᵧ⟩ := h.coordinate_bounds hp hq
  change μ₁ * x ≤ P + ε₁₂ * y at hₓ
  change μ₂ * y ≤ Q + ε₂₁ * x at hᵧ
  have hx : 0 ≤ x := abs_nonneg _
  have hy : 0 ≤ y := abs_nonneg _
  have hquad := quadratic_nonneg (mul_nonneg hw.le (sub_nonneg.mpr h₁)) (sub_nonneg.mpr h₂)
    hcert x y
  have hdot : gain * (w * x ^ 2 + y ^ 2) ≤ w * x * P + y * Q := by
    nlinarith only [hquad, mul_le_mul_of_nonneg_left hₓ (mul_nonneg hw.le hx),
      mul_le_mul_of_nonneg_left hᵧ hy]
  have hn := add_nonneg (mul_nonneg hw.le (sq_nonneg x)) (sq_nonneg y)
  have hresult : gain ^ 2 * (w * x ^ 2 + y ^ 2) ≤ w * P ^ 2 + Q ^ 2 := by
    rcases hn.eq_or_lt with hzero | hpos
    · rw [← hzero, mul_zero]
      exact add_nonneg (mul_nonneg hw.le (sq_nonneg _)) (sq_nonneg _)
    · by_contra! hbad
      have hstrict := mul_lt_mul_of_pos_left hbad hpos
      nlinarith only [hstrict, mul_self_le_mul_self (mul_nonneg hgain.le hpos.le) hdot,
        mul_nonneg hw.le (sq_nonneg (x * Q - y * P))]
  simpa [x, y, P, Q] using hresult

/-- Smaller eigenvalue in W6 Lemma 2.1, for the norm squared
`ρ² Δx² + Δy²`. -/
noncomputable def spectralGain (μ₁ μ₂ ε₁₂ ε₂₁ ρ : ℝ) : ℝ :=
  (μ₁ + μ₂) / 2 -
    Real.sqrt (((μ₁ - μ₂) / 2) ^ 2 + ((ρ * ε₁₂ + ε₂₁ / ρ) / 2) ^ 2)

/-- Strict determinant dominance always admits a weight with positive
spectral gain, also when one or both cross constants vanish. -/
theorem exists_positive_spectralGain {μ₁ μ₂ ε₁₂ ε₂₁ : ℝ}
    (h₁ : 0 < μ₁) (h₂ : 0 < μ₂) (he₁ : 0 ≤ ε₁₂) (he₂ : 0 ≤ ε₂₁)
    (hK : ε₁₂ * ε₂₁ < μ₁ * μ₂) : ∃ ρ > 0, 0 < spectralGain μ₁ μ₂ ε₁₂ ε₂₁ ρ := by
  let M := Real.sqrt (μ₁ * μ₂)
  have hM : 0 < M := Real.sqrt_pos.2 (mul_pos h₁ h₂)
  have hMsq : M ^ 2 = μ₁ * μ₂ := Real.sq_sqrt (mul_pos h₁ h₂).le
  obtain ⟨ρ, hr, hcross⟩ : ∃ ρ > 0, ρ * ε₁₂ + ε₂₁ / ρ < 2 * M := by
    rcases he₁.eq_or_lt with he | he
    · let ρ := 1 + ε₂₁ / M
      have hr : 0 < ρ := add_pos_of_pos_of_nonneg zero_lt_one (div_nonneg he₂ hM.le)
      have hc : ε₂₁ / ρ < M := by
        apply (div_lt_iff₀ hr).mpr
        dsimp only [ρ]
        nlinarith only [hM, div_mul_cancel₀ ε₂₁ hM.ne']
      exact ⟨ρ, hr, by rw [← he, mul_zero, zero_add]; linarith⟩
    · refine ⟨M / ε₁₂, div_pos hM he, ?_⟩
      have hc : ε₂₁ / (M / ε₁₂) < M := by
        rw [div_div_eq_mul_div, div_lt_iff₀ hM]
        nlinarith only [hK, hMsq]
      rw [div_mul_cancel₀ M he.ne']
      linarith
  have hk0 : 0 ≤ (ρ * ε₁₂ + ε₂₁ / ρ) / 2 :=
    div_nonneg (add_nonneg (mul_nonneg hr.le he₁) (div_nonneg he₂ hr.le)) (by norm_num)
  have hk := (sq_lt_sq₀ hk0 hM.le).mpr (show (ρ * ε₁₂ + ε₂₁ / ρ) / 2 < M by linarith)
  refine ⟨ρ, hr, sub_pos.mpr ((Real.sqrt_lt' (show 0 < (μ₁ + μ₂)/2 by linarith)).mpr ?_)⟩
  nlinarith only [hk, hMsq]

/-- The exact W6 constant works for every weight for which it is positive.
Setting either point to the simultaneous zero yields Theorem 2.2's posterior. -/
theorem Bounds.spectral_inverse (h : Bounds B μ₁ μ₂ ε₁₂ ε₂₁ F G) {ρ : ℝ}
    (hρ : 0 < ρ) (hgain : 0 < spectralGain μ₁ μ₂ ε₁₂ ε₂₁ ρ)
    {p q : ℝ × ℝ} (hp : p ∈ B.carrier) (hq : q ∈ B.carrier) :
    (spectralGain μ₁ μ₂ ε₁₂ ε₂₁ ρ) ^ 2 * (ρ ^ 2 * (p.1 - q.1) ^ 2 + (p.2 - q.2) ^ 2) ≤
      ρ ^ 2 * (F p - F q) ^ 2 + (G p - G q) ^ 2 := by
  let d := (μ₁ - μ₂) / 2
  let k := (ρ * ε₁₂ + ε₂₁ / ρ) / 2
  let s := Real.sqrt (d ^ 2 + k ^ 2)
  let gain := spectralGain μ₁ μ₂ ε₁₂ ε₂₁ ρ
  have hs : s ^ 2 = d ^ 2 + k ^ 2 := Real.sq_sqrt (add_nonneg (sq_nonneg d) (sq_nonneg k))
  have hs0 : 0 ≤ s := Real.sqrt_nonneg _
  have hds : |d| ≤ s := by
    apply (sq_le_sq₀ (abs_nonneg _) hs0).mp
    rw [sq_abs, hs]
    linarith only [sq_nonneg k]
  have hx : μ₁ - gain = s + d := by change μ₁ - ((μ₁ + μ₂)/2 - s) = s + (μ₁ - μ₂)/2; ring
  have hy : μ₂ - gain = s - d := by change μ₂ - ((μ₁ + μ₂)/2 - s) = s - (μ₁ - μ₂)/2; ring
  have hm₁ : gain ≤ μ₁ := by linarith only [hx, (abs_le.mp hds).1]
  have hm₂ : gain ≤ μ₂ := by linarith only [hy, (abs_le.mp hds).2]
  have he : ρ ^ 2 * ε₁₂ + ε₂₁ = 2 * ρ * k := by
    dsimp only [k]
    nlinarith only [div_mul_cancel₀ ε₂₁ hρ.ne']
  have hk : k ^ 2 = (s + d) * (s - d) := by nlinarith only [hs]
  refine h.weighted_inverse (sq_pos_of_pos hρ) hgain hm₁ hm₂ ?_ hp hq
  change (ρ ^ 2 * ε₁₂ + ε₂₁) ^ 2 ≤ 4 * (ρ ^ 2 * (μ₁ - gain)) * (μ₂ - gain)
  rw [he, hx, hy]
  apply le_of_eq
  calc
    (2 * ρ * k) ^ 2 = 4 * ρ ^ 2 * k ^ 2 := by ring
    _ = 4 * (ρ ^ 2 * (s + d)) * (s - d) := by rw [hk]; ring

/-- An approximate solution is certified by its two residuals at that point. -/
theorem Bounds.posterior (h : Bounds B μ₁ μ₂ ε₁₂ ε₂₁ F G)
    (hK : ε₁₂ * ε₂₁ < μ₁ * μ₂) {p q : ℝ × ℝ}
    (hp : p ∈ B.carrier) (hq : q ∈ B.carrier) (hzF : F p = 0) (hzG : G p = 0) :
    |p.1 - q.1| ≤ (μ₂ * |F q| + ε₁₂ * |G q|) / (μ₁ * μ₂ - ε₁₂ * ε₂₁) ∧
    |p.2 - q.2| ≤ (ε₂₁ * |F q| + μ₁ * |G q|) / (μ₁ * μ₂ - ε₁₂ * ε₂₁) := by
  simpa [hzF, hzG] using h.inverse_bounds hK hp hq

/-- For a different residual pair only its root and its discrepancies at that
root enter this perturbation estimate. -/
theorem Bounds.perturbed_root (h : Bounds B μ₁ μ₂ ε₁₂ ε₂₁ F G)
    (hK : ε₁₂ * ε₂₁ < μ₁ * μ₂) {p q : ℝ × ℝ}
    (hp : p ∈ B.carrier) (hq : q ∈ B.carrier) (hpF : F p = 0) (hpG : G p = 0)
    {F' G' : ℝ × ℝ → ℝ} (hqF : F' q = 0) (hqG : G' q = 0) {η₁ η₂ : ℝ}
    (hη₁ : |F q - F' q| ≤ η₁) (hη₂ : |G q - G' q| ≤ η₂) :
    |p.1 - q.1| ≤ (μ₂ * η₁ + ε₁₂ * η₂) / (μ₁ * μ₂ - ε₁₂ * ε₂₁) ∧
    |p.2 - q.2| ≤ (ε₂₁ * η₁ + μ₁ * η₂) / (μ₁ * μ₂ - ε₁₂ * ε₂₁) := by
  rw [hqF, sub_zero] at hη₁
  rw [hqG, sub_zero] at hη₂
  obtain ⟨hx, hy⟩ := h.posterior hK hp hq hpF hpG
  have hD := (sub_pos.mpr hK).le
  exact ⟨hx.trans (div_le_div_of_nonneg_right (add_le_add
    (mul_le_mul_of_nonneg_left hη₁ h.mu2_pos.le)
    (mul_le_mul_of_nonneg_left hη₂ h.eps12_nonneg)) hD),
    hy.trans (div_le_div_of_nonneg_right (add_le_add
    (mul_le_mul_of_nonneg_left hη₁ h.eps21_nonneg)
    (mul_le_mul_of_nonneg_left hη₂ h.mu1_pos.le)) hD)⟩

private theorem continuous_coord_of_estimate {X : Type*} [TopologicalSpace X]
    {u : X → ℝ} {e : X → X → ℝ}
    (he : ∀ t, Continuous (e t)) (hz : ∀ t, e t t = 0)
    (bound : ∀ t s, |u s - u t| ≤ e t s) : Continuous u := by
  apply continuous_iff_continuousAt.mpr
  intro t
  apply tendsto_iff_dist_tendsto_zero.mpr
  refine squeeze_zero' (g := e t) (Eventually.of_forall fun _ => dist_nonneg) ?_ ?_
  · exact Eventually.of_forall fun s => by simpa [Real.dist_eq] using bound t s
  · simpa only [hz t] using ((he t).continuousAt (x := t)).tendsto

/-- With uniform gains and determinant margin, pointwise parameter continuity
at each fixed trial suffices for continuity of the root, in any parameter space. -/
theorem continuous_roots {X : Type*} [TopologicalSpace X]
    {f g : X → ℝ × ℝ → ℝ}
    (h : ∀ t, Bounds B μ₁ μ₂ ε₁₂ ε₂₁ (f t) (g t))
    (hK : ε₁₂ * ε₂₁ < μ₁ * μ₂)
    (hf : ∀ q ∈ B.carrier, Continuous (fun t => f t q))
    (hg : ∀ q ∈ B.carrier, Continuous (fun t => g t q))
    {u : X → ℝ × ℝ} (hu : ∀ t, u t ∈ B.carrier ∧ f t (u t) = 0 ∧ g t (u t) = 0) :
    Continuous u := by
  let E (a b : ℝ) (t s : X) :=
    (a * |f s (u t)| + b * |g s (u t)|) / (μ₁ * μ₂ - ε₁₂ * ε₂₁)
  have hcont (a b : ℝ) (t : X) : Continuous (E a b t) :=
    ((continuous_const.mul (hf (u t) (hu t).1).abs).add
      (continuous_const.mul (hg (u t) (hu t).1).abs)).div_const _
  have hzero (a b : ℝ) (t : X) : E a b t t = 0 := by simp [E, (hu t).2.1, (hu t).2.2]
  have hest (t s : X) := (h s).posterior hK (hu s).1 (hu t).1 (hu s).2.1 (hu s).2.2
  have hx : Continuous (fun t => (u t).1) :=
    continuous_coord_of_estimate (he := hcont μ₂ ε₁₂) (hz := hzero μ₂ ε₁₂)
      (bound := fun t s => (hest t s).1)
  have hy : Continuous (fun t => (u t).2) :=
    continuous_coord_of_estimate (he := hcont ε₂₁ μ₁) (hz := hzero ε₂₁ μ₁)
      (bound := fun t s => (hest t s).2)
  exact hx.prodMk hy

/-- Existence, pointwise uniqueness, and continuity for a parameterized rectangle
problem. The solution family is unique as a function on the parameter type. -/
theorem existsUnique_continuous_roots {X : Type*} [TopologicalSpace X]
    {f g : X → ℝ × ℝ → ℝ}
    (h : ∀ t, Bounds B μ₁ μ₂ ε₁₂ ε₂₁ (f t) (g t))
    (hK : ε₁₂ * ε₂₁ < μ₁ * μ₂)
    (hf : ∀ q ∈ B.carrier, Continuous (fun t => f t q))
    (hg : ∀ q ∈ B.carrier, Continuous (fun t => g t q)) :
    ∃! u : X → ℝ × ℝ, Continuous u ∧
      ∀ t, u t ∈ B.carrier ∧ f t (u t) = 0 ∧ g t (u t) = 0 := by
  classical
  let u (t : X) := Classical.choose ((h t).existsUnique_root hK)
  have hu (t : X) : u t ∈ B.carrier ∧ f t (u t) = 0 ∧ g t (u t) = 0 :=
    (Classical.choose_spec ((h t).existsUnique_root hK)).1
  refine ⟨u, ⟨continuous_roots h hK hf hg hu, hu⟩, ?_⟩
  intro v hv
  funext t
  exact (Classical.choose_spec ((h t).existsUnique_root hK)).2 (v t) (hv.2 t)

end L1Shooting

#print axioms L1Shooting.Bounds.inverse_bounds
#print axioms L1Shooting.Bounds.weighted_inverse
#print axioms L1Shooting.exists_positive_spectralGain
#print axioms L1Shooting.Bounds.spectral_inverse
#print axioms L1Shooting.Bounds.posterior
#print axioms L1Shooting.Bounds.perturbed_root
#print axioms L1Shooting.continuous_roots
#print axioms L1Shooting.existsUnique_continuous_roots

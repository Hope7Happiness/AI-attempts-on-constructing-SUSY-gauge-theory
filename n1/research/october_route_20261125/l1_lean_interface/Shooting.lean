import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.MetricSpace.Lipschitz
import Mathlib.Analysis.Normed.Group.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Two real shooting parameters on a closed rectangle

The parameters are coordinates of a *single* trial. The hypotheses below
belong to the two residuals evaluated at that trial. No physical residual,
source insertion, iteration or endpoint estimate is constructed here.

The proof uses two scalar intermediate value theorems. The first-coordinate
selector is Lipschitz. A positive Schur complement gives a quantitative
lower gain along its graph and hence uniqueness of the simultaneous root.
-/

set_option autoImplicit false

namespace L1Shooting

open Set

structure Box where
  xl : ℝ
  xu : ℝ
  yl : ℝ
  yu : ℝ
  x_order : xl ≤ xu
  y_order : yl ≤ yu

def Box.carrier (B : Box) : Set (ℝ × ℝ) := Icc B.xl B.xu ×ˢ Icc B.yl B.yu

/-- A calibrated first row. These inputs alone select the graph on which the
other physical source is tested. -/
structure FirstRow (B : Box) (μ₁ ε₁₂ : ℝ) (F : ℝ × ℝ → ℝ) : Prop where
  mu1_pos : 0 < μ₁
  eps12_nonneg : 0 ≤ ε₁₂
  contF : ContinuousOn F B.carrier
  gainF : ∀ {a b y : ℝ}, a ∈ Icc B.xl B.xu → b ∈ Icc B.xl B.xu → y ∈ Icc B.yl B.yu →
    a ≤ b → μ₁ * (b - a) ≤ F (b, y) - F (a, y)
  crossF : ∀ {x a b : ℝ}, x ∈ Icc B.xl B.xu → a ∈ Icc B.yl B.yu → b ∈ Icc B.yl B.yu →
    |F (x, a) - F (x, b)| ≤ ε₁₂ * |a - b|
  facesF : ∀ {y : ℝ}, y ∈ Icc B.yl B.yu → F (B.xl, y) ≤ 0 ∧ 0 ≤ F (B.xu, y)

/-- All continuity, gain, transverse variation and face tests are local to this box. -/
structure Bounds (B : Box) (μ₁ μ₂ ε₁₂ ε₂₁ : ℝ) (F G : ℝ × ℝ → ℝ) : Prop where
  mu1_pos : 0 < μ₁
  mu2_pos : 0 < μ₂
  eps12_nonneg : 0 ≤ ε₁₂
  eps21_nonneg : 0 ≤ ε₂₁
  contF : ContinuousOn F B.carrier
  contG : ContinuousOn G B.carrier
  gainF : ∀ {a b y : ℝ}, a ∈ Icc B.xl B.xu → b ∈ Icc B.xl B.xu → y ∈ Icc B.yl B.yu →
    a ≤ b → μ₁ * (b - a) ≤ F (b, y) - F (a, y)
  gainG : ∀ {x a b : ℝ}, x ∈ Icc B.xl B.xu → a ∈ Icc B.yl B.yu → b ∈ Icc B.yl B.yu →
    a ≤ b → μ₂ * (b - a) ≤ G (x, b) - G (x, a)
  crossF : ∀ {x a b : ℝ}, x ∈ Icc B.xl B.xu → a ∈ Icc B.yl B.yu → b ∈ Icc B.yl B.yu →
    |F (x, a) - F (x, b)| ≤ ε₁₂ * |a - b|
  crossG : ∀ {a b y : ℝ}, a ∈ Icc B.xl B.xu → b ∈ Icc B.xl B.xu → y ∈ Icc B.yl B.yu →
    |G (a, y) - G (b, y)| ≤ ε₂₁ * |a - b|
  facesF : ∀ {y : ℝ}, y ∈ Icc B.yl B.yu → F (B.xl, y) ≤ 0 ∧ 0 ≤ F (B.xu, y)
  facesG : ∀ {x : ℝ}, x ∈ Icc B.xl B.xu → G (x, B.yl) ≤ 0 ∧ 0 ≤ G (x, B.yu)

theorem Bounds.firstRow {B : Box} {μ₁ μ₂ ε₁₂ ε₂₁ : ℝ} {F G : ℝ × ℝ → ℝ}
    (h : Bounds B μ₁ μ₂ ε₁₂ ε₂₁ F G) : FirstRow B μ₁ ε₁₂ F :=
  ⟨h.mu1_pos, h.eps12_nonneg, h.contF, h.gainF, h.crossF, h.facesF⟩

/-- W6 (G) in its quadratic form supplies the ordered gain used in each row. -/
theorem ordered_gain_of_quadratic {f : ℝ → ℝ} {μ a b : ℝ} (hab : a ≤ b)
    (hq : μ * (b - a) ^ 2 ≤ (f b - f a) * (b - a)) :
    μ * (b - a) ≤ f b - f a := by
  rcases eq_or_lt_of_le hab with rfl | hlt
  · simp
  · apply (mul_le_mul_iff_left₀ (sub_pos.mpr hlt)).mp
    simpa only [pow_two, mul_assoc] using hq

/-- W6 (Br) implies both face signs for one row of a symmetric rectangle.
Apply again with the roles of x and y exchanged for the second row. -/
theorem faces_of_balance {r s μ ε : ℝ} {f : ℝ → ℝ → ℝ}
    (hr : 0 ≤ r) (hε : 0 ≤ ε)
    (gain : ∀ {a b y : ℝ}, a ∈ Icc (-r) r → b ∈ Icc (-r) r → y ∈ Icc (-s) s →
      a ≤ b → μ * (b - a) ≤ f b y - f a y)
    (mid : ∀ y ∈ Icc (-s) s, |f 0 y - f 0 0| ≤ ε * |y|)
    (balance : |f 0 0| + ε * s ≤ μ * r) {y : ℝ} (hy : y ∈ Icc (-s) s) :
    f (-r) y ≤ 0 ∧ 0 ≤ f r y := by
  have h0 : (0 : ℝ) ∈ Icc (-r) r := ⟨neg_nonpos.mpr hr, hr⟩
  have hends : -r ≤ r := h0.1.trans h0.2
  have hyabs : |y| ≤ s := abs_le.mpr hy
  have variation := (mid y hy).trans (mul_le_mul_of_nonneg_left hyabs hε)
  have bound : |f 0 y| ≤ μ * r := calc
    |f 0 y| ≤ |f 0 y - f 0 0| + |f 0 0| := by simpa using (abs_sub_le (f 0 y) (f 0 0) 0)
    _ ≤ ε * s + |f 0 0| := add_le_add variation le_rfl
    _ ≤ μ * r := by linarith only [balance]
  obtain ⟨hlo, hhi⟩ := abs_le.mp bound
  have left := gain (left_mem_Icc.mpr hends) h0 hy h0.1
  have right := gain h0 (right_mem_Icc.mpr hends) hy h0.2
  constructor <;> linarith only [left, right, hlo, hhi]

private theorem gain_abs {f : ℝ → ℝ} {I : Set ℝ} {μ : ℝ}
    (gain : ∀ {a b : ℝ}, a ∈ I → b ∈ I → a ≤ b → μ * (b - a) ≤ f b - f a)
    {a b : ℝ} (ha : a ∈ I) (hb : b ∈ I) : μ * |a - b| ≤ |f a - f b| := by
  rcases le_total b a with hab | hba
  · rw [abs_of_nonneg (sub_nonneg.mpr hab)]
    exact (gain hb ha hab).trans (le_abs_self _)
  · rw [abs_sub_comm a b, abs_sub_comm (f a) (f b), abs_of_nonneg (sub_nonneg.mpr hba)]
    exact (gain ha hb hba).trans (le_abs_self _)

private theorem graph_zero_of_endpoints {B : Box} {F G : ℝ × ℝ → ℝ} {r : ℝ → ℝ}
    (root : ∀ y ∈ Icc B.yl B.yu, r y ∈ Icc B.xl B.xu ∧ F (r y, y) = 0)
    (cr : ContinuousOn r (Icc B.yl B.yu)) (contG : ContinuousOn G B.carrier)
    (lo : ∀ x ∈ Icc B.xl B.xu, F (x, B.yl) = 0 → G (x, B.yl) ≤ 0)
    (hi : ∀ x ∈ Icc B.xl B.xu, F (x, B.yu) = 0 → 0 ≤ G (x, B.yu)) :
    ∃ s ∈ Icc B.yl B.yu, G (r s, s) = 0 := by
  let g (y : ℝ) := G (r y, y)
  have cg : ContinuousOn g (Icc B.yl B.yu) := contG.comp (cr.prodMk continuousOn_id)
    (fun y hy => ⟨(root y hy).1, hy⟩)
  have hl : B.yl ∈ Icc B.yl B.yu := ⟨le_rfl, B.y_order⟩
  have hu : B.yu ∈ Icc B.yl B.yu := ⟨B.y_order, le_rfl⟩
  obtain ⟨s, hs, gs⟩ := intermediate_value_Icc B.y_order cg
    (show (0 : ℝ) ∈ Icc (g B.yl) (g B.yu) from
      ⟨lo _ (root _ hl).1 (root _ hl).2, hi _ (root _ hu).1 (root _ hu).2⟩)
  exact ⟨s, hs, gs⟩

namespace FirstRow

variable {B : Box} {μ₁ ε₁₂ : ℝ} {F : ℝ × ℝ → ℝ} (h : FirstRow B μ₁ ε₁₂ F)
include h

/-- On each horizontal slice the first scalar equation has a unique solution. -/
theorem fiber_root {y : ℝ} (hy : y ∈ Icc B.yl B.yu) :
    ∃! x : ℝ, x ∈ Icc B.xl B.xu ∧ F (x, y) = 0 := by
  have hc : ContinuousOn (fun x => F (x, y)) (Icc B.xl B.xu) :=
    h.contF.comp (continuousOn_id.prodMk continuousOn_const) (fun _ hx => ⟨hx, hy⟩)
  obtain ⟨x, hx, fx⟩ := intermediate_value_Icc (f := fun u : ℝ => F (u, y)) B.x_order hc
    (show (0 : ℝ) ∈ Icc (F (B.xl, y)) (F (B.xu, y)) from h.facesF hy)
  refine ⟨x, ⟨hx, fx⟩, ?_⟩
  intro u hu
  have he := gain_abs (f := fun a => F (a, y)) (fun ha hb => h.gainF ha hb hy) hu.1 hx
  simp only [hu.2, fx, sub_self, abs_zero] at he
  exact sub_eq_zero.mp (abs_eq_zero.mp (le_antisymm
    (nonpos_of_mul_nonpos_right he h.mu1_pos) (abs_nonneg _)))

/-- The selected first root has Lipschitz constant ε₁₂/μ₁ on the closed second interval. -/
theorem selector : ∃ r : ℝ → ℝ,
    (∀ y ∈ Icc B.yl B.yu, r y ∈ Icc B.xl B.xu ∧ F (r y, y) = 0) ∧
    LipschitzOnWith ⟨ε₁₂ / μ₁, div_nonneg h.eps12_nonneg h.mu1_pos.le⟩ r (Icc B.yl B.yu) := by
  classical
  let r (y : ℝ) := if hy : y ∈ Icc B.yl B.yu then (h.fiber_root hy).exists.choose else B.xl
  have root (y : ℝ) (hy : y ∈ Icc B.yl B.yu) : r y ∈ Icc B.xl B.xu ∧ F (r y, y) = 0 := by
    simp only [r, dif_pos hy]
    exact (h.fiber_root hy).exists.choose_spec
  refine ⟨r, root, LipschitzOnWith.of_dist_le_mul ?_⟩
  intro a ha b hb
  have he : μ₁ * |r a - r b| ≤ ε₁₂ * |a - b| := calc
    μ₁ * |r a - r b| ≤ |F (r a, a) - F (r b, a)| :=
      gain_abs (f := fun x => F (x, a)) (fun hx hx' => h.gainF hx hx' ha)
        (root a ha).1 (root b hb).1
    _ = |F (r b, a) - F (r b, b)| := by simp [(root a ha).2, (root b hb).2]
    _ ≤ _ := h.crossF (root b hb).1 ha hb
  change |r a - r b| ≤ ε₁₂ / μ₁ * |a - b|
  rw [div_mul_eq_mul_div₀, le_div_iff₀ h.mu1_pos, mul_comm]
  exact he

/-- The second source needs opposite signs only at the two calibrated endpoint
trials. Every endpoint slice has exactly one such trial by `fiber_root`. -/
theorem exists_root_on_graph (G : ℝ × ℝ → ℝ) (contG : ContinuousOn G B.carrier)
    (lo : ∀ x ∈ Icc B.xl B.xu, F (x, B.yl) = 0 → G (x, B.yl) ≤ 0)
    (hi : ∀ x ∈ Icc B.xl B.xu, F (x, B.yu) = 0 → 0 ≤ G (x, B.yu)) :
    ∃ p ∈ B.carrier, F p = 0 ∧ G p = 0 := by
  obtain ⟨r, root, rlip⟩ := h.selector
  obtain ⟨s, hs, gs⟩ := graph_zero_of_endpoints root rlip.continuousOn contG lo hi
  exact ⟨(r s, s), ⟨(root s hs).1, hs⟩, (root s hs).2, gs⟩

end FirstRow

namespace Bounds

variable {B : Box} {μ₁ μ₂ ε₁₂ ε₂₁ : ℝ} {F G : ℝ × ℝ → ℝ}
variable (h : Bounds B μ₁ μ₂ ε₁₂ ε₂₁ F G)
include h

/-- Compare to a corner of the same rectangle in each coordinate. -/
theorem coordinate_bounds {p q : ℝ × ℝ} (hp : p ∈ B.carrier) (hq : q ∈ B.carrier) :
    μ₁ * |p.1 - q.1| ≤ |F p - F q| + ε₁₂ * |p.2 - q.2| ∧
    μ₂ * |p.2 - q.2| ≤ |G p - G q| + ε₂₁ * |p.1 - q.1| := by
  constructor
  · calc
      μ₁ * |p.1 - q.1| ≤ |F p - F (q.1, p.2)| :=
        gain_abs (f := fun x => F (x, p.2)) (fun ha hb => h.gainF ha hb hp.2) hp.1 hq.1
      _ ≤ |F p - F q| + |F q - F (q.1, p.2)| := abs_sub_le _ _ _
      _ ≤ _ := by
        rw [abs_sub_comm (F q)]
        exact add_le_add le_rfl (h.crossF hq.1 hp.2 hq.2)
  · calc
      μ₂ * |p.2 - q.2| ≤ |G p - G (p.1, q.2)| :=
        gain_abs (f := fun y => G (p.1, y)) (fun ha hb => h.gainG hp.1 ha hb) hp.2 hq.2
      _ ≤ |G p - G q| + |G q - G (p.1, q.2)| := abs_sub_le _ _ _
      _ ≤ _ := by
        rw [abs_sub_comm (G q)]
        exact add_le_add le_rfl (h.crossG hp.1 hq.1 hq.2)

/-- First scalar IVT for a row of the simultaneous problem. -/
theorem fiber_root {y : ℝ} (hy : y ∈ Icc B.yl B.yu) :
    ∃! x : ℝ, x ∈ Icc B.xl B.xu ∧ F (x, y) = 0 := h.firstRow.fiber_root hy

theorem selector : ∃ r : ℝ → ℝ,
    (∀ y ∈ Icc B.yl B.yu, r y ∈ Icc B.xl B.xu ∧ F (r y, y) = 0) ∧
    LipschitzOnWith ⟨ε₁₂ / μ₁, div_nonneg h.eps12_nonneg h.mu1_pos.le⟩ r (Icc B.yl B.yu) :=
  h.firstRow.selector

/-- Lower signed gain of the second residual restricted to the zero graph of the first. -/
theorem reduced_gain {r : ℝ → ℝ}
    (rmem : ∀ y ∈ Icc B.yl B.yu, r y ∈ Icc B.xl B.xu)
    (rlip : LipschitzOnWith ⟨ε₁₂ / μ₁, div_nonneg h.eps12_nonneg h.mu1_pos.le⟩ r (Icc B.yl B.yu))
    {a b : ℝ} (ha : a ∈ Icc B.yl B.yu) (hb : b ∈ Icc B.yl B.yu) (hab : a ≤ b) :
    (μ₂ - ε₂₁ * (ε₁₂ / μ₁)) * (b - a) ≤ G (r b, b) - G (r a, a) := by
  have own := h.gainG (rmem a ha) ha hb hab
  have cross := h.crossG (rmem a ha) (rmem b hb) hb
  have lip := rlip.dist_le_mul b hb a ha
  change |r b - r a| ≤ ε₁₂ / μ₁ * |b - a| at lip
  rw [abs_of_nonneg (sub_nonneg.mpr hab), abs_sub_comm (r b)] at lip
  have cost := (le_abs_self (G (r a, b) - G (r b, b))).trans
    (cross.trans (mul_le_mul_of_nonneg_left lip h.eps21_nonneg))
  linarith only [own, cost]

/-- The second scalar IVT only needs the first root graph and the two horizontal face signs. -/
private theorem graph_zero {r : ℝ → ℝ}
    (root : ∀ y ∈ Icc B.yl B.yu, r y ∈ Icc B.xl B.xu ∧ F (r y, y) = 0)
    (rlip : LipschitzOnWith ⟨ε₁₂ / μ₁, div_nonneg h.eps12_nonneg h.mu1_pos.le⟩ r (Icc B.yl B.yu)) :
    ∃ s ∈ Icc B.yl B.yu, G (r s, s) = 0 := by
  exact graph_zero_of_endpoints root rlip.continuousOn h.contG
    (fun _ hx _ => (h.facesG hx).1) (fun _ hx _ => (h.facesG hx).2)

/-- Existence holds without strict M-matrix dominance. -/
theorem exists_root : ∃ p ∈ B.carrier, F p = 0 ∧ G p = 0 := by
  obtain ⟨r, root, rlip⟩ := h.selector
  obtain ⟨s, hs, gs⟩ := h.graph_zero root rlip
  exact ⟨(r s, s), ⟨(root s hs).1, hs⟩, (root s hs).2, gs⟩

/-- Two scalar IVTs give existence; positivity of the reduced gain gives uniqueness in the box. -/
theorem existsUnique_root (hK : ε₁₂ * ε₂₁ < μ₁ * μ₂) :
    ∃! p : ℝ × ℝ, p ∈ B.carrier ∧ F p = 0 ∧ G p = 0 := by
  obtain ⟨r, root, rlip⟩ := h.selector
  let J := Icc B.yl B.yu
  let g (y : ℝ) := G (r y, y)
  obtain ⟨s, hs, gs⟩ := h.graph_zero root rlip
  refine ⟨(r s, s), ⟨⟨(root s hs).1, hs⟩, (root s hs).2, gs⟩, ?_⟩
  rintro ⟨u, v⟩ ⟨hbox, hF, hG⟩
  have hv : v ∈ J := hbox.2
  have ux : u = r v := (h.fiber_root hv).unique ⟨hbox.1, hF⟩ (root v hv)
  subst u
  have hg : g v = 0 := hG
  have gain_pos : 0 < μ₂ - ε₂₁ * (ε₁₂ / μ₁) := by
    apply sub_pos.mpr
    rw [← mul_div_assoc, div_lt_iff₀ h.mu1_pos]
    linarith only [hK]
  have he := gain_abs (f := g) (I := J) (μ := μ₂ - ε₂₁ * (ε₁₂ / μ₁))
    (fun ha hb hab => h.reduced_gain (fun y hy => (root y hy).1) rlip ha hb hab) hv hs
  have hgs : g s = 0 := gs
  rw [hg, hgs, sub_self, abs_zero] at he
  have vs : v = s := sub_eq_zero.mp (abs_eq_zero.mp (le_antisymm
    (nonpos_of_mul_nonpos_right he gain_pos) (abs_nonneg _)))
  subst v
  rfl

end Bounds
end L1Shooting

#print axioms L1Shooting.ordered_gain_of_quadratic
#print axioms L1Shooting.faces_of_balance
#print axioms L1Shooting.FirstRow.selector
#print axioms L1Shooting.FirstRow.exists_root_on_graph
#print axioms L1Shooting.Bounds.coordinate_bounds
#print axioms L1Shooting.Bounds.reduced_gain
#print axioms L1Shooting.Bounds.exists_root
#print axioms L1Shooting.Bounds.existsUnique_root

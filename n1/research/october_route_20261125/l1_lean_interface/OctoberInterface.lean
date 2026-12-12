import Mathlib.Topology.MetricSpace.Pseudo.Lemmas
import Mathlib.Topology.Constructions
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Topology.Order.IsLUB
import Mathlib.Algebra.Module.LinearMap.Defs
import Mathlib.Tactic.Linarith

/-!
# Original October interfaces of Issue 123

Note 14, §§2–3 and ROUTE §1 at cfdabc5d342474f46eaf425c24367afaa7c2d2e3.
The two multilevel assertions are specified as propositions. We prove the
reduction of Theorem S to the extension and Miranda suppliers, and S2 from S.
The rectangle theorem in Shooting is a separate, proved one-step result.
-/

set_option autoImplicit false
noncomputable section

namespace L1October
open Set Filter
open scoped Topology

abbrev Point := ℝ × ℝ

structure Window where
  lower : Point
  upper : Point

def Window.points (w : Window) : Set Point :=
  Icc w.lower.1 w.upper.1 ×ˢ Icc w.lower.2 w.upper.2

/-- Raw two-coordinate gates of N14 (2.1), with no monotonicity in the interior. -/
def Gates (fine coarse : Window) (v u : Point) : Prop :=
  (v.1 = fine.lower.1 → u.1 < coarse.lower.1) ∧
  (v.1 = fine.upper.1 → coarse.upper.1 < u.1) ∧
  (v.2 = fine.lower.2 → u.2 < coarse.lower.2) ∧
  (v.2 = fine.upper.2 → coarse.upper.2 < u.2)

/-- Data of N14 Theorem S, §2. Only the restrictions of the c k matter. -/
structure GateChain (N : ℕ) (w : ℕ → Window) (X : ℕ → Set Point)
    (c : ℕ → Point → Point) : Prop where
  depth : 0 < N
  bottom : (w 0).lower.1 ≤ (w 0).upper.1 ∧ (w 0).lower.2 ≤ (w 0).upper.2
  interior : ∀ k, 0 < k → k ≤ N →
    (w k).lower.1 < (w k).upper.1 ∧ (w k).lower.2 < (w k).upper.2
  top_set : X N = (w N).points
  top_map : ∀ x ∈ X N, c N x = x
  continuous : ∀ k < N, ContinuousOn (c k) (X (k+1))
  survivors : ∀ k < N, X k = {x ∈ X (k+1) | c k x ∈ (w k).points}
  gates : ∀ k < N, ∀ x ∈ X (k+1), Gates (w (k+1)) (w k) (c (k+1) x) (c k x)

/-- Every nested survivor set is compact, including an empty one. -/
theorem GateChain.compact {N : ℕ} {w : ℕ → Window} {X : ℕ → Set Point}
    {c : ℕ → Point → Point} (h : GateChain N w X c) (k : ℕ) (hk : k ≤ N) :
    IsCompact (X k) := by
  induction hk using Nat.decreasingInduction with
  | self =>
    rw [h.top_set]
    exact (ConditionallyCompleteLinearOrder.isCompact_Icc _ _).prod
      (ConditionallyCompleteLinearOrder.isCompact_Icc _ _)
  | of_succ k hk ih =>
    rw [h.survivors k hk]
    exact ih.of_isClosed_subset
      ((h.continuous k hk).preimage_isClosed_of_isClosed ih.isClosed
        (isClosed_Icc.prod isClosed_Icc)) (fun _ hx => hx.1)

/-- Theorem S in dimension two. -/
def TheoremS₂ : Prop :=
  ∀ (N : ℕ) (w : ℕ → Window) (X : ℕ → Set Point) (c : ℕ → Point → Point),
    GateChain N w X c → ∀ p ∈ (w 0).points, ∃ x ∈ X 1, c 0 x = p

/-- Two-dimensional Poincaré–Miranda (translated to a target p). -/
def Miranda₂ : Prop :=
  ∀ (w : Window), w.lower.1 < w.upper.1 → w.lower.2 < w.upper.2 →
    ∀ (f : Point → Point), ContinuousOn f w.points → ∀ p : Point,
    (∀ x ∈ w.points,
      (x.1 = w.lower.1 → (f x).1 ≤ p.1) ∧ (x.1 = w.upper.1 → p.1 ≤ (f x).1) ∧
      (x.2 = w.lower.2 → (f x).2 ≤ p.2) ∧ (x.2 = w.upper.2 → p.2 ≤ (f x).2)) →
    ∃ x ∈ w.points, f x = p

/-- The scalar extension step in N14 §2, Steps 2–3. Agreement is on the
surviving domain; only the real coordinate maps need extension. -/
structure Extensions (N : ℕ) (w : ℕ → Window) (X : ℕ → Set Point)
    (c g : ℕ → Point → Point) : Prop where
  top_id : ∀ x ∈ (w N).points, g N x = x
  cont : ∀ k ≤ N, ContinuousOn (g k) (w N).points
  agrees : ∀ k < N, ∀ x ∈ X (k+1), g k x = c k x
  propagate : ∀ k < N, ∀ x ∈ (w N).points,
    ((g (k+1) x).1 ≤ (w (k+1)).lower.1 → (g k x).1 < (w k).lower.1) ∧
    ((w (k+1)).upper.1 ≤ (g (k+1) x).1 → (w k).upper.1 < (g k x).1) ∧
    ((g (k+1) x).2 ≤ (w (k+1)).lower.2 → (g k x).2 < (w k).lower.2) ∧
    ((w (k+1)).upper.2 ≤ (g (k+1) x).2 → (w k).upper.2 < (g k x).2)

def HasExtensions : Prop :=
  ∀ (N : ℕ) (w : ℕ → Window) (X : ℕ → Set Point) (c : ℕ → Point → Point),
    GateChain N w X c → ∃ g, Extensions N w X c g

private theorem toBottom {N : ℕ} {P : ℕ → Prop} (descend : ∀ k < N, P (k+1) → P k)
    (top : P N) : P 0 := by
  have all (k : ℕ) (hk : k ≤ N) : P k := by
    induction hk using Nat.decreasingInduction with
    | self => exact top
    | of_succ k hk ih => exact descend k hk ih
  exact all 0 (Nat.zero_le _)

/-- N14 Steps 4–8, checked independently of its two topological suppliers.
This proof returns to the survivor domains, which need not be rectangles. -/
theorem shooting_of_extensions_and_miranda (extend : HasExtensions) (miranda : Miranda₂) :
    TheoremS₂ := by
  intro N w X c h p hp
  obtain ⟨g, e⟩ := extend N w X c h
  obtain ⟨bx, by'⟩ := h.interior N h.depth le_rfl
  obtain ⟨x, hx, htarget⟩ := miranda (w N) bx by' (g 0) (e.cont 0 (Nat.zero_le _)) p (by
    intro x hx
    have idtop := e.top_id x hx
    have gates := fun k hk => e.propagate k hk x hx
    refine ⟨?_, ?_, ?_, ?_⟩
    · intro side
      apply le_trans _ hp.1.1
      apply toBottom (N := N) (P := fun i => (g i x).1 ≤ (w i).lower.1)
        (fun k hk ineq => ((gates k hk).1 ineq).le)
      rw [idtop, side]
    · intro side
      apply le_trans hp.1.2
      apply toBottom (N := N) (P := fun i => (w i).upper.1 ≤ (g i x).1)
        (fun k hk ineq => ((gates k hk).2.1 ineq).le)
      rw [idtop, side]
    · intro side
      apply le_trans _ hp.2.1
      apply toBottom (N := N) (P := fun i => (g i x).2 ≤ (w i).lower.2)
        (fun k hk ineq => ((gates k hk).2.2.1 ineq).le)
      rw [idtop, side]
    · intro side
      apply le_trans hp.2.2
      apply toBottom (N := N) (P := fun i => (w i).upper.2 ≤ (g i x).2)
        (fun k hk ineq => ((gates k hk).2.2.2 ineq).le)
      rw [idtop, side])
  have inside (k : ℕ) (hk : k ≤ N) : g k x ∈ (w k).points := by
    induction k with
    | zero => simpa [htarget] using hp
    | succ k ih =>
      have hcurrent := ih (Nat.le_of_succ_le hk)
      obtain ⟨lo₁, hi₁, lo₂, hi₂⟩ := e.propagate k hk x hx
      exact ⟨⟨le_of_not_gt (fun hbad => (hcurrent.1.1.not_gt (lo₁ hbad.le))),
                le_of_not_gt (fun hbad => (hcurrent.1.2.not_gt (hi₁ hbad.le)))⟩,
              ⟨le_of_not_gt (fun hbad => (hcurrent.2.1.not_gt (lo₂ hbad.le))),
                le_of_not_gt (fun hbad => (hcurrent.2.2.not_gt (hi₂ hbad.le)))⟩⟩
  have survives (k : ℕ) (hk : k ≤ N) : x ∈ X k := by
    induction hk using Nat.decreasingInduction with
    | self => rwa [h.top_set]
    | of_succ k hk ih =>
      rw [h.survivors k hk]
      exact ⟨ih, e.agrees k hk x ih ▸ inside k hk.le⟩
  have h₁ := survives 1 h.depth
  exact ⟨x, h₁, (e.agrees 0 h.depth x h₁).symm.trans htarget⟩

universe u v w

/-- Planar form of the scalar, fixed-label and activity continuity clauses
of October Shoot/Criteria.lean:51–61, with a second coordinate μ.
The supplied deviation and label maps describe the chosen activity class. -/
structure Surface₂ {R : Type u} {Regular : Type v} {Forced : Type w}
    (β μ vacuum : R → ℝ) (reg : R → Regular) (forced : R → Forced)
    (deviation : R → R → ℝ → Prop) {X : Set Point} (f : X → R) : Prop where
  beta : Continuous (fun x => β (f x))
  mass : Continuous (fun x => μ (f x))
  vacuum_cont : Continuous (fun x => vacuum (f x))
  reg_fixed : ∀ x y, reg (f x) = reg (f y)
  forced_fixed : ∀ x y, forced (f x) = forced (f y)
  activity : ∀ ε : ℝ, 0 < ε → ∀ x, ∀ᶠ y in 𝓝 x, deviation (f x) (f y) ε

theorem Surface₂.restrict {R : Type u} {Regular : Type v} {Forced : Type w}
    {β μ vacuum : R → ℝ} {reg : R → Regular} {forced : R → Forced}
    {deviation : R → R → ℝ → Prop} {X Y : Set Point} {f : X → R}
    (h : Surface₂ β μ vacuum reg forced deviation f) (sub : Y ⊆ X) :
    Surface₂ β μ vacuum reg forced deviation (f ∘ Set.inclusion sub) := by
  exact ⟨h.beta.comp (continuous_inclusion sub), h.mass.comp (continuous_inclusion sub),
    h.vacuum_cont.comp (continuous_inclusion sub),
    fun x y => h.reg_fixed _ _, fun x y => h.forced_fixed _ _,
    fun ε hε x => (continuous_inclusion sub).continuousAt (h.activity ε hε _)⟩

/-- s, β̄ and the scale increments l_k = log L_k of N14. Only l_k enters the
recipe. Any positive real increment is permissible (take L_k = exp l_k).
drift k denotes the note's δ_(k+1). -/
structure Calendar where
  slope : ℝ
  bar : ℝ
  logScale : ℕ → ℝ
  drift : ℕ → ℝ
  radius : ℕ → ℝ

def Calendar.scale (a : Calendar) (k : ℕ) : ℝ := (Finset.range k).sum a.logScale

def Calendar.window (a : Calendar) (k : ℕ) : Window :=
  ⟨(a.bar + a.slope / 2 * a.scale k, -a.radius k),
   (a.bar + 2 * a.slope * a.scale k, a.radius k)⟩

def Calendar.Valid (a : Calendar) (N : ℕ) : Prop :=
  0 < a.slope ∧ 0 < a.bar ∧ a.radius 0 = 0 ∧
  (∀ k, 0 < k → k ≤ N → 0 < a.radius k) ∧
  ∀ k < N, 0 < a.logScale k ∧ 0 ≤ a.drift k ∧ a.drift k ≤ a.slope / 4 * a.logScale k

/-- S-i/S-ii for N14. Domains are subtypes, so even an empty survivor set
does not require choosing a default representation outside the legal domain. -/
structure Recipe (R : ℕ → Type u) where
  coordinate : ∀ k, R k → Point
  lives : ∀ k, R k → Prop
  relays : ∀ k, R k → R (k+1) → Prop
  starter : ∀ N, R N → Prop
  surface : ∀ k (X : Set Point), (X → R k) → Prop
  continuous_coordinates : ∀ k X f, IsCompact X → surface k X f →
    Continuous (coordinate k ∘ f)
  restrict_surface : ∀ k X f, IsCompact X → surface k X f →
    ∀ (Y : Set Point) (sub : Y ⊆ X), IsCompact Y → surface k Y (f ∘ Set.inclusion sub)

/-- H1–H4 including the identity map of *both* finest coordinates (corrected
W6 Prop 4.1). F is supplied explicitly to preserve C6 in the conclusion. -/
structure Assembly {R : ℕ → Type u} (s : Recipe R) (a : Calendar) (N : ℕ)
    (F : (a.window N).points → R N) : Prop where
  coupling : ∀ k < N, ∀ u v, s.relays k u v →
    |(s.coordinate (k+1) v).1 - (s.coordinate k u).1 - a.slope * a.logScale k| ≤ a.drift k
  mass_gate : ∀ k < N, ∀ u v, s.relays k u v →
    ((s.coordinate (k+1) v).2 = a.radius (k+1) → a.radius k < (s.coordinate k u).2) ∧
    ((s.coordinate (k+1) v).2 = -a.radius (k+1) → (s.coordinate k u).2 < -a.radius k)
  initial_surface : s.surface N (a.window N).points F
  initial : ∀ x, s.coordinate N (F x) = x.val ∧ s.lives N (F x) ∧ s.starter N (F x)
  advances : ∀ k < N, ∀ (X : Set Point), X.Nonempty → IsCompact X →
    ∀ Q : X → R (k+1), s.surface (k+1) X Q →
    (∀ x, s.lives (k+1) (Q x) ∧ s.coordinate (k+1) (Q x) ∈ (a.window (k+1)).points) →
    ∃ T : X → R k, s.surface k X T ∧ ∀ x, s.lives k (T x) ∧ s.relays k (T x) (Q x)

/-- Corrected W6 assembly, P1: predictor plus bounded solved reset supplies H1. -/
theorem couplingGate {fine coarse predictor reset step drift radius : ℝ}
    (output : coarse = fine + predictor + reset) (dial : |reset| ≤ radius)
    (budget : |predictor + step| + radius ≤ drift) :
    |fine - coarse - step| ≤ drift := by
  obtain ⟨rlo, rhi⟩ := abs_le.mp dial
  have plo := neg_abs_le (predictor + step)
  have phi := le_abs_self (predictor + step)
  apply abs_le.mpr
  constructor <;> linarith

/-- Corrected W6 assembly, P2/P3: the predictor error plus the solved mass
reset must fit σ. In the formula below p is z L and pmin is z_min L.
The strict margin is ρ + σ; pmin > 1 is unnecessary. -/
theorem massGate {mFine mCoarse predictor p pmin rFine rCoarse τ rDial σ : ℝ}
    (gain : pmin ≤ p) (hr : 0 ≤ rFine)
    (mapError : |predictor - p * mFine| ≤ τ)
    (resetError : |mCoarse - predictor| ≤ rDial) (budget : τ + rDial ≤ σ)
    (schedule : pmin * rFine = 2 * (rCoarse + σ)) (margin : 0 < rCoarse + σ) :
    (mFine = rFine → rCoarse < mCoarse) ∧ (mFine = -rFine → mCoarse < -rCoarse) := by
  obtain ⟨mlo, mhi⟩ := abs_le.mp mapError
  obtain ⟨rlo, rhi⟩ := abs_le.mp resetError
  have h := mul_le_mul_of_nonneg_right gain hr
  constructor
  · rintro rfl
    linarith
  · intro he
    rw [he, mul_neg] at mhi
    linarith

/-- C5 from a single relaying trail. This uses the actual H1 error
at every preceding level. The drift costs add along that same trail. -/
theorem accumulatedDrift (a : Calendar) (N : ℕ) (β : ℕ → ℝ) (atBase : β 0 = a.bar)
    (relay : ∀ k < N, |β (k+1) - β k - a.slope * a.logScale k| ≤ a.drift k)
    (k : ℕ) (hk : k ≤ N) :
    |β k - a.bar - a.slope * a.scale k| ≤ (Finset.range k).sum a.drift := by
  induction k with
  | zero => simp [atBase, Calendar.scale]
  | succ k ih =>
    have old := ih (Nat.le_of_succ_le hk)
    obtain ⟨prevLo, prevHi⟩ := abs_le.mp old
    obtain ⟨stepLo, stepHi⟩ := abs_le.mp (relay k hk)
    rw [Calendar.scale, Finset.sum_range_succ, Finset.sum_range_succ, mul_add]
    change -((Finset.range k).sum a.drift) ≤ β k - a.bar -
      a.slope * (Finset.range k).sum a.logScale at prevLo
    change β k - a.bar - a.slope * (Finset.range k).sum a.logScale ≤
      (Finset.range k).sum a.drift at prevHi
    apply abs_le.mpr
    constructor <;> linarith

/-- H1/H2 imply the strict face gates used by Theorem S at a single
level, for the two coordinates of the same relaying pair. -/
theorem Assembly.outward {R : ℕ → Type u} {s : Recipe R} {a : Calendar} {N : ℕ}
    {F : (a.window N).points → R N} (h : Assembly s a N F) (ha : a.Valid N)
    (k : ℕ) (hk : k < N) (u : R k) (v : R (k+1)) (uv : s.relays k u v) :
    Gates (a.window (k+1)) (a.window k) (s.coordinate (k+1) v) (s.coordinate k u) := by
  obtain ⟨hSlope, _, _, _, perStep⟩ := ha
  obtain ⟨logPos, _, bound⟩ := perStep k hk
  obtain ⟨lo, hi⟩ := abs_le.mp (h.coupling k hk u v uv)
  obtain ⟨upper, lower⟩ := h.mass_gate k hk u v uv
  have scaleStep : a.scale (k+1) = a.scale k + a.logScale k :=
    Finset.sum_range_succ a.logScale k
  have inc := mul_pos hSlope logPos
  unfold Gates Calendar.window
  dsimp only
  refine ⟨?_, ?_, lower, upper⟩
  · intro side
    rw [scaleStep] at side
    nlinarith only [lo, side, bound, inc]
  · intro side
    rw [scaleStep] at side
    nlinarith only [hi, side, bound, inc]

/-- C1–C6. No representation is required at a padding level above N. -/
def HasTrail {R : ℕ → Type u} (s : Recipe R) (a : Calendar) (N : ℕ)
    (F : (a.window N).points → R N) : Prop :=
  ∃ τ : ∀ k, k ≤ N → R k,
    s.starter N (τ N le_rfl) ∧
    (∀ k (hk : k ≤ N), s.lives k (τ k hk)) ∧
    (∀ k (hk : k < N), s.relays k (τ k hk.le) (τ (k+1) hk)) ∧
    (∀ k (hk : k ≤ N), s.coordinate k (τ k hk) ∈ (a.window k).points) ∧
    s.coordinate 0 (τ 0 (Nat.zero_le N)) = (a.bar, 0) ∧
    (∀ k (hk : k ≤ N), |(s.coordinate k (τ k hk)).1 - a.bar - a.slope * a.scale k| ≤
      (Finset.range k).sum a.drift) ∧
    ∃ x : (a.window N).points, τ N le_rfl = F x ∧ s.coordinate N (τ N le_rfl) = x.val

/-- N14 Corollary S2, as a statement, with all four assembly hypotheses. -/
def CorollaryS₂ : Prop :=
  ∀ (R : ℕ → Type u) (s : Recipe R) (a : Calendar) (N : ℕ), 0 < N → a.Valid N →
    ∀ F : (a.window N).points → R N, Assembly s a N F → HasTrail s a N F

section RecipeAssembly

variable {R : ℕ → Type u} {s : Recipe R} {a : Calendar} {N : ℕ}
variable {F : (a.window N).points → R N}

private structure LevelStep (s : Recipe R) (a : Calendar) (k : ℕ)
    (coarse fine : Set Point) (cc cf : Point → Point)
    (uc : Point → Option (R k)) (uf : Point → Option (R (k+1))) : Prop where
  continuous : ContinuousOn cc fine
  domain : coarse = {x ∈ fine | cc x ∈ (a.window k).points}
  gates : ∀ x ∈ fine, Gates (a.window (k+1)) (a.window k) (cf x) (cc x)
  relay : ∀ x ∈ fine, ∃ u v, uc x = some u ∧ uf x = some v ∧
    s.coordinate k u = cc x ∧ s.lives k u ∧ s.relays k u v

/-- The partial history carries a representation only where it is defined.
Outside legal domains its Option value may be none. -/
private structure Partial (s : Recipe R) (a : Calendar) (N : ℕ)
    (F : (a.window N).points → R N) (k : ℕ) where
  X : ℕ → Set Point
  c : ℕ → Point → Point
  state : ∀ j, Point → Option (R j)
  top_set : X N = (a.window N).points
  top_coord : ∀ x ∈ (a.window N).points, c N x = x
  top_rep : ∀ x : (a.window N).points, state N x.val = some (F x)
  steps : ∀ j, k ≤ j → j < N → LevelStep s a j (X j) (X (j+1))
    (c j) (c (j+1)) (state j) (state (j+1))
  compact : IsCompact (X k)
  Q : X k → R k
  surface : (X k).Nonempty → s.surface k (X k) Q
  valid : ∀ x : X k, state k x.val = some (Q x) ∧ s.lives k (Q x) ∧
    s.coordinate k (Q x) = c k x.val ∧ c k x.val ∈ (a.window k).points

private def initialPartial (h : Assembly s a N F) : Partial s a N F N := by
  classical
  let st (x : Point) : Option (R N) := if hx : x ∈ (a.window N).points then some (F ⟨x,hx⟩) else none
  exact {
    X := fun _ => (a.window N).points
    c := fun _ => id
    state := Function.update (fun j (_ : Point) => (none : Option (R j))) N st
    top_set := rfl
    top_coord := fun _ _ => rfl
    top_rep := fun x => by simp [st,x.property]
    steps := fun _ hk hn => ((not_lt_of_ge hk) hn).elim
    compact := (ConditionallyCompleteLinearOrder.isCompact_Icc _ _).prod
      (ConditionallyCompleteLinearOrder.isCompact_Icc _ _)
    Q := F
    surface := fun _ => h.initial_surface
    valid := fun x => ⟨by simp [st,x.property], (h.initial x).2.1, (h.initial x).1, x.property⟩ }

private theorem descendPartial (h : Assembly s a N F) (ha : a.Valid N) {k : ℕ} (hk : k < N)
    (d : Partial s a N F (k+1)) : Nonempty (Partial s a N F k) := by
  classical
  let X := d.X (k+1)
  obtain ⟨T, surf, advance⟩ : ∃ T : X → R k, (X.Nonempty → s.surface k X T) ∧
      ∀ x, s.lives k (T x) ∧ s.relays k (T x) (d.Q x) := by
    by_cases ne : X.Nonempty
    · obtain ⟨T, ht, out⟩ := h.advances k hk X ne d.compact d.Q (d.surface ne) (fun x =>
        ⟨(d.valid x).2.1, (d.valid x).2.2.1.symm ▸ (d.valid x).2.2.2⟩)
      exact ⟨T, fun _ => ht, out⟩
    · exact ⟨fun x => (ne ⟨x,x.property⟩).elim, fun hn => (ne hn).elim,
        fun x => (ne ⟨x,x.property⟩).elim⟩
  let cc (p : Point) := if he : p ∈ X then s.coordinate k (T ⟨p,he⟩) else (0 : Point)
  let uc (p : Point) : Option (R k) := if he : p ∈ X then some (T ⟨p,he⟩) else none
  have readC (x : X) : cc x.val = s.coordinate k (T x) := by simp [cc,x.property]
  have readU (x : X) : uc x.val = some (T x) := by simp [uc,x.property]
  have cont : ContinuousOn cc X := by
    by_cases ne : X.Nonempty
    · apply continuousOn_iff_continuous_restrict.mpr
      exact (s.continuous_coordinates k X T d.compact (surf ne)).congr (fun x => (readC x).symm)
    · intro x hx; exact (ne ⟨x,hx⟩).elim
  let Y := {x ∈ X | cc x ∈ (a.window k).points}
  have sub : Y ⊆ X := fun _ hx => hx.1
  have cmpY : IsCompact Y := d.compact.of_isClosed_subset
    (cont.preimage_isClosed_of_isClosed d.compact.isClosed (isClosed_Icc.prod isClosed_Icc)) sub
  have step : LevelStep s a k Y X cc (d.c (k+1)) uc (d.state (k+1)) := by
    refine ⟨cont,rfl,?_,?_⟩
    · intro p hp
      let x : X := ⟨p,hp⟩
      exact ((d.valid x).2.2.1 ▸ (readC x).symm ▸ h.outward ha k hk (T x) (d.Q x) (advance x).2)
    · intro p hp
      let x : X := ⟨p,hp⟩
      exact ⟨T x,d.Q x,readU x,(d.valid x).1,(readC x).symm,advance x⟩
  have subNew : Function.update d.X k Y k ⊆ X := by simpa using sub
  have cmpNew : IsCompact (Function.update d.X k Y k) := by simpa using cmpY
  refine ⟨{
    X := Function.update d.X k Y
    c := Function.update d.c k cc
    state := Function.update d.state k uc
    top_set := by simpa [Function.update_of_ne hk.ne'] using d.top_set
    top_coord := by simpa [Function.update_of_ne hk.ne'] using d.top_coord
    top_rep := by simpa [Function.update_of_ne hk.ne'] using d.top_rep
    steps := ?_
    compact := cmpNew
    Q := T ∘ Set.inclusion subNew
    surface := fun ne => s.restrict_surface k X T d.compact (surf (ne.mono subNew)) _ subNew cmpNew
    valid := ?_ }⟩
  · intro j hj jN
    rcases eq_or_lt_of_le hj with rfl | hlt
    · simpa [Function.update_of_ne (Nat.succ_ne_self _)] using step
    · simpa [Function.update_of_ne hlt.ne', Function.update_of_ne (show j+1 ≠ k by omega)]
        using d.steps j hlt jN
  · intro x
    have hy : x.val ∈ Y := by simpa using x.property
    let y : X := ⟨x.val,sub hy⟩
    simpa using (show uc x.val = some (T y) ∧ s.lives k (T y) ∧
      s.coordinate k (T y) = cc x.val ∧ cc x.val ∈ (a.window k).points from
        ⟨readU y,(advance y).1,(readC y).symm,hy.2⟩)

/-- From a proof of N14's topological Theorem S, the four physical
assembly inputs imply the full conclusion of Corollary S2. -/
theorem corollary_of_shooting (shoot : TheoremS₂) : CorollaryS₂.{u} := by
  intro R s a N hn valid F h
  have built (k : ℕ) (hk : k ≤ N) : Nonempty (Partial s a N F k) := by
    induction hk using Nat.decreasingInduction with
    | self => exact ⟨initialPartial h⟩
    | of_succ k hk ih =>
      obtain ⟨d⟩ := ih
      exact descendPartial h valid hk d
  obtain ⟨d⟩ := built 0 (Nat.zero_le N)
  obtain ⟨slope, _, r0, rpos, costs⟩ := valid
  have scpos (k : ℕ) (hk : k < N) : 0 < a.scale (k+1) := by
    induction k with
    | zero => simpa [Calendar.scale] using (costs 0 hk).1
    | succ k ih =>
      have prev := ih (Nat.lt_of_succ_lt hk)
      change 0 < (Finset.range (k+1+1)).sum a.logScale
      rw [Finset.sum_range_succ]
      exact add_pos prev (costs (k+1) hk).1
  have gateData : GateChain N a.window d.X d.c := by
    refine ⟨hn, by simp [Calendar.window, Calendar.scale, r0], ?_, d.top_set,
      (by simpa [d.top_set] using d.top_coord), fun j hj => (d.steps j (Nat.zero_le _) hj).continuous,
      fun j hj => (d.steps j (Nat.zero_le _) hj).domain,
      fun j hj => (d.steps j (Nat.zero_le _) hj).gates⟩
    intro k hpos hle
    obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hpos.ne'
    have inc := mul_pos slope (scpos j hle)
    have rad := rpos (j+1) hpos hle
    dsimp [Calendar.window]
    exact ⟨by nlinarith, by linarith⟩
  have target : (a.bar, (0:ℝ)) ∈ (a.window 0).points := by
    simp [Calendar.window,Calendar.scale,Window.points,r0]
  obtain ⟨p, hp₁, result⟩ := shoot N a.window d.X d.c gateData (a.bar,0) target
  have mem (k : ℕ) (hk : k ≤ N) : p ∈ d.X k := by
    induction k with
    | zero =>
      rw [gateData.survivors 0 hn]
      exact ⟨hp₁, result.symm ▸ target⟩
    | succ k ih =>
      have hold := ih (Nat.le_of_succ_le hk)
      rw [gateData.survivors k hk] at hold
      exact hold.1
  have htop : p ∈ (a.window N).points := d.top_set ▸ mem N le_rfl
  let finest : (a.window N).points := ⟨p,htop⟩
  have rep (k : ℕ) (hk : k ≤ N) : ∃ u, d.state k p = some u ∧ s.lives k u ∧
      s.coordinate k u = d.c k p := by
    rcases eq_or_lt_of_le hk with rfl | lt
    · exact ⟨F finest,d.top_rep finest,(h.initial finest).2.1,
        (h.initial finest).1.trans (d.top_coord p htop).symm⟩
    · obtain ⟨u,v,hu,_,hc,live,_⟩ := (d.steps k (Nat.zero_le _) lt).relay p (mem (k+1) lt)
      exact ⟨u,hu,live,hc⟩
  choose τ hτ using rep
  have relay (k : ℕ) (hk : k < N) : s.relays k (τ k hk.le) (τ (k+1) hk) := by
    obtain ⟨u,v,hu,hv,_,_,hvuv⟩ := (d.steps k (Nat.zero_le _) hk).relay p (mem (k+1) hk)
    rwa [Option.some.inj (hu.symm.trans (hτ k hk.le).1),
      Option.some.inj (hv.symm.trans (hτ (k+1) hk).1)] at hvuv
  have atTop : τ N le_rfl = F finest := Option.some.inj ((hτ N le_rfl).1.symm.trans (d.top_rep finest))
  refine ⟨τ, atTop ▸ (h.initial finest).2.2, fun k hk => (hτ k hk).2.1, relay, ?_,
    (hτ 0 (Nat.zero_le _)).2.2.trans result, ?_,
    finest, atTop, (atTop.symm ▸ (h.initial finest).1)⟩
  · intro k hk
    rw [(hτ k hk).2.2]
    rcases eq_or_lt_of_le hk with rfl | lt
    · rw [d.top_coord _ htop]
      exact htop
    · have hold := mem k lt.le
      rw [gateData.survivors k lt] at hold
      exact hold.2
  · intro k hk
    rw [(hτ k hk).2.2]
    apply accumulatedDrift a N (fun j => (d.c j p).1) (congrArg Prod.fst result) _ k hk
    intro j hj
    simpa only [← (hτ j hj.le).2.2, ← (hτ (j+1) hj).2.2] using
      h.coupling j hj _ _ (relay j hj)


end RecipeAssembly

/-- The factorization part of ROUTE Proposition P. A represents the retained
Grassmann density and B its scalar body (e.g. ℂ). Positive ρ is real. The
original signed partition function uses the terminal Berezin integral on A.
This interface records a supplied retained-field representation; it does
not construct it from the gap, reality and smallness hypotheses. -/
structure BodySoul {V : Type u} {A : Type v} {B : Type w}
    [AddCommMonoid A] [Module ℝ A] [AddCommMonoid B] [Module ℝ B] [One B]
    (flat : A →ₗ[ℝ] B) (Z : V → A) (ρ : V → ℝ) (E : V → A) : Prop where
  positive : ∀ v, 0 < ρ v
  factor : ∀ v, Z v = ρ v • E v
  normalized : ∀ v, flat (E v) = 1

theorem BodySoul.readBody {V : Type u} {A : Type v} {B : Type w}
    [AddCommMonoid A] [Module ℝ A] [AddCommMonoid B] [Module ℝ B] [One B]
    {flat : A →ₗ[ℝ] B} {Z : V → A} {ρ : V → ℝ} {E : V → A}
    (h : BodySoul flat Z ρ E) (v : V) : flat (Z v) = ρ v • (1 : B) := by
  rw [h.factor v, map_smul, h.normalized v]

/-- Algebraic normalization after the two nontrivial integrations of
Proposition P. The hypothesis `bodyStep` is the projected Berezin and gauge
push identity. `ratioPositive` is the oriented Pfaffian-ratio conclusion of
the gap/reality argument. `positivePush` includes support in the fine
variable at each coarse configuration. These are required input proofs. -/
theorem normalizeBodyStep {U V : Type u} {A : Type v} {B : Type w}
    [AddCommMonoid A] [Module ℝ A] [AddCommMonoid B] [Module ℝ B] [One B]
    (flat : A →ₗ[ℝ] B) (Z : V → A) (ρ pfM average : U → ℝ) (pfKernel : ℝ)
    (push : (U → ℝ) → V → ℝ) (positiveFine : ∀ u, 0 < ρ u)
    (positivePush : ∀ g : U → ℝ, (∀ u, 0 < g u) → ∀ v, 0 < push g v)
    (ratioPositive : ∀ u, 0 < pfM u / pfKernel)
    (small : ∀ u, |average u - 1| < 1)
    (bodyStep : ∀ v, flat (Z v) =
      push (fun u => ρ u * (pfM u / pfKernel * average u)) v • (1 : B)) :
    let ρ' := push (fun u => ρ u * (pfM u / pfKernel * average u))
    BodySoul flat Z ρ' (fun v => (ρ' v)⁻¹ • Z v) := by
  dsimp only
  let g := fun u => ρ u * (pfM u / pfKernel * average u)
  have pos : ∀ v, 0 < push g v := by
    apply positivePush
    intro u
    have lo := (abs_lt.mp (small u)).1
    exact mul_pos (positiveFine u) (mul_pos (ratioPositive u) (by linarith))
  refine ⟨pos, ?_, ?_⟩
  · intro v
    exact (smul_inv_smul₀ (pos v).ne' (Z v)).symm
  · intro v
    rw [map_smul, bodyStep v]
    exact inv_smul_smul₀ (pos v).ne' _

end L1October

#print axioms L1October.GateChain.compact
#print axioms L1October.shooting_of_extensions_and_miranda
#print axioms L1October.Surface₂.restrict
#print axioms L1October.couplingGate
#print axioms L1October.massGate
#print axioms L1October.accumulatedDrift
#print axioms L1October.Assembly.outward
#print axioms L1October.BodySoul.readBody
#print axioms L1October.normalizeBodyStep
#print axioms L1October.corollary_of_shooting

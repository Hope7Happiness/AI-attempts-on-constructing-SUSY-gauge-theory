import OctoberInterface
import Mathlib.Topology.TietzeExtension
import Mathlib.Topology.GDelta.MetrizableSpace

/-!
# Strict face-preserving extension for the N14 survivor tower

Write C for the next survivor set and γ for its extended coordinate. Its two
closed face sets L = {γ ≤ a} and H = {b ≤ γ} are disjoint because a < b at
every positive level. On C, γ agrees with the old legal coordinate in [a,b].
Hence points of C ∩ L lie on the exact lower face and their new value is
strictly below the new lower boundary. The upper statement is identical.

Real Tietze extension with range (−∞, lower) extends the prescribed new
coordinate from C ∩ L to a global lower-side function. The open upper
half-line gives its upper-side counterpart. The construction permits empty
intersections, since both target intervals are nonempty. On C ∪ L ∪ H the
legal map and the two side functions agree on every overlap. Closed pasting
makes this a single continuous real map, and ordinary Tietze extends it
globally. Repeat for both coordinates and descend from the identity at the
finest level. Only coordinates are extended. The physical representations
retain their original domains.
-/
namespace L1October
open Set
noncomputable section

private def RangeExtension : Prop :=
  ∀ (C : Set Point), IsClosed C → ∀ (f : Point → ℝ), ContinuousOn f C →
    ∀ (t : Set ℝ), OrdConnected t → t.Nonempty → MapsTo f C t →
    ∃ u : Point → ℝ, Continuous u ∧ EqOn u f C ∧ ∀ p, u p ∈ t

/-- Extend the legal coordinate into a strict lower/upper half-line on each
old face. The closed pasting lemma permits unrestricted variation in between. -/
private theorem extendScalar (extend : RangeExtension) {C : Set Point}
    {previous f : Point → ℝ} {a b lower upper : ℝ} (hab : a < b)
    (hC : IsClosed C) (hprev : Continuous previous) (hf : ContinuousOn f C)
    (legalLo : ∀ x ∈ C, previous x ≤ a → f x < lower)
    (legalHi : ∀ x ∈ C, b ≤ previous x → upper < f x) :
    ∃ u : Point → ℝ, Continuous u ∧ EqOn u f C ∧
      (∀ x, previous x ≤ a → u x < lower) ∧ (∀ x, b ≤ previous x → upper < u x) := by
  classical
  let L := {p : Point | previous p ≤ a}
  let H := {p : Point | b ≤ previous p}
  have cl : IsClosed L := isClosed_le hprev continuous_const
  have ch : IsClosed H := isClosed_le continuous_const hprev
  obtain ⟨lo, clo, elo, loRange⟩ := extend (C ∩ L) (hC.inter cl) f
    (hf.mono inter_subset_left) (Iio lower) inferInstance nonempty_Iio
    (fun x hx => legalLo x hx.1 hx.2)
  obtain ⟨hi, chi, ehi, hiRange⟩ := extend (C ∩ H) (hC.inter ch) f
    (hf.mono inter_subset_left) (Ioi upper) inferInstance nonempty_Ioi
    (fun x hx => legalHi x hx.1 hx.2)
  let v (x : Point) := if x ∈ C then f x else if x ∈ L then lo x else hi x
  have onC : EqOn v f C := fun x hx => by simp [v,hx]
  have onL : EqOn v lo L := by
    intro x hx
    by_cases hc : x ∈ C
    · exact (onC hc).trans (elo ⟨hc,hx⟩).symm
    · simp [v,hc,hx]
  have onH : EqOn v hi H := by
    intro x hx
    by_cases hc : x ∈ C
    · exact (onC hc).trans (ehi ⟨hc,hx⟩).symm
    · have hn : x ∉ L := fun hl => hab.not_ge (le_trans hx hl)
      simp [v,hc,hn]
  let E := (C ∪ L) ∪ H
  have continuousE : ContinuousOn v E := by
    apply (continuousOn_union_iff_of_isClosed (hC.union cl) ch).mpr
    exact ⟨(continuousOn_union_iff_of_isClosed hC cl).mpr
      ⟨hf.congr onC,clo.continuousOn.congr onL⟩, chi.continuousOn.congr onH⟩
  obtain ⟨u, hu, eu, _⟩ := extend E ((hC.union cl).union ch) v continuousE
    univ inferInstance univ_nonempty (fun _ _ => mem_univ _)
  exact ⟨u,hu, fun x hx => (eu (Or.inl (Or.inl hx))).trans (onC hx),
    fun x hx => (eu (Or.inl (Or.inr hx))).trans (onL hx) ▸ loRange x,
    fun x hx => (eu (Or.inr hx)).trans (onH hx) ▸ hiRange x⟩

private structure FromLevel (N : ℕ) (w : ℕ → Window) (X : ℕ → Set Point)
    (c g : ℕ → Point → Point) (m : ℕ) : Prop where
  top : ∀ x, g N x = x
  cont : ∀ j, m ≤ j → j ≤ N → Continuous (g j)
  agrees : ∀ j, m ≤ j → j < N → EqOn (g j) (c j) (X (j+1))
  propagate : ∀ j, m ≤ j → j < N → ∀ x,
    ((g (j+1) x).1 ≤ (w (j+1)).lower.1 → (g j x).1 < (w j).lower.1) ∧
    ((w (j+1)).upper.1 ≤ (g (j+1) x).1 → (w j).upper.1 < (g j x).1) ∧
    ((g (j+1) x).2 ≤ (w (j+1)).lower.2 → (g j x).2 < (w j).lower.2) ∧
    ((w (j+1)).upper.2 ≤ (g (j+1) x).2 → (w j).upper.2 < (g j x).2)

private theorem extensions_of_range (extend : RangeExtension) : HasExtensions := by
  classical
  intro N w X c chain
  have inWindow (j : ℕ) (hj : j ≤ N) {x : Point} (hx : x ∈ X j) : c j x ∈ (w j).points := by
    rcases eq_or_lt_of_le hj with rfl | lt
    · rw [chain.top_map _ hx]
      rwa [← chain.top_set]
    · rw [chain.survivors j lt] at hx
      exact hx.2
  have build (k : ℕ) (hk : k ≤ N) : ∃ g, FromLevel N w X c g k := by
    induction hk using Nat.decreasingInduction with
    | self =>
      exact ⟨fun _ => id, ⟨fun _ => rfl, fun _ _ _ => continuous_id,
        fun j jN jlt => (jlt.not_ge jN).elim, fun j jN jlt => (jlt.not_ge jN).elim⟩⟩
    | of_succ k hk ih =>
      obtain ⟨old, h⟩ := ih
      have fine := h.cont (k+1) le_rfl hk
      have agree {x} (hx : x ∈ X (k+1)) : old (k+1) x = c (k+1) x := by
        rcases eq_or_lt_of_le (show k+1 ≤ N from hk) with ht | lt
        · rw [ht] at hx ⊢
          exact (h.top x).trans (chain.top_map x hx).symm
        · rw [chain.survivors _ lt] at hx
          exact h.agrees _ le_rfl lt hx.1
      have gate {x} (hx : x ∈ X (k+1)) :=
        chain.gates k hk x hx
      have legal {x} (hx : x ∈ X (k+1)) := inWindow (k+1) hk hx
      have closedC := (chain.compact (k+1) hk).isClosed
      have wide := chain.interior (k+1) (Nat.zero_lt_succ _) hk
      obtain ⟨u,cu,eu,lowU,highU⟩ := extendScalar extend wide.1 closedC
        fine.fst (chain.continuous k hk).fst (fun x hx le =>
          (gate hx).1 (le_antisymm (agree hx ▸ le) (legal hx).1.1))
        (fun x hx ge => (gate hx).2.1 (le_antisymm (legal hx).1.2 (agree hx ▸ ge)))
      obtain ⟨v,cv,ev,lowV,highV⟩ := extendScalar extend wide.2 closedC
        fine.snd (chain.continuous k hk).snd (fun x hx le =>
          (gate hx).2.2.1 (le_antisymm (agree hx ▸ le) (legal hx).2.1))
        (fun x hx ge => (gate hx).2.2.2 (le_antisymm (legal hx).2.2 (agree hx ▸ ge)))
      let next := Function.update old k (fun x => (u x,v x))
      refine ⟨next, ?_, ?_, ?_, ?_⟩
      · simpa [next,Function.update_of_ne hk.ne'] using h.top
      · intro j hj hN
        rcases eq_or_lt_of_le hj with rfl | lt
        · simpa [next] using cu.prodMk cv
        · simpa [next,Function.update_of_ne lt.ne'] using h.cont j lt hN
      · intro j hj hN x hx
        rcases eq_or_lt_of_le hj with rfl | lt
        · simpa [next] using (show (u x,v x) = c k x from Prod.ext (eu hx) (ev hx))
        · simpa [next,Function.update_of_ne lt.ne'] using h.agrees j lt hN hx
      · intro j hj hN x
        rcases eq_or_lt_of_le hj with rfl | lt
        · simpa [next,Function.update_of_ne (Nat.succ_ne_self _)] using
            And.intro (lowU x) ⟨highU x,lowV x,highV x⟩
        · simpa [next,Function.update_of_ne lt.ne',Function.update_of_ne (show j+1 ≠ k by omega)] using
            h.propagate j lt hN x
  obtain ⟨g, h⟩ := build 0 (Nat.zero_le N)
  exact ⟨g,fun x _ => h.top x,fun j hj => (h.cont _ (Nat.zero_le _) hj).continuousOn,
    fun j hj _ hx => h.agrees _ (Nat.zero_le _) hj hx, fun j hj x _ => h.propagate j (Nat.zero_le _) hj x⟩

/-- The pinned real Tietze theorem allows an arbitrary nonempty order-convex
range, including the strict lower and upper half-lines used at each face. -/
theorem hasExtensions : HasExtensions := by
  apply extensions_of_range
  intro C closedC f contf t ht ne into
  letI : OrdConnected t := ht
  let fC : C(C, ℝ) := ⟨C.restrict f, continuousOn_iff_continuous_restrict.mp contf⟩
  obtain ⟨u, rangeU, agrees⟩ := fC.exists_restrict_eq_forall_mem_of_closed
    (fun x => into x.property) ne closedC
  exact ⟨u,u.continuous,fun x hx => DFunLike.congr_fun agrees (⟨x,hx⟩ : C),rangeU⟩

/-- Remaining topological input for the full gate-chain theorem. -/
theorem shooting_of_miranda (h : Miranda₂) : TheoremS₂ :=
  shooting_of_extensions_and_miranda hasExtensions h

universe u

theorem corollary_of_miranda (h : Miranda₂) : CorollaryS₂.{u} :=
  corollary_of_shooting (shooting_of_miranda h)

end
end L1October

#print axioms L1October.hasExtensions
#print axioms L1October.shooting_of_miranda
#print axioms L1October.corollary_of_miranda

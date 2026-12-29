import D4Bridge.SparseTests

/-! A row carries known responses to each candidate shape and a single scalar observation. Sparse consistency is a condition on this data alone. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {n : ℕ}

structure SignalRow (n : ℕ) where
  level : ℕ
  weights : Fin n → ℂ
  datum : ℝ → ℂ

def usableRow (x : SignalRow n) : Prop := x.level ≤ 3 ∧ readableSignal x.datum

def fitsRow (c : Fin n → ℝ → ℂ) (x : SignalRow n) : Prop :=
  x.datum - channelMix c x.weights ∈ errorTier x.level

def sparseReadings (S : Set (SignalRow n)) : Prop :=
  sparseTests (fun x : S => x.val.weights) (fun x => x.val.level) (fun x => x.val.datum)

theorem reading_criterion {S : Set (SignalRow n)} (h : ∀ x ∈ S, usableRow x) :
    sparseReadings S ↔ ∃ c : Fin n → ℝ → ℂ, (∀ j, c j ∈ integrableSignals) ∧
      ∀ x ∈ S, fitsRow c x := by
  unfold sparseReadings
  rw [sparse_recovery _ _ _ (fun i => (h _ i.property).1) (fun i => (h _ i.property).2)]
  constructor
  · rintro ⟨c,hc,h'⟩
    exact ⟨c,hc,fun x hx => h' ⟨x,hx⟩⟩
  · rintro ⟨c,hc,h'⟩
    exact ⟨c,hc,fun x => h' _ x.property⟩

theorem reading_union {S T : Set (SignalRow n)} {q : SignalRow n → Prop} :
    (∀ x ∈ S ∪ T, q x) ↔ (∀ x ∈ S, q x) ∧ (∀ x ∈ T, q x) := by
  simp only [mem_union]
  exact ⟨fun h => ⟨fun x hx => h x (.inl hx),fun x hx => h x (.inr hx)⟩,
    fun h x hx => hx.elim (h.1 x) (h.2 x)⟩

#print axioms XuGap.NativeSchwartz.SignalRow
#print axioms XuGap.NativeSchwartz.usableRow
#print axioms XuGap.NativeSchwartz.fitsRow
#print axioms XuGap.NativeSchwartz.sparseReadings
#print axioms XuGap.NativeSchwartz.reading_criterion
#print axioms XuGap.NativeSchwartz.reading_union
end XuGap.NativeSchwartz

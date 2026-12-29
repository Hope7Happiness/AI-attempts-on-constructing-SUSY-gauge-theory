import D4Bridge.SignalRecovery

/-! Test one observation against a linear combination of at most n other readings. We only use combinations of rows at least as accurate as the row under test. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {ι : Type} {n : ℕ} {f : ι → Fin n → ℂ} {r : ι → ℕ}

def comparisonSpan (f : ι → Fin n → ℂ) (r : ι → ℕ) (g : ι → ℝ → ℂ)
    (i : ι) (S : Set ι) :=
  Submodule.span ℂ ((fun j => (f j,g j)) '' {j | j ∈ S ∧ r j ≤ r i})

def sparseTests (f : ι → Fin n → ℂ) (r : ι → ℕ) (g : ι → ℝ → ℂ) : Prop :=
  ∀ i, ∀ S : Set ι, S.Finite → Nat.card S ≤ n →
    ∀ y, (f i,y) ∈ comparisonSpan f r g i S → g i - y ∈ errorTier (r i)

theorem readings_predict (a : ReadingPlan f r) (g : ι → ℝ → ℂ) (i : ι) :
    (f i,interpolateReadings a g (f i)) ∈ comparisonSpan f r g i (range a.pick) := by
  let L := (LinearMap.id : Module.End ℂ (Fin n → ℂ)).prod (interpolateReadings a g)
  suffices H : Submodule.span ℂ ((fun j : a.rows => j.val) '' {j | r (a.pick j) ≤ r i}) ≤
      (comparisonSpan f r g i (range a.pick)).comap L from H (a.covers i)
  apply Submodule.span_le.mpr
  rintro _ ⟨j,hj,rfl⟩
  change (j.val,interpolateReadings a g j.val) ∈ comparisonSpan f r g i (range a.pick)
  rw [interpolation_at]
  exact Submodule.subset_span ⟨a.pick j,⟨mem_range_self j,hj⟩,Prod.ext (a.source j) rfl⟩

theorem sparse_iff (a : ReadingPlan f r) (g : ι → ℝ → ℂ) :
    sparseTests f r g ↔ signalChecks a g := by
  constructor
  · intro h i
    have hfin : Finite a.rows := (signal_count a).1.to_subtype
    have hc : Nat.card (range a.pick) ≤ n :=
      (Nat.card_le_card_of_surjective (rangeFactorization a.pick)
        (fun x => by obtain ⟨i,hi⟩ := x.property; exact ⟨i,Subtype.ext hi⟩)).trans (signal_count a).2
    exact h i _ (finite_range a.pick) hc _ (readings_predict a g i)
  · intro h i S _ _ y hy
    let W := interpolateReadings a g
    let L : ((Fin n → ℂ) × (ℝ → ℂ)) →ₗ[ℂ] (ℝ → ℂ) :=
      LinearMap.snd _ _ _ - W.comp (LinearMap.fst _ _ _)
    have e : comparisonSpan f r g i S ≤ (errorTier (r i)).comap L := by
      apply Submodule.span_le.mpr
      rintro _ ⟨j,⟨_,hj⟩,rfl⟩
      exact error_tier_mono hj (h j)
    have he : y - W (f i) ∈ errorTier (r i) := e hy
    change g i - y ∈ _
    have hi : g i - W (f i) ∈ errorTier (r i) := h i
    simpa only [sub_sub_sub_cancel_right] using (errorTier (r i)).sub_mem hi he

theorem sparse_recovery (f : ι → Fin n → ℂ) (r : ι → ℕ) (g : ι → ℝ → ℂ)
    (hr : ∀ i, r i ≤ 3) (h : ∀ i, readableSignal (g i)) :
    sparseTests f r g ↔ ∃ c : Fin n → ℝ → ℂ, (∀ j, c j ∈ integrableSignals) ∧
      ∀ i, g i - channelMix c (f i) ∈ errorTier (r i) :=
  (sparse_iff (plannedReadings f r hr) g).trans
    (signal_recovery _ _ (fun _ => h _))

#print axioms XuGap.NativeSchwartz.comparisonSpan
#print axioms XuGap.NativeSchwartz.sparseTests
#print axioms XuGap.NativeSchwartz.readings_predict
#print axioms XuGap.NativeSchwartz.sparse_iff
#print axioms XuGap.NativeSchwartz.sparse_recovery
end XuGap.NativeSchwartz

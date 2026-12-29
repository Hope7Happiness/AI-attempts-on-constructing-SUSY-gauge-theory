import D4Bridge.SignalBasis

/-! A test on scalar signals equivalent to a single locally integrable radial series for the four different tolerances. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {ι : Type} {n : ℕ} {f : ι → Fin n → ℂ} {r : ι → ℕ}

def signalChecks (a : ReadingPlan f r) (g : ι → ℝ → ℂ) : Prop :=
  ∀ i, g i - interpolateReadings a g (f i) ∈ errorTier (r i)

def readableSignal (g : ℝ → ℂ) : Prop :=
  ∃ p ∈ integrableSignals, g =ᶠ[atTop] p

theorem signal_recovery (a : ReadingPlan f r) (g : ι → ℝ → ℂ)
    (h : ∀ i : a.rows, readableSignal (g (a.pick i))) :
    signalChecks a g ↔
    ∃ c : Fin n → ℝ → ℂ, (∀ j, c j ∈ integrableSignals) ∧
      ∀ i, g i - channelMix c (f i) ∈ errorTier (r i) := by
  constructor
  · intro he
    obtain ⟨c,hc,e⟩ := interpolated_signals a g h
    refine ⟨c,hc,fun i => ?_⟩
    simpa only [sub_add_sub_cancel] using (errorTier (r i)).add_mem (he i) (e i)
  · rintro ⟨c,_,hc⟩
    exact (interpolation_iff a g error_tier_mono).mp ⟨channelMix c,hc⟩

theorem signal_plan_iff (a b : ReadingPlan f r) (g : ι → ℝ → ℂ) :
    signalChecks a g ↔ signalChecks b g :=
  (interpolation_iff a g error_tier_mono).symm.trans (interpolation_iff b g error_tier_mono)

theorem signal_count (a : ReadingPlan f r) : a.rows.Finite ∧ Nat.card a.rows ≤ n := by
  simpa using reading_budget a

#print axioms XuGap.NativeSchwartz.signalChecks
#print axioms XuGap.NativeSchwartz.readableSignal
#print axioms XuGap.NativeSchwartz.signal_recovery
#print axioms XuGap.NativeSchwartz.signal_plan_iff
#print axioms XuGap.NativeSchwartz.signal_count
end XuGap.NativeSchwartz

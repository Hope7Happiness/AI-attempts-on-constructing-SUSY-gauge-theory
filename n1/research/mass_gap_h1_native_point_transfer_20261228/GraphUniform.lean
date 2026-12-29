import Mathlib.Topology.Baire.CompleteMetrizable
import D4Bridge.GraphBound
import D4Bridge.BaireRates

/-! A common weight and exponential rate follow from estimates for individual limits. At each fixed time the order of the coherent slice can be unrelated to the orders at other times. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
theorem graph_uniform [CompleteSpace H] {A : ℝ → ℝ → H →L[ℂ] H}
    (a : ∀ t, 0 ≤ t → CoherentSlice J physicalUnit (A t))
    {T : ℝ → rapidGraph J × rapidGraph J → ℂ}
    (ht : ∀ t, 0 ≤ t → Continuous (T t))
    (lim : ∀ t, 0 ≤ t → ∀ x y, Tendsto (graphEntry (A t) x y) atTop (𝓝 (T t (x,y))))
    (h : ∀ w, exponentialTail (fun t => T t w)) :
    ∃ (m : ℕ) (b δ : ℝ), 0 < δ ∧ ∀ᶠ t in atTop, ∀ n,
      ‖J.dampedCut m (A t) n‖ ≤ b * Real.exp (-δ*t) := by
  letI := graph_complete J
  letI : Nonempty (rapidGraph J) := ⟨graphZero J⟩
  letI : (uniformity (rapidGraph J)).IsCountablyGenerated := by
    rw [uniformity_subtype]
    infer_instance
  letI : BaireSpace (rapidGraph J × rapidGraph J) :=
    BaireSpace.of_pseudoEMetricSpace_completeSpace
  obtain ⟨n,hn⟩ := exponential_open T ht h
  obtain ⟨x,y,m,hm⟩ := graph_patch _ hn
  refine ⟨m,4 * n / graphRadius m ^ 2,graphRadius n,graphRadius_pos n,?_⟩
  filter_upwards [eventually_ge_atTop (n:ℝ)] with t ht₀
  have ht' : 0 ≤ t := (Nat.cast_nonneg _).trans ht₀
  intro k
  have a' := graph_bound (a t ht') (lim t ht') x y m (b := n * Real.exp (-graphRadius n*t))
    (by positivity) (fun p q hp hq => hm p q hp hq t ht₀)
    (1+(k:ℝ)) (by positivity)
  refine a'.trans (le_of_eq ?_)
  ring

#print axioms XuGap.NativeSchwartz.graph_uniform
end XuGap.NativeSchwartz

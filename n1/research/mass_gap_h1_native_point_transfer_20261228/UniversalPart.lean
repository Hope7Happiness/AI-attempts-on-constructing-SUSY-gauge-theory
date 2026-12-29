import D4Bridge.PanelPart

/-! Ordinary scalar convergence is equivalent to agreement of every complex-linear finite part. No continuity of a finite part is assumed. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

theorem universal_limit {f : ℝ → ℂ} {z : ℂ} :
    (∀ c : FinitePart, c.value f = z) ↔ Tendsto f atTop (𝓝 z) := by
  refine ⟨fun h => ?_,fun h c => c.limit h⟩
  obtain ⟨c⟩ := FinitePart.exists_extension
  have hf : f ∈ convergentScalars := by
    rw [subspace_test]
    intro g hg
    let d : FinitePart := {
      value := c.value + g
      limit := by
        intro a b ha
        rw [LinearMap.add_apply,c.limit ha,hg a (show a ∈ convergentScalars from ⟨b,ha⟩),add_zero] }
    have u : c.value f + g f = z := h d
    rw [h c] at u
    exact add_eq_left.mp u
  obtain ⟨b,hb⟩ := convergentScalars.limit ⟨f,hf⟩
  rw [← h c,c.limit hb]
  exact hb

theorem vanishing_parts {f g : ℝ → ℂ} :
    (∀ c : FinitePart, c.value f = c.value g) ↔ Tendsto (fun t => f t - g t) atTop (𝓝 0) := by
  change _ ↔ Tendsto (f - g) atTop (𝓝 0)
  rw [← universal_limit]
  simp only [map_sub,sub_eq_zero]

#print axioms XuGap.NativeSchwartz.universal_limit
#print axioms XuGap.NativeSchwartz.vanishing_parts
end XuGap.NativeSchwartz

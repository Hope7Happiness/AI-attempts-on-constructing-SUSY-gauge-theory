import D4Bridge.PartBudget

/-! A finite list of ordinary limits decides extension with prescribed finite parts on a subspace. All representatives and limits can be fixed before the prescription. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
theorem finite_tests (D U : Submodule ℂ (ℝ → ℂ)) [FiniteDimensional ℂ U] :
    ∃ r ≤ Module.finrank ℂ U, ∃ f d : Fin r → (ℝ → ℂ), ∃ z : Fin r → ℂ,
      (∀ i, f i ∈ U ∧ d i ∈ D ∧ Tendsto (fun t => f i t - d i t) atTop (𝓝 (z i))) ∧
      ∀ c₀ : FinitePart,
        (∃ c : FinitePart, follows D c₀ c ∧ ∀ g ∈ U, c.value g = 0) ↔
        ∀ i, c₀.value (d i) + z i = 0 := by
  let W := U ⊓ (D ⊔ convergentScalars)
  have le : W ≤ U := inf_le_left
  haveI : FiniteDimensional ℂ W := Submodule.finiteDimensional_of_le le
  let b := Module.finBasis ℂ W
  have aux : ∀ i, ∃ d ∈ D, ∃ z : ℂ,
      Tendsto (fun t => (b i).val t - d t) atTop (𝓝 z) := by
    intro i
    obtain ⟨d,hd,g,hg,h⟩ := Submodule.mem_sup.mp (b i).property.2
    obtain ⟨z,hz⟩ := convergentScalars.limit ⟨g,hg⟩
    refine ⟨d,hd,z,?_⟩
    simpa only [← h,Pi.add_apply,add_sub_cancel_left] using
      (show Tendsto g atTop (𝓝 z) from hz)
  choose d hd z hz using aux
  refine ⟨_,Submodule.finrank_mono le,fun i => (b i).val,d,z,
    fun i => ⟨le (b i).property,hd i,hz i⟩,?_⟩
  intro c₀
  constructor
  · intro h i
    exact (extension_iff c₀ D U).mp h _ (le (b i).property) _ (hd i) _ (hz i)
  · intro h
    rw [prescribed_zero]
    have e : c₀.value.comp W.subtype = 0 := by
      apply b.ext
      intro i
      have a : c₀.value ((b i).val - d i) = z i := c₀.limit (hz i)
      rw [map_sub] at a
      change c₀.value (b i).val = 0
      rw [← h i,← a]
      abel
    exact fun g hg => LinearMap.congr_fun e ⟨g,hg⟩

#print axioms XuGap.NativeSchwartz.finite_tests
end XuGap.NativeSchwartz

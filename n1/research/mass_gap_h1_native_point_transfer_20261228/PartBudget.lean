import D4Bridge.PanelPart

/-! Only the part of the obstruction space with prescribed values modulo convergence has to be tested. A basis can be fixed without the numerical values of the prescription. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {S : Type} [Fintype S]
theorem obstruction_bound (Q : Submodule ℂ (S → ℂ)) (a : ℝ → S → ℂ) :
    FiniteDimensional ℂ (obstructionSpace Q a) ∧
    Module.finrank ℂ (obstructionSpace Q a) ≤ Fintype.card S := by
  unfold obstructionSpace
  refine ⟨by infer_instance,(Submodule.finrank_map_le _ _).trans ?_⟩
  refine Q.dualAnnihilator.finrank_le.trans ?_
  change Module.finrank ℂ ((S → ℂ) →ₗ[ℂ] ℂ) ≤ _
  simp [Module.finrank_linearMap,Module.finrank_pi]

theorem prescribed_zero (D U : Submodule ℂ (ℝ → ℂ)) (c₀ : FinitePart) :
    (∃ c : FinitePart, follows D c₀ c ∧ ∀ f ∈ U, c.value f = 0) ↔
    ∀ f ∈ U ⊓ (D ⊔ convergentScalars), c₀.value f = 0 := by
  rw [extension_iff]
  constructor
  · rintro h f ⟨hf,hm⟩
    obtain ⟨d,hd,g,hg,rfl⟩ := Submodule.mem_sup.mp hm
    obtain ⟨z,hz⟩ := convergentScalars.limit ⟨g,hg⟩
    rw [map_add,c₀.limit (show Tendsto g atTop (𝓝 z) from hz)]
    exact h _ hf _ hd z (by simpa only [Pi.add_apply,add_sub_cancel_left] using
      (show Tendsto g atTop (𝓝 z) from hz))
  · intro h f hf d hd z he
    have hm : f ∈ D ⊔ convergentScalars := Submodule.mem_sup.mpr
      ⟨d,hd,f-d,⟨z,he⟩,add_sub_cancel _ _⟩
    have a : c₀.value (f-d) = z := c₀.limit he
    rw [map_sub,h f ⟨hf,hm⟩] at a
    rw [← a]
    abel

#print axioms XuGap.NativeSchwartz.obstruction_bound
#print axioms XuGap.NativeSchwartz.prescribed_zero
end XuGap.NativeSchwartz

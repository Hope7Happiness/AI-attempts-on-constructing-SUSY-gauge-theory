import XuGap.FinitePart

/-! Extend a prescribed finite part while annihilating every element of a new subspace, including divergent profiles. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000



open scoped Classical

theorem vanish_extension {V : Type} [AddCommGroup V] [Module ℂ V]
    (L : V →ₗ[ℂ] ℂ) (D U : Submodule ℂ V) (h : ∀ f ∈ U, f ∈ D → L f = 0) :
    ∃ M : V →ₗ[ℂ] ℂ, (∀ f ∈ D, M f = L f) ∧ ∀ f ∈ U, M f = 0 := by
  let e := D.mkQ.comp U.subtype
  obtain ⟨b,hb⟩ := e.rangeRestrict.exists_rightInverse_of_surjective e.range_rangeRestrict
  obtain ⟨a,ha⟩ := b.exists_extend
  refine ⟨L - L.comp (U.subtype.comp (a.comp D.mkQ)),?_,?_⟩
  · intro f hf
    rw [LinearMap.sub_apply,LinearMap.comp_apply,LinearMap.comp_apply,LinearMap.comp_apply,
      Submodule.mkQ_apply,(Submodule.Quotient.mk_eq_zero D).mpr hf,map_zero,map_zero,map_zero,sub_zero]
  · intro f hf
    let u : U := ⟨f,hf⟩
    have he : e (a (e u)) = e u := by
      have h₁ : a (e u) = b (e.rangeRestrict u) := LinearMap.congr_fun ha (e.rangeRestrict u)
      rw [h₁]
      exact congrArg Subtype.val (LinearMap.congr_fun hb (e.rangeRestrict u))
    change L f - L (U.subtype (a (e u))) = 0
    rw [← map_sub]
    apply h _ (U.sub_mem hf (a _).property)
    apply (Submodule.Quotient.mk_eq_zero D).mp
    change D.mkQ (f - U.subtype (a (e u))) = 0
    rw [map_sub,sub_eq_zero]
    exact he.symm

def follows (D : Submodule ℂ (ℝ → ℂ)) (c₀ c : FinitePart) :=
  ∀ f ∈ D, c.value f = c₀.value f

theorem extension_iff (c₀ : FinitePart) (D U : Submodule ℂ (ℝ → ℂ)) :
    (∃ c : FinitePart, follows D c₀ c ∧ ∀ f ∈ U, c.value f = 0) ↔
    ∀ f ∈ U, ∀ d ∈ D, ∀ z, Tendsto (fun t => f t - d t) atTop (𝓝 z) →
      c₀.value d + z = 0 := by
  constructor
  · rintro ⟨c,he,hz⟩ f hf d hd z h
    have a : c.value (f-d) = z := c.limit h
    rw [map_sub,hz f hf,he d hd] at a
    rw [← a]
    abel
  · intro h
    have a : ∀ f ∈ U, f ∈ D ⊔ convergentScalars → c₀.value f = 0 := by
      intro f hf he
      obtain ⟨d,hd,g,hg,rfl⟩ := Submodule.mem_sup.mp he
      obtain ⟨z,hz⟩ := convergentScalars.limit ⟨g,hg⟩
      rw [map_add,c₀.limit (show Tendsto g atTop (𝓝 z) from hz)]
      apply h _ hf d hd z
      simpa only [Pi.add_apply,add_sub_cancel_left] using
        (show Tendsto g atTop (𝓝 z) from hz)
    obtain ⟨M,he,hz⟩ := vanish_extension c₀.value _ U a
    have lim : ∀ {f : ℝ → ℂ} {z : ℂ}, Tendsto f atTop (𝓝 z) → M f = z := by
      intro f z hf
      have mem : f ∈ convergentScalars := ⟨z,hf⟩
      exact (he _ ((show convergentScalars ≤ D ⊔ convergentScalars from le_sup_right) mem)).trans
        (c₀.limit hf)
    exact ⟨⟨M,lim⟩,fun f hf => he _ ((show D ≤ D ⊔ convergentScalars from le_sup_left) hf),hz⟩

#print axioms XuGap.NativeSchwartz.vanish_extension
#print axioms XuGap.NativeSchwartz.follows
#print axioms XuGap.NativeSchwartz.extension_iff
end XuGap.NativeSchwartz

import D4Bridge.FiniteSensors
import D4Bridge.ObservedScalar

/-! Finite separated measurements detect membership in an arbitrary subspace on a fixed finite-dimensional window. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {V I : Type} [AddCommGroup V] [Module ℂ V]
    {W U : Submodule ℂ V} [FiniteDimensional ℂ W] {P₀ : Separated I V}

def panel (P₀ : Separated I V) (S : Finset I) : V →ₗ[ℂ] S → ℂ :=
  LinearMap.pi fun i => P₀.eval i.1

theorem panel_zero {x : V} (hx : x ∈ W)
    (h : panel P₀ (sensors W P₀.eval) x = 0) : x = 0 := by
  apply P₀.detects
  intro k
  rw [map_zero]
  exact sensors_detect (L := P₀.eval) hx (fun i hi => congrFun h ⟨i,hi⟩) k

theorem panel_mem {x : V} (hx : x ∈ W) :
    x ∈ U ↔ panel P₀ (sensors W P₀.eval) x ∈
      (W ⊓ U).map (panel P₀ (sensors W P₀.eval)) := by
  refine ⟨fun hu => ⟨x,⟨hx,hu⟩,rfl⟩,?_⟩
  rintro ⟨y,⟨hy,hu⟩,he⟩
  have e : y = x := sub_eq_zero.mp (panel_zero (P₀ := P₀) (W.sub_mem hy hx) (by
    rw [map_sub,he,sub_self]))
  exact e ▸ hu

theorem subspace_test {Y : Type} [AddCommGroup Y] [Module ℂ Y] (M : Submodule ℂ Y) (x : Y) :
    x ∈ M ↔ ∀ f : Y →ₗ[ℂ] ℂ, (∀ y ∈ M, f y = 0) → f x = 0 := by
  refine ⟨fun h f hf => hf x h,fun h => ?_⟩
  apply (Submodule.Quotient.mk_eq_zero M).mp
  apply (Module.forall_dual_apply_eq_zero_iff ℂ _).mp
  intro f
  exact h (f.comp M.mkQ) (fun y hy => by
    rw [LinearMap.comp_apply,Submodule.mkQ_apply,(Submodule.Quotient.mk_eq_zero M).mpr hy,map_zero])

#print axioms XuGap.NativeSchwartz.panel
#print axioms XuGap.NativeSchwartz.panel_zero
#print axioms XuGap.NativeSchwartz.panel_mem
#print axioms XuGap.NativeSchwartz.subspace_test
end XuGap.NativeSchwartz

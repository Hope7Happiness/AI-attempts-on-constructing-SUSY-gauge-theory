import ClusterSection

/-!
# Finite field spaces before selecting a sector or a direction
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

variable {I : Type} {V W : Type*} [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W]
    {f g : I → V}

def clusterFinite (f : I → V) : Prop :=
  ∃ U : Submodule ℂ V, FiniteDimensional ℂ U ∧ ∀ i, f i ∈ U

theorem clusterFinite.fixed (v : V) : clusterFinite (fun _ : I => v) :=
  ⟨Submodule.span ℂ {v},Module.Finite.span_singleton ℂ v,
    fun _ => Submodule.subset_span (mem_singleton v)⟩

theorem clusterFinite.plus (h : clusterFinite f) (k : clusterFinite g) :
    clusterFinite (fun i => f i + g i) := by
  obtain ⟨U,hu,p⟩ := h
  obtain ⟨W,hw,q⟩ := k
  exact ⟨U ⊔ W,Submodule.finiteDimensional_sup U W,fun i =>
    Submodule.mem_sup.mpr ⟨_,p i,_,q i,rfl⟩⟩

theorem clusterFinite.mult (h : clusterFinite f) (u : I → ℂ) :
    clusterFinite (fun i => u i • f i) := by
  obtain ⟨U,hu,p⟩ := h
  exact ⟨U,hu,fun i => U.smul_mem _ (p i)⟩

theorem clusterFinite.minus (h : clusterFinite f) (k : clusterFinite g) :
    clusterFinite (fun i => f i - g i) := by
  simpa only [neg_one_smul,sub_eq_add_neg] using h.plus (k.mult fun _ => -1)

theorem clusterFinite.post (h : clusterFinite f) (l : V →ₗ[ℂ] W) :
    clusterFinite (fun i => l (f i)) := by
  obtain ⟨U,hu,p⟩ := h
  exact ⟨U.map l,inferInstance,fun i => Submodule.mem_map_of_mem (p i)⟩

theorem clusterFinite.range [FiniteDimensional ℂ W] (l : W →ₗ[ℂ] V) (u : I → W) :
    clusterFinite (fun i => l (u i)) :=
  ⟨LinearMap.range l,inferInstance,fun i => ⟨u i,rfl⟩⟩

theorem clusterFinite.sum {K : Type} (s : Finset K) {u : I → K → V}
    (h : ∀ j, clusterFinite (fun i => u i j)) : clusterFinite (fun i => ∑ j ∈ s, u i j) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa only [Finset.sum_empty] using (clusterFinite.fixed (I := I) (0:V))
  | @insert j s hj ih =>
    simp only [Finset.sum_insert hj]
    exact (h j).plus ih

theorem clusterFinite.choose (h : clusterFinite f) :
    ∃ (n : ℕ) (x : Fin n → I), ∀ i : I, ∃ c : Fin n → ℂ, (∑ j, c j • f (x j)) = f i := by
  classical
  obtain ⟨U,hu,p⟩ := h
  let g := fun i => (⟨f i,p i⟩ : U)
  obtain ⟨w,hw,se,_⟩ := Submodule.exists_fun_fin_finrank_span_eq ℂ (Set.range g)
  choose x hx using hw
  refine ⟨_,x,fun i => ?_⟩
  have mem : g i ∈ Submodule.span ℂ (Set.range w) := by
    rw [se]
    exact Submodule.subset_span (Set.mem_range_self i)
  obtain ⟨c,hc⟩ := (Submodule.mem_span_range_iff_exists_fun ℂ).mp mem
  have e := congrArg U.subtype hc
  simp only [map_sum,map_smul,← hx] at e
  exact ⟨c,e⟩

#print axioms XuGap.EnergyUnits.clusterFinite.fixed
#print axioms XuGap.EnergyUnits.clusterFinite.plus
#print axioms XuGap.EnergyUnits.clusterFinite.mult
#print axioms XuGap.EnergyUnits.clusterFinite.minus
#print axioms XuGap.EnergyUnits.clusterFinite.post
#print axioms XuGap.EnergyUnits.clusterFinite.range
#print axioms XuGap.EnergyUnits.clusterFinite.sum
#print axioms XuGap.EnergyUnits.clusterFinite.choose

end EnergyUnits
end XuGap

import D4Bridge.PairOrbit

/-! Equivariant retraction onto an arbitrary stable subspace, with an additional commuting involution. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}


open scoped TensorProduct
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {A : Λ →* Module.End ℂ V}

def fixesRange (W : Submodule ℂ V) (p : Module.End ℂ V) : Prop :=
  (∀ v, p v ∈ W) ∧ ∀ v ∈ W, p v = v

theorem stable_retract (B : SpinKinematics Z.action) (h : pairHull B A = ⊤)
    {W : Submodule ℂ V} (hw : spinStable A W) :
    ∃ p : Module.End ℂ V, fixesRange W p ∧ ∀ g x, A g (p x) = p (A g x) := by
  obtain ⟨U,hu,hd,ht⟩ := pair_complement B hw
  have d : Disjoint (LinearMap.range W.subtype) U := by simpa using hd
  obtain ⟨r,hr,hz⟩ := spin_retract (j := W.subtype) W.subtype_injective d
  let p := W.subtype.comp r
  have hp (x : V) (hx : x ∈ W) : p x = x :=
    congrArg W.subtype (hr ⟨x,hx⟩)
  have hn (x : V) (hx : x ∈ U) : p x = 0 := by
    rw [show p = W.subtype.comp r from rfl,LinearMap.comp_apply,hz _ hx,map_zero]
  refine ⟨p,⟨fun v => (r v).property,hp⟩,?_⟩
  intro g x
  obtain ⟨a,ha,b,hb,rfl⟩ := Submodule.mem_sup.mp (ht (show x ∈ pairHull B A by simp [h]))
  rw [map_add,hp a ha,hn b hb,add_zero,map_add,map_add,hp _ (hw _ _ ha),hn _ (hu _ _ hb),add_zero]

omit [TopologicalSpace Λ] [MeasurableSpace Λ] in
theorem average_retract {W : Submodule ℂ V} {p σ : Module.End ℂ V}
    (hp : fixesRange W p) (he : ∀ g x, A g (p x) = p (A g x))
    (hi : ∀ x, σ (σ x) = x) (ha : ∀ g x, A g (σ x) = σ (A g x))
    (hs : ∀ x ∈ W, σ x ∈ W) :
    ∃ q : Module.End ℂ V, fixesRange W q ∧ (∀ g x, A g (q x) = q (A g x)) ∧
      ∀ x, σ (q x) = q (σ x) := by
  refine ⟨(2:ℂ)⁻¹ • (p + σ.comp (p.comp σ)),⟨?_,?_⟩,?_,?_⟩
  · intro x
    exact W.smul_mem _ (W.add_mem (hp.1 x) (hs _ (hp.1 _)))
  · intro x hx
    simp only [LinearMap.smul_apply,LinearMap.add_apply,LinearMap.comp_apply,
      hp.2 x hx,hp.2 _ (hs x hx),hi,← two_smul ℂ x,smul_smul]
    norm_num
  · intro g x
    simp only [LinearMap.smul_apply,LinearMap.add_apply,LinearMap.comp_apply,
      map_smul,map_add,ha,he]
  · intro x
    simp only [LinearMap.smul_apply,LinearMap.add_apply,LinearMap.comp_apply,
      map_smul,map_add,hi,add_comm]

#print axioms XuGap.NativeSchwartz.fixesRange
#print axioms XuGap.NativeSchwartz.stable_retract
#print axioms XuGap.NativeSchwartz.average_retract
end XuGap.NativeSchwartz

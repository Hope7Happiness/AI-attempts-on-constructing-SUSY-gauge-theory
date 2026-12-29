import D4Bridge.PairOrbit

/-! The diagonal representation on algebraic ordered pairs has polynomial orbits. -/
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

def pairAct (A : Λ →* Module.End ℂ V) : Λ →* Module.End ℂ (V ⊗[ℂ] V) where
  toFun g := TensorProduct.map (A g) (A g)
  map_one' := by
    ext x y
    simp
  map_mul' g h := by
    ext x y
    simp

omit [TopologicalSpace Λ] [MeasurableSpace Λ] in
theorem act_pair (g : Λ) (x y : V) :
    pairAct A g (x ⊗ₜ[ℂ] y) = A g x ⊗ₜ[ℂ] A g y := TensorProduct.map_tmul _ _ _ _

def polyReading (B : SpinKinematics Z.action) (v : Λ → V) : Prop :=
  ∃ (k : ℕ) (w : Fin k → List SpinEntry) (u : Fin k → V), ∀ g,
    v g = ∑ i, spinMonomial (B.matrix g) (w i) • u i

theorem poly_fin {α : Type} [Fintype α] {v : Λ → V}
    (w : α → List SpinEntry) (u : α → V)
    (h : ∀ g, v g = ∑ i, spinMonomial (B.matrix g) (w i) • u i) :
    polyReading B v := by
  let e := Fintype.equivFin α
  refine ⟨_,w ∘ e.symm,u ∘ e.symm,fun g => (h g).trans ?_⟩
  exact (e.symm.sum_comp (fun i => spinMonomial (B.matrix g) (w i) • u i)).symm

theorem pair_polynomial (h : ∀ x, polyReading B (fun g => A g x)) (a : V ⊗[ℂ] V) :
    polyReading B (fun g => pairAct A g a) := by
  induction a using TensorProduct.induction_on with
  | zero =>
    exact ⟨0,fun i => i.elim0,fun i => i.elim0,fun _ => by simp⟩
  | tmul x y =>
    obtain ⟨r,w,u,hw⟩ := h x
    obtain ⟨s,z,v,hz⟩ := h y
    apply poly_fin (fun i : Fin r × Fin s => w i.1 ++ z i.2)
      (fun i => u i.1 ⊗ₜ[ℂ] v i.2)
    intro g
    simp only [act_pair,hw,hz]
    rw [TensorProduct.sum_tmul,Fintype.sum_prod_type]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [TensorProduct.tmul_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    simp only [spinMonomial,List.map_append,List.prod_append]
    rw [← TensorProduct.smul_tmul',← TensorProduct.tmul_smul,smul_smul]
    rw [TensorProduct.tmul_smul]
  | add x y hx hy =>
    obtain ⟨r,w,u,hw⟩ := hx
    obtain ⟨s,z,v,hz⟩ := hy
    apply poly_fin (Sum.elim w z) (Sum.elim u v)
    intro g
    simp only [map_add,hw,hz,Fintype.sum_sum_type,Sum.elim_inl,Sum.elim_inr]

#print axioms XuGap.NativeSchwartz.pairAct
#print axioms XuGap.NativeSchwartz.act_pair
#print axioms XuGap.NativeSchwartz.polyReading
#print axioms XuGap.NativeSchwartz.poly_fin
#print axioms XuGap.NativeSchwartz.pair_polynomial
end XuGap.NativeSchwartz

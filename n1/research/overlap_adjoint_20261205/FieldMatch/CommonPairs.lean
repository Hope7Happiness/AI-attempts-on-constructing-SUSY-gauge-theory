import CommonDirections

/-!
# A single list for both slots, all pairings and both parities
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

attribute [local instance] CommonPoint.add CommonPoint.modC CommonPoint.norm
  CommonPoint.inner CommonPoint.complete CommonPoint.group CommonPoint.top

open Compose UniformGradient
open Continuum (PointFamily Motion Generators Sector Charges hookTests)

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {L ι : Type} [Group L] [TopologicalSpace L] {J : JointSpectrum H}
    {Z₀ : ContinuumSector J L ι} {F : PointMultiplet Z₀.fields.susy V τ}
    {C : MultipletChart Z₀ F} {Ω : H} {one : V}
    {p : Bool} {X Y : ℝ → ℝ → Op H} {a : ℝ}

def CommonDirections.coeff (d : CommonDirections) (i : Fin 4) (u : clusterParameter) :
    Fin (d.n i) → ℂ := Classical.choose (d.span i u)

theorem CommonDirections.expand (d : CommonDirections) (i : Fin 4) (u : clusterParameter)
    (F : PointMultiplet Z₀.fields.susy V τ) (R : SpinSlots 1 5 →ₗ[ℂ] V)
    (φ one : V) (v : ℂ) :
    (∑ j, d.coeff i u j • clusterColumn F R φ one v i (d.f i j)) =
      clusterColumn F R φ one v i u := by
  let x : CommonPoint :=
    { V := V, H := H, L := L, ι := ι, τ := τ, spec := J, sector := Z₀
      fields := F, tensor := R, scalar := φ, unit := one, mean := v }
  exact (Classical.choose_spec (d.span i u)) x

def CommonDirections.products (d : CommonDirections) (u : clusterParameter)
    (i j : Fin 4) (k : Fin (d.n i)) (l : Fin (d.n j)) : ℂ :=
  d.coeff i u k * d.coeff j u l

structure CommonPairs extends CommonDirections where
  count : ℕ
  test : Fin count → clusterParameter
  weights : clusterParameter → Fin count → ℂ
  exact_pair : ∀ u i j k l, (∑ a, weights u a * toCommonDirections.products (test a) i j k l) =
    toCommonDirections.products u i j k l

theorem common_pairs : Nonempty CommonPairs := by
  classical
  obtain ⟨d⟩ := common_directions
  have h : clusterFinite d.products :=
    ⟨⊤,inferInstance,fun _ => Submodule.mem_top⟩
  obtain ⟨n,test,cover⟩ := h.choose
  choose c hc using cover
  refine ⟨d,n,test,c,fun u i j k l => ?_⟩
  simpa only [Finset.sum_apply,Pi.smul_apply,smul_eq_mul] using
    congrFun (congrFun (congrFun (congrFun (hc u) i) j) k) l

theorem CommonPairs.expand_pair (d : CommonPairs) (u : clusterParameter)
    (i j : Fin 4) (X : Fin (d.n i) → Fin (d.n j) → V) :
    (∑ k, d.coeff i u k • ∑ l, d.coeff j u l • X k l) =
      ∑ a, d.weights u a • ∑ k, d.coeff i (d.test a) k •
        ∑ l, d.coeff j (d.test a) l • X k l := by
  simp only [Finset.smul_sum,smul_smul]
  rw [Finset.sum_comm (s := Finset.univ) (t := Finset.univ) (f := fun a k =>
    ∑ l, (d.weights u a * (d.coeff i (d.test a) k * d.coeff j (d.test a) l)) • X k l)]
  apply Finset.sum_congr rfl
  intro k _
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro l _
  rw [← Finset.sum_smul]
  exact congrArg (fun z : ℂ => z • X k l) (d.exact_pair u i j k l).symm

#print axioms XuGap.EnergyUnits.CommonDirections.expand
#print axioms XuGap.EnergyUnits.common_pairs
#print axioms XuGap.EnergyUnits.CommonPairs.expand_pair

end EnergyUnits
end XuGap

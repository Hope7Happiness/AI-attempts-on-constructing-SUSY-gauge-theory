import ClusterFinite

/-!
# Finite-dimensional families in the actual spin and spacetime variables
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

variable {I V W : Type} [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W]

theorem clusterFinite.apply {L : I → W →ₗ[ℂ] V} (h : clusterFinite L)
    [FiniteDimensional ℂ W] (u : I → W) : clusterFinite (fun i => L i (u i)) := by
  let b := Module.finBasis ℂ W
  have e : (fun i => L i (u i)) =
      (fun i => ∑ j, b.repr (u i) j • L i (b j)) := by
    funext i
    simpa only [map_sum,map_smul] using (congrArg (L i) (b.sum_repr (u i))).symm
  rw [e]
  apply clusterFinite.sum
  intro j
  exact (h.post (LinearMap.applyₗ (b j))).mult _

theorem clusterFinite.spin (u : I → WeylPair) {A : I → Fin 2 → V}
    (h : ∀ k, clusterFinite (fun i => A i k)) :
    clusterFinite (fun i => spinEval (u i) (A i)) :=
  ((h 0).mult (fun i => u i 0)).plus ((h 1).mult (fun i => u i 1))

theorem clusterFinite.pauli (j : Fin 4) {A : I → SpinSlot → V}
    (h : ∀ k, clusterFinite (fun i => A i k)) :
    clusterFinite (fun i => pauliRead j (A i)) := by
  unfold pauliRead
  split_ifs
  · exact ((h _).plus (h _)).mult _
  · exact ((h _).plus (h _)).mult _
  · exact ((h _).minus (h _)).mult _
  exact ((h _).minus (h _)).mult _

theorem clusterFinite.direction (u : I → Momentum) {A : I → SpinSlot → V}
    (h : ∀ k, clusterFinite (fun i => A i k)) :
    clusterFinite (fun i => directionRead (u i) (A i)) := by
  unfold directionRead
  apply clusterFinite.sum
  intro j
  exact (clusterFinite.pauli j h).mult _

variable {τ : Type} {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    {D : Submodule ℂ H} {G : Superalgebra D} (F : PointMultiplet G V τ)

theorem cluster_current (u : I → WeylPair) :
    clusterFinite (fun i => F.rayCurrent (u i)) := by
  have f := clusterFinite.fixed (I := I) F.rightHook.currentForm
  exact (((f.apply u).apply (fun i => conj (u i))).apply
    (fun i => conj (u i))).mult (fun _ => -1/(2*F.cX))

theorem cluster_oneform (w : I → Momentum) (z : I → WeylPair) :
    clusterFinite (fun i => F.oneForm (w i) (z i)) := by
  have j := clusterFinite.direction w (A := fun _ k => F.J k.1 k.2)
    (fun _ => clusterFinite.fixed _)
  apply clusterFinite.spin z (A := fun i k => (-1/(2*F.cX)) • F.bar k
    (directionRead (w i) (fun b => F.J b.1 b.2)))
  intro k
  exact (j.post (F.bar k)).mult (fun _ => -1/(2*F.cX))

theorem cluster_mixed (u : I → WeylPair) (i k : Fin 2) :
    clusterFinite (fun j => F.mixedAt (u j) i k) := by
  have h (b : Fin 2) : clusterFinite (fun j => F.rightHook.j b (u j)) :=
    clusterFinite.spin u (A := fun _ => F.rightHook.J b) (fun _ => clusterFinite.fixed _)
  have a : clusterFinite (fun j => F.polarA (u j) k (u j)) := by
    have e := clusterFinite.spin u
      (A := fun j r => F.bar r (F.rightHook.j k (u j))) (fun r => (h k).post (F.bar r))
    simpa only [PointMultiplet.polarA,HookFrame.q,spinEval,LinearMap.add_apply,
      LinearMap.smul_apply] using e.mult (fun _ => -1/(2*F.cX))
  have b := clusterFinite.spin u
    (A := fun j r => F.deriv k r (F.rightHook.j i (u j))) (fun r => (h i).post (F.deriv k r))
  simpa only [PointMultiplet.mixedAt,HookFrame.p,spinEval,LinearMap.add_apply,
    LinearMap.smul_apply] using ((a.post (F.Q i)).mult (fun _ => (1/2:ℂ))).minus
      (b.mult (fun _ => -1/(2*F.cX)))

#print axioms XuGap.EnergyUnits.clusterFinite.apply
#print axioms XuGap.EnergyUnits.clusterFinite.spin
#print axioms XuGap.EnergyUnits.clusterFinite.pauli
#print axioms XuGap.EnergyUnits.clusterFinite.direction
#print axioms XuGap.EnergyUnits.cluster_current
#print axioms XuGap.EnergyUnits.cluster_oneform
#print axioms XuGap.EnergyUnits.cluster_mixed

end EnergyUnits
end XuGap

import ClusterFinite

/-!
# Finite spans of simultaneous readings in different field spaces
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

variable {I W : Type} {S : Type*} {V Y : S → Type}
    [∀ x, AddCommGroup (V x)] [∀ x, Module ℂ (V x)]
    [∀ x, AddCommGroup (Y x)] [∀ x, Module ℂ (Y x)]
    [AddCommGroup W] [Module ℂ W]

theorem clusterFinite.fibre {u : I → ∀ x, V x} (h : clusterFinite u)
    (l : ∀ x, V x →ₗ[ℂ] Y x) : clusterFinite (fun i x => l x (u i x)) :=
  h.post (LinearMap.pi (fun x => (l x).comp (LinearMap.proj x)))

theorem clusterFinite.weights {u : I → ∀ x, V x} (h : clusterFinite u)
    (c : S → ℂ) : clusterFinite (fun i x => c x • u i x) :=
  h.fibre (Y := V) (fun x => c x • LinearMap.id)

theorem clusterFinite.eval [FiniteDimensional ℂ W]
    {u : I → ∀ x, W →ₗ[ℂ] V x} (h : clusterFinite u) (z : I → W) :
    clusterFinite (fun i x => u i x (z i)) := by
  let b := Module.finBasis ℂ W
  have e : (fun i x => u i x (z i)) =
      (fun i => ∑ j, b.repr (z i) j • (fun x => u i x (b j))) := by
    funext i x
    simp only [Finset.sum_apply, Pi.smul_apply]
    simpa only [map_sum, map_smul] using (congrArg (u i x) (b.sum_repr (z i))).symm
  rw [e]
  apply clusterFinite.sum
  intro j
  exact (h.fibre (Y := V) (fun _ => LinearMap.applyₗ (b j))).mult _

theorem clusterFinite.common_spin (z : I → WeylPair) {A : I → ∀ x, Fin 2 → V x}
    (h : ∀ k, clusterFinite (fun i x => A i x k)) :
    clusterFinite (fun i x => spinEval (z i) (A i x)) :=
  ((h 0).mult (fun i => z i 0)).plus ((h 1).mult (fun i => z i 1))

theorem clusterFinite.common_pauli (j : Fin 4) {A : I → ∀ x, SpinSlot → V x}
    (h : ∀ k, clusterFinite (fun i x => A i x k)) :
    clusterFinite (fun i x => pauliRead j (A i x)) := by
  unfold pauliRead
  split_ifs
  · exact ((h _).plus (h _)).mult _
  · exact ((h _).plus (h _)).mult _
  · exact ((h _).minus (h _)).mult _
  exact ((h _).minus (h _)).mult _

theorem clusterFinite.common_direction (w : I → Momentum)
    {A : I → ∀ x, SpinSlot → V x}
    (h : ∀ k, clusterFinite (fun i x => A i x k)) :
    clusterFinite (fun i x => directionRead (w i) (A i x)) := by
  have e : (fun i x => directionRead (w i) (A i x)) =
      (fun i => ∑ j, (w i j : ℂ) • (fun x => pauliRead j (A i x))) := by
    funext i x
    simp only [directionRead, Finset.sum_apply, Pi.smul_apply]
  rw [e]
  apply clusterFinite.sum
  intro j
  exact (clusterFinite.common_pauli j h).mult _

#print axioms XuGap.EnergyUnits.clusterFinite.fibre
#print axioms XuGap.EnergyUnits.clusterFinite.weights
#print axioms XuGap.EnergyUnits.clusterFinite.eval
#print axioms XuGap.EnergyUnits.clusterFinite.common_spin
#print axioms XuGap.EnergyUnits.clusterFinite.common_pauli
#print axioms XuGap.EnergyUnits.clusterFinite.common_direction

end EnergyUnits
end XuGap

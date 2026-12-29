import ClusterSpan

/-!
# Finite combinations with the same energy scale and parity
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

open Compose UniformGradient
open Continuum (PointFamily Motion Generators Sector Charges hookTests)

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {L ι : Type} [Group L] [TopologicalSpace L] {J : JointSpectrum H}
    {Z₀ : ContinuumSector J L ι} {F : PointMultiplet Z₀.fields.susy V τ}
    {C : MultipletChart Z₀ F} {Ω : H} {one : V}
    {p : Bool} {X Y : ℝ → ℝ → Op H} {a : ℝ}

theorem cluster_zero (C : MultipletChart Z₀ F) (Ω : H) (p : Bool) :
    clusterSpan C Ω p (fun _ _ => 0) := by
  refine Eventually.of_forall fun _ =>
    ⟨⊥,0,inferInstance,?_,le_rfl,Eventually.of_forall fun _ => ⟨0,Submodule.zero_mem _,?_⟩⟩
  · intro v hv
    have e : v = 0 := by simpa using hv
    rw [e]
    exact fun _ => map_zero _
  simp

theorem cluster_sum {I : Type} (s : Finset I) (c : I → ℂ) {X : I → ℝ → ℝ → Op H}
    (h : ∀ i, clusterSpan C Ω p (X i)) :
    clusterSpan C Ω p (fun t K => ∑ i ∈ s, c i • X i t K) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp only [Finset.sum_empty]; exact cluster_zero _ _ _
  | @insert i s hi ih =>
    simp only [Finset.sum_insert hi]
    refine cluster_convert (cluster_combine ih (h i) (c i)) ?_
    intro t K _
    exact add_comm _ _

theorem cluster_double {I K : Type} [Fintype I] [Fintype K]
    (c : I → ℂ) (d : K → ℂ) {A : I → K → ℝ → ℝ → Op H}
    (h : ∀ i j, clusterSpan C Ω p (fun t e => halfDistance (-t) • A i j t e))
    (expansion : ∀ t e, 0 < e → X t e = ∑ i, c i • ∑ j, d j • A i j t e) :
    clusterSpan C Ω p (fun t e => halfDistance (-t) • X t e) := by
  refine cluster_convert (cluster_sum Finset.univ c (fun i =>
    cluster_sum Finset.univ d (h i))) ?_
  intro t e he
  rw [expansion t e he,Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [smul_comm (halfDistance (-t)) (c i),Finset.smul_sum]
  exact congrArg (fun B : Op H => c i • B)
    (Finset.sum_congr rfl fun j _ => smul_comm _ _ _)

#print axioms XuGap.EnergyUnits.cluster_zero
#print axioms XuGap.EnergyUnits.cluster_sum
#print axioms XuGap.EnergyUnits.cluster_double

end EnergyUnits
end XuGap

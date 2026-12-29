import CommonFamily
import ClusterRoster

/-!
# The common spin parameters and the sector-dependent scalar subtraction
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

variable {I : Type}

structure CommonPoint where
  V : Type
  [add : AddCommGroup V]
  [modC : Module ℂ V]
  H : Type
  [norm : NormedAddCommGroup H]
  [inner : InnerProductSpace ℂ H]
  [complete : CompleteSpace H]
  L : Type
  [group : Group L]
  [top : TopologicalSpace L]
  ι : Type
  τ : Type
  spec : JointSpectrum H
  sector : ContinuumSector spec L ι
  fields : PointMultiplet sector.fields.susy V τ
  tensor : SpinSlots 1 5 →ₗ[ℂ] V
  scalar : V
  unit : V
  mean : ℂ

attribute [local instance] CommonPoint.add CommonPoint.modC CommonPoint.norm
  CommonPoint.inner CommonPoint.complete CommonPoint.group CommonPoint.top

def CommonPoint.column (x : CommonPoint) (i : Fin 4) (z : clusterParameter) : x.V :=
  clusterColumn x.fields x.tensor x.scalar x.unit x.mean i z

theorem common_scalar :
    clusterFinite (fun z x => CommonPoint.column x 0 z) :=
  clusterFinite.fixed (fun x : CommonPoint => x.scalar - x.mean • x.unit)

theorem common_current (u : I → WeylPair) :
    clusterFinite (fun i (x : CommonPoint) => x.fields.rayCurrent (u i)) := by
  have h := clusterFinite.fixed (I := I) (fun x : CommonPoint => x.fields.rightHook.currentForm)
  exact (((h.eval u).eval (fun i => conj (u i))).eval
    (fun i => conj (u i))).weights (fun x => -1/(2*x.fields.cX))

theorem common_oneform (w : I → Momentum) (z : I → WeylPair) :
    clusterFinite (fun i (x : CommonPoint) => x.fields.oneForm (w i) (z i)) := by
  have j := clusterFinite.common_direction w
    (A := fun _ (x : CommonPoint) k => x.fields.J k.1 k.2)
    (fun _ => clusterFinite.fixed _)
  apply clusterFinite.common_spin z (A := fun i (x : CommonPoint) k =>
    (-1/(2*x.fields.cX)) • x.fields.bar k
      (directionRead (w i) (fun b => x.fields.J b.1 b.2)))
  intro k
  exact (j.fibre (Y := CommonPoint.V) (fun x => x.fields.bar k)).weights
    (fun x => -1/(2*x.fields.cX))

#print axioms XuGap.EnergyUnits.common_scalar
#print axioms XuGap.EnergyUnits.common_current
#print axioms XuGap.EnergyUnits.common_oneform

end EnergyUnits
end XuGap

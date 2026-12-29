import CommonPoint

/-!
# A common finite span for the curl and the moving even primitive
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

variable {I : Type}

theorem common_mixed (u : I → WeylPair) (i k : Fin 2) :
    clusterFinite (fun j (x : CommonPoint) => x.fields.mixedAt (u j) i k) := by
  have h (b : Fin 2) :
      clusterFinite (fun j (x : CommonPoint) => x.fields.rightHook.j b (u j)) :=
    clusterFinite.common_spin u (A := fun _ (x : CommonPoint) => x.fields.rightHook.J b)
      (fun _ => clusterFinite.fixed _)
  have a : clusterFinite (fun j (x : CommonPoint) => x.fields.polarA (u j) k (u j)) := by
    have e := clusterFinite.common_spin u (A := fun j (x : CommonPoint) r =>
      x.fields.bar r (x.fields.rightHook.j k (u j))) (fun r =>
        (h k).fibre (Y := CommonPoint.V) (fun x => x.fields.bar r))
    simpa only [PointMultiplet.polarA,HookFrame.q,spinEval,LinearMap.add_apply,
      LinearMap.smul_apply] using e.weights (fun x => -1/(2*x.fields.cX))
  have b := clusterFinite.common_spin u (A := fun j (x : CommonPoint) r =>
    x.fields.deriv k r (x.fields.rightHook.j i (u j))) (fun r =>
      (h i).fibre (Y := CommonPoint.V) (fun x => x.fields.deriv k r))
  simpa only [PointMultiplet.mixedAt,HookFrame.p,spinEval,LinearMap.add_apply,
    LinearMap.smul_apply,Pi.smul_apply,Pi.sub_apply] using
    ((a.fibre (Y := CommonPoint.V) (fun x => x.fields.Q i)).mult
      (fun _ => (1/2:ℂ))).minus (b.weights (fun x => -1/(2*x.fields.cX)))

theorem common_curl (y z : I → WeylPair) {u : I → ∀ x : CommonPoint, x.V}
    (hu : clusterFinite u) (i k : Fin 2) (t : WeylPair) :
    clusterFinite (fun j (x : CommonPoint) => x.fields.curlPart (y j) (z j) (u j x) i k t) := by
  have e : clusterFinite (fun j x => if i = k then (0:(x : CommonPoint).V) else
      if i = 1 then u j x else -u j x) := by
    split_ifs
    · exact clusterFinite.fixed _
    · exact hu
    simpa only [neg_one_smul,Pi.neg_apply] using hu.mult (fun _ => -1)
  exact (e.mult (fun j => t 0*z j 1-t 1*z j 0)).plus
    ((common_mixed y i k).mult (fun j => y j 0*t 1-y j 1*t 0))

theorem common_primitive (u z : I → WeylPair) (w : I → Momentum) :
    clusterFinite (fun j (x : CommonPoint) =>
      x.fields.movingPrimitive (w j) (u j) (z j) (x.tensor (dottedQuartic (u j)))) := by
  unfold PointMultiplet.movingPrimitive
  apply clusterFinite.common_spin
  intro k
  apply clusterFinite.common_direction
  intro i
  have a := clusterFinite.fixed (I := I) (fun x : CommonPoint => x.tensor)
  exact common_curl (fun j => conj (u j)) z
    (a.eval (fun j => dottedQuartic (u j))) i.1 k (spinUnit i.2)

#print axioms XuGap.EnergyUnits.common_mixed
#print axioms XuGap.EnergyUnits.common_curl
#print axioms XuGap.EnergyUnits.common_primitive

end EnergyUnits
end XuGap

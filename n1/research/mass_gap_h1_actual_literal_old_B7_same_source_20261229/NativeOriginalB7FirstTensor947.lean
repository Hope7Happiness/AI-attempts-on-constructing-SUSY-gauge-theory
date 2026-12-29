import XuGap.WilsonSlot
import XuGap.AxialTransform
import XuGap.ConeDerivative
noncomputable section
open Filter Topology
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}

def nativeOriginalFirstTensor :
    WeylPair →ₗ[ℂ] WeylPair →ₗ[ℂ] WeylPair →ₗ[ℂ] V :=
  LinearMap.mk₂ ℂ
    (fun x y => F.c₁ • (F.rightHook.q y).comp (F.axialForm LinearMap.id x))
    (by
      intro x x' y
      ext z
      simp [map_add,smul_add])
    (by
      intro c x y
      ext z
      simp only [LinearMap.smul_apply, LinearMap.comp_apply,map_smul]
      module)
    (by
      intro x y y'
      ext z
      simp [HookFrame.q,spinEval,add_smul,smul_add]
      abel)
    (by
      intro c x y
      ext z
      simp [HookFrame.q,spinEval,smul_add,smul_smul,mul_comm,mul_left_comm,mul_assoc])

theorem nativeOriginalFirstTensor_apply (x y z : WeylPair) :
    nativeOriginalFirstTensor (F:=F) x y z =
      F.c₁ • F.rightHook.q y (F.axialState (x,z)) := rfl

theorem nativeOriginalFirstTensor_basis (i : Fin 2) (y z : WeylPair) :
    nativeOriginalFirstTensor (F:=F) (spinUnit i) y z = F.slotA y i z := by
  rw [nativeOriginalFirstTensor_apply,PointMultiplet.slotA]
  have e := (F.axial_slots LinearMap.id i z).1
  exact congrArg (fun v => F.c₁ • F.rightHook.q y v) e.symm


#print axioms XuGap.nativeOriginalFirstTensor_apply
#print axioms XuGap.nativeOriginalFirstTensor_basis
end XuGap

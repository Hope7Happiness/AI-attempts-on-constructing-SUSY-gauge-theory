import XuGap.NativeOriginalB7DottedShell947
import XuGap.NativeOriginalB7PrimitiveCompatibility947
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : SpinSlots 1 5 →ₗ[ℂ] V}
variable (A : SpinMultiplet C B R)
    (hu₀ : spinRay (spinUnit 0) 0 = 1)

/-- Old B7 reference rotation fields equal exactly the original
PointMultiplet.fields used by #1388 physical_row/physical_flux.
In particular B is the same normalized Bstar, not another curl. -/
theorem nativeOriginalB7_reference_fields :
    A.rotationFields hu₀ = F.fields := by
  apply nativeOriginalRotationFields_data_ext
  · rfl
  · change F.rightHook.q (spinPartner (conj (spinUnit 0))) = F.bar 1
    rw [spinUnit_real,spinPartner_unit_zero]
    exact spinColumn_unit F.bar 1
  · change F.rightHook.q (conj (spinUnit 0)) = F.bar 0
    rw [spinUnit_real]
    exact spinColumn_unit F.bar 0
  · funext i
    change F.rightHook.p i (conj (spinUnit 0)) = F.deriv i 0
    rw [spinUnit_real]
    exact spinColumn_unit (F.deriv i) 0
  · funext i
    change F.rightHook.p i (spinPartner (conj (spinUnit 0))) = F.deriv i 1
    rw [spinUnit_real,spinPartner_unit_zero]
    exact spinColumn_unit (F.deriv i) 1
  · funext i
    change F.rightHook.j i (conj (spinUnit 0)) = F.J i 0
    rw [spinUnit_real]
    exact spinColumn_unit (F.J i) 0
  · funext i
    change F.rightHook.j i (spinPartner (conj (spinUnit 0))) = F.J i 1
    rw [spinUnit_real,spinPartner_unit_zero]
    exact spinColumn_unit (F.J i) 1
  · rfl
  · rfl
  · rw [A.rotation_curl hu₀,A.base]
    rfl

#print axioms XuGap.nativeOriginalB7_reference_fields
end XuGap

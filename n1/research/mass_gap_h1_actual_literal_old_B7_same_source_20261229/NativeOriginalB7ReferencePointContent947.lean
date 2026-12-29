import XuGap.NativeOriginalB7TensorCartan947
import XuGap.TensorContent

noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    {P : PointParity R} {B₀ : TensorBasis V}
variable {T W I : Type} [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]
    {D : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W}
    (S : RotationShell F.fields D φ I)

/-- The newer point rotation is the literal older measured reference
shell point action. This uses actual F.bar 1 and the same polarized
reference charge, not an independently supplied cohomological ward. -/
def nativeOriginalReferencePointRotation : PointRotation (F.rightHook.q (spinUnit 1)) where
  act := S.rotation
  ward y hy := by
    have hQ : F.rightHook.q (spinUnit 1)=F.fields.q := spinColumn_unit F.bar 1
    rw [hQ] at hy ⊢
    exact S.point_rotation y hy

omit [MeasurableSpace Λ] in
theorem nativeOriginalReferencePointRotation_act :
    (nativeOriginalReferencePointRotation S).act=S.rotation := rfl

variable (law : TensorLaw P B₀) (hrot : S.rotation=B₀.axis diagonalRate)

/-- The dotted content of this same genuine measured point rotation is
the official content of the actual tensor basis. No independently
assumed dotted decomposition on a different point orbit. -/
def nativeOriginalReferenceDottedContent :
    DottedContent (law.left
      (W:=nativeOriginalReferencePointRotation S)
      ((nativeOriginalReferencePointRotation_act S).trans hrot)) :=
  law.content ((nativeOriginalReferencePointRotation_act S).trans hrot)

#print axioms XuGap.nativeOriginalReferencePointRotation
#print axioms XuGap.nativeOriginalReferencePointRotation_act
#print axioms XuGap.nativeOriginalReferenceDottedContent
end XuGap

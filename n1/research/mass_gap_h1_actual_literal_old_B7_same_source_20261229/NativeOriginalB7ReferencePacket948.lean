import XuGap.NativeOriginalB7MeasuredShellComplete948
import XuGap.NativeOriginalB7ReferenceRegroup948

noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace Classical SchwartzMap FourierTransform
namespace XuGap
open NativeSchwartz NativeOriginalB7PhysicalAnnulus947 NativeOriginalB7ShellQuotient947
set_option maxHeartbeats 1700000
set_option synthInstance.maxHeartbeats 250000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} (P : PointParity R) (tb : TensorBasis V)
variable {T W I : Type} [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]

/-- A single reference shell has one point rotation and one dotted
content, determined rather than chosen independently. -/
structure NativeMeasuredReferencePacket (tests : RotationTests T)
    (φ : T →ₗ[ℂ] V →ₗ[ℂ] W) where
  shell : RotationShell F.fields tests φ I
  law : TensorLaw P tb
  cartan : ∀ i j, tests.M i j = if i=j then leftEigen i else 0
  rotation : shell.rotation = tb.axis diagonalRate

variable {P tb} {tests : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W}
    (Q : NativeMeasuredReferencePacket (I:=I) P tb tests φ)

def NativeMeasuredReferencePacket.point : PointRotation (F.rightHook.q (spinUnit 1)) :=
  nativeOriginalReferencePointRotation Q.shell

def NativeMeasuredReferencePacket.dotted :=
  nativeOriginalReferenceDottedContent Q.shell Q.law Q.rotation

theorem NativeMeasuredReferencePacket.point_act :
    Q.point.act = tb.axis diagonalRate := Q.rotation

#print axioms XuGap.NativeMeasuredReferencePacket.point
#print axioms XuGap.NativeMeasuredReferencePacket.dotted
#print axioms XuGap.NativeMeasuredReferencePacket.point_act
end XuGap

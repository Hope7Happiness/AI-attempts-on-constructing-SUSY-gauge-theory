import XuGap.NativeOriginalB7DottedAxis947
import XuGap.NativeOriginalB7TensorCartan947
import XuGap.NativeOriginalB7DottedShell947

noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
open NativeOriginalB7DottedAxis947

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (Y : SpecialTensor R) (p₀ : ∀ i j,C.HasParity false (F.J i j))
    {P : PointParity R} {B₀ : TensorBasis V} (law : TensorLaw P B₀)
variable {T W I : Type} [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]
    {D : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W}
    (S : RotationShell F.fields D φ I)

/-- Every ray uses the same original measured reference shell,
transported through the actual common dotted-only frame action. -/
def nativeOriginalRayShellFromReference {u : WeylPair} (hu : spinRay u 0=1)
    (e : V ≃ₗ[ℂ] V)
    (hFields : (nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu =
      F.fields.onFaithful e) :
    RotationShell ((nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu)
      D (commonPullMiddle e φ) I :=
  nativeOriginalDottedShell S e hFields

include law in
/-- The transported older shell has the SAME measured left Cartan axis.
The compact dotted action has the original pure-power read on every
copy of the same finite tensor table. -/
theorem nativeOriginalRayShellFromReference_cartan {u : WeylPair}
    (hu : spinRay u 0=1) (e : V ≃ₗ[ℂ] V) (U : WeylPair →ₗ[ℂ] WeylPair)
    (hFields : (nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu =
      F.fields.onFaithful e)
    (hPure : ∀ k a d,e (B₀.inject k
        (spinPairPower (B₀.L.undotted k) (B₀.L.dotted k) a d)) =
      B₀.inject k (spinPairPower (B₀.L.undotted k) (B₀.L.dotted k) a (U d)))
    (hM : ∀ i j,D.M i j=if i=j then leftEigen i else 0)
    (hRot : S.rotation=B₀.axis diagonalRate) :
    (nativeOriginalOldSpinMultiplet Y p₀).cartan
      (nativeOriginalRayShellFromReference Y p₀ S hu e hFields) := by
  apply nativeOriginalTensorCartan_old Y p₀ law
  · exact hM
  · rw [nativeOriginalRayShellFromReference,
      nativeOriginalDottedShell_rotation S e hFields]
    · exact hRot
    · rw [hRot]
      exact actualDotted_Cartan_commutes B₀ e U hPure


#print axioms XuGap.nativeOriginalRayShellFromReference
#print axioms XuGap.nativeOriginalRayShellFromReference_cartan
end XuGap

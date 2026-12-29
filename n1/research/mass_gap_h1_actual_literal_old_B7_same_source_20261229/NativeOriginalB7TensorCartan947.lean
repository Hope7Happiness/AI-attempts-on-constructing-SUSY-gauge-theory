import XuGap.NativeOriginalB7BoostCompatibility947
import XuGap.NativeOriginalB7PrimitiveCompatibility947
import XuGap.TensorSlope
import XuGap.LeftCartan
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap

theorem nativeOriginalLeftSlope_read {f : ℂ → ℂ} {a : ℂ} (h : LeftSlope f a) :
    leftDerivative f = a := by
  obtain ⟨b,h⟩ := h
  have r := (h 1).deriv
  have i := (h Complex.I).deriv
  simp only [one_mul,mul_one,map_one,Complex.conj_I] at r i
  rw [leftDerivative,r,i]
  linear_combination -((a-b)/2)*Complex.I_mul_I

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} (Y : SpecialTensor R)
    (p₀ : ∀ i j, C.HasParity false (F.J i j))
variable {P : PointParity R} {B₀ : TensorBasis V} (law : TensorLaw P B₀)

theorem nativeOriginal_track_diagonal_matrix (z : ℂ) :
    B.matrix (B.track cartanPath z) = B.matrix (B.diagonalLift z) := by
  rw [B.track_read]
  apply nativeOriginal_spinMap_ext
  intro i
  rw [B.diagonal_spin]
  fin_cases i <;> ext j <;> fin_cases j <;>
    simp [cartanPath,longSpin,leftEigen,entryWeight,spinUnit,Pi.single_apply,Complex.exp_neg] <;> ring_nf <;> rw [← Complex.exp_neg] <;> congr 1 <;> ring

include law in
/-- Actual TensorLaw.rate already differentiates the same full real
Lorentz action on the genuine common tensor basis, against every
linear detector. The old LeftCartan condition is its complex-linear
part on the same diagonal lift, not a new measured rate. -/
theorem nativeOriginalTensorCartan_read (w : V) (f : V →ₗ[ℂ] ℂ) :
    f (B₀.axis diagonalRate w) =
      leftDerivative (fun z => f (R.act (B.diagonalLift z) w)) := by
  have hs := law.rate diagonalRate w f
  have hg : (fun z => f (R.act (B.track cartanPath z) w)) =
      (fun z => f (R.act (B.diagonalLift z) w)) := by
    funext z
    rw [law.factors (nativeOriginal_track_diagonal_matrix (B:=B) z)]
  rw [hg] at hs
  exact (nativeOriginalLeftSlope_read hs).symm

variable {T W I : Type} [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]
    {r : RotationFields V} {D : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W}
    (sh : RotationShell r D φ I)

include law in
theorem nativeOriginalTensorCartan_old
    (hM : ∀ i j,D.M i j=if i=j then leftEigen i else 0)
    (hrot : sh.rotation=B₀.axis diagonalRate) :
    (nativeOriginalOldSpinMultiplet Y p₀).cartan sh := by
  refine ⟨hM,?_⟩
  intro v i
  rw [hrot]
  exact nativeOriginalTensorCartan_read law v ((LinearMap.proj i).comp sh.eval)

#print axioms XuGap.nativeOriginalLeftSlope_read
#print axioms XuGap.nativeOriginal_track_diagonal_matrix
#print axioms XuGap.nativeOriginalTensorCartan_read
#print axioms XuGap.nativeOriginalTensorCartan_old
end XuGap

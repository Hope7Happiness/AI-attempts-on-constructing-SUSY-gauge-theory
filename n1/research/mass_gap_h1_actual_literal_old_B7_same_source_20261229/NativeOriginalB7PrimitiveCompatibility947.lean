import XuGap.NativeOriginalB7PrimitiveRead947
import XuGap.SpinMultiplet
import XuGap.DottedQuartic

noncomputable section
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}

theorem nativeOriginal_dottedQuartic_monomial (u : WeylPair) :
    dottedQuartic u = dottedMonomial 4 (conj u) := by
  funext i
  have h : i.1.val=0 := by omega
  simp [dottedQuartic,spinPowers,dottedMonomial,h]

variable [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
variable (Y : SpecialTensor R)
variable (p₀ : ∀ i j, C.HasParity false (F.J i j))

/-- The old B7 spin action constructed from the same actual newer
PointLorentz and anchored special tensor, not an independent point fit. -/
def nativeOriginalOldSpinMultiplet : SpinMultiplet C B Y.table where
  act := R.act
  point := R.field
  axial g x := by
    rcases x with ⟨u,d⟩
    exact R.axial g u d
  left g x f := R.left g x f
  right := R.right
  base := by
    rw [nativeOriginal_dottedQuartic_monomial,show conj (spinUnit 0) = spinUnit 0 by
      funext i; fin_cases i <;> simp [spinUnit,Pi.single_apply],Y.anchor]
  quartic g u := by
    simp only [nativeOriginal_dottedQuartic_monomial]
    rw [Y.rotate,dottedMap_conj]
  current_even := p₀
  tensor_even := Y.even

theorem nativeOriginalOldRadialWord (u : WeylPair) (x : Spatial) (s : V) :
    C.logM x s (F.rayCurrent u) (F.oneForm (spaceVector x) (conj u))
      (F.movingPrimitive (spaceVector x) u (spinPartner (conj u)) (Y.table (dottedQuartic u))) =
      Y.logPrimitive u x s := by
  rw [nativeOriginal_dottedQuartic_monomial,nativeOriginal_spinPartner_opposite,
    nativeOriginal_movingPrimitive_velocityB]
  rfl

#print axioms XuGap.nativeOriginal_dottedQuartic_monomial
#print axioms XuGap.nativeOriginalOldSpinMultiplet
#print axioms XuGap.nativeOriginalOldRadialWord
end XuGap

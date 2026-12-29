import XuGap.NativeOriginalB7CompactDottedFrame947
import XuGap.NativeOriginalB7ReferenceFields947

noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (Y : SpecialTensor R) (p₀ : ∀ i j,C.HasParity false (F.J i j))
variable {u : WeylPair} (hu : spinRay u 0=1) (e : V ≃ₗ[ℂ] V)
variable (hQ : ∀ i v,e (F.Q i v)=F.Q i (e v))
    (hBar : ∀ z v,e (F.rightHook.q z v)=
      F.rightHook.q (nativeInverseDottedFrame u z) (e v))

include hQ hBar in
omit [MeasurableSpace Λ] in
/-- Exact normalized mixed bracket gives derivative covariance from
the same original compact odd action. No independent derivative
registration for a new rotated frame. -/
theorem nativeOriginalCompactDotted_derivative (i : Fin 2) (z : WeylPair) (v : V) :
    e (F.rightHook.p i z v)=F.rightHook.p i (nativeInverseDottedFrame u z) (e v) := by
  apply smul_right_injective V (show (2:ℂ)≠0 by norm_num)
  change (2:ℂ) • e (F.rightHook.p i z v) = (2:ℂ) • F.rightHook.p i (nativeInverseDottedFrame u z) (e v)
  rw [← map_smul,← F.rightHook.polar_bracket,← F.rightHook.polar_bracket,
    map_add,hBar]
  change F.rightHook.q (nativeInverseDottedFrame u z) (e (F.Q i v)) +
    e (F.Q i (F.rightHook.q z v)) =
    F.rightHook.q (nativeInverseDottedFrame u z) (F.Q i (e v)) +
      F.Q i (F.rightHook.q (nativeInverseDottedFrame u z) (e v))
  rw [hQ,hQ,hBar]

include hQ hBar in
/-- The original common compact dotted action gives the literal ten
old rotation field slots from four actual charge/current/scalar/tensor
covariance reads. Derivatives are derived by the normalized algebra;
the special tensor has the same original anchor. -/
theorem nativeOriginalCompactDotted_fields
    (hJ : ∀ i z,e (F.rightHook.j i z)=
      F.rightHook.j i (nativeInverseDottedFrame u z))
    (hX : e F.X=F.X) (hXs : e F.Xstar=F.Xstar)
    (hTensor : ∀ d,e (Y.table (dottedMonomial 4 d)) =
      Y.table (dottedMonomial 4 (nativeInverseDottedFrame u d))) :
    (nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu = F.fields.onFaithful e := by
  apply nativeOriginalRotationFields_dotted_pull F.fields
    ((nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu) e
  · exact hQ
  · intro v
    change e (F.rightHook.q (spinPartner (conj u)) v)=F.bar 1 (e v)
    rw [nativeOriginal_spinPartner_opposite,hBar,nativeInverseDottedFrame_second hu]
    rw [show F.rightHook.q (spinUnit 1)=F.bar 1 from spinColumn_unit F.bar 1]
  · intro v
    change e (F.rightHook.q (conj u) v)=F.bar 0 (e v)
    rw [hBar,nativeInverseDottedFrame_first hu]
    rw [show F.rightHook.q (spinUnit 0)=F.bar 0 from spinColumn_unit F.bar 0]
  · intro i v
    change e (F.rightHook.p i (conj u) v)=F.deriv i 0 (e v)
    rw [nativeOriginalCompactDotted_derivative e hQ hBar,nativeInverseDottedFrame_first hu]
    rw [show F.rightHook.p i (spinUnit 0)=F.deriv i 0 from spinColumn_unit (F.deriv i) 0]
  · intro i v
    change e (F.rightHook.p i (spinPartner (conj u)) v)=F.deriv i 1 (e v)
    rw [nativeOriginal_spinPartner_opposite,
      nativeOriginalCompactDotted_derivative e hQ hBar,nativeInverseDottedFrame_second hu]
    rw [show F.rightHook.p i (spinUnit 1)=F.deriv i 1 from spinColumn_unit (F.deriv i) 1]
  · intro i
    change e (F.rightHook.j i (conj u))=F.J i 0
    rw [hJ,nativeInverseDottedFrame_first hu]
    exact spinColumn_unit (F.J i) 0
  · intro i
    change e (F.rightHook.j i (spinPartner (conj u)))=F.J i 1
    rw [nativeOriginal_spinPartner_opposite,hJ,nativeInverseDottedFrame_second hu]
    exact spinColumn_unit (F.J i) 1
  · exact hX
  · exact hXs
  · rw [(nativeOriginalOldSpinMultiplet Y p₀).rotation_curl hu,
      nativeOriginal_dottedQuartic_monomial,map_smul,hTensor,
      nativeInverseDottedFrame_first hu,Y.anchor]
    rfl

#print axioms XuGap.nativeOriginalCompactDotted_derivative
#print axioms XuGap.nativeOriginalCompactDotted_fields
end XuGap

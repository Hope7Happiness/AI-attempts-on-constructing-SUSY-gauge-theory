import XuGap.TensorWeights
import XuGap.ChargeFrame
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V W:Type} [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W]
  (e:V≃ₗ[ℂ]W) (T:TensorBasis W)

def actualFaithfulTensorBasis:TensorBasis V where
  L:=T.L
  basis:=T.basis.map e.symm

theorem actualFaithfulTensorBasis_inject (k:T.L.copy) (x:T.space k):
    e ((actualFaithfulTensorBasis e T).inject k x)=T.inject k x:=by
  suffices h:e.toLinearMap.comp ((actualFaithfulTensorBasis e T).inject k)=T.inject k from
    LinearMap.congr_fun h x
  apply (Pi.basisFun ℂ (T.L.places k)).ext
  intro i
  rw [LinearMap.comp_apply, T.inject_unit k i]
  have h := (actualFaithfulTensorBasis e T).inject_unit k i
  have h' : (actualFaithfulTensorBasis e T).inject k (Pi.basisFun ℂ (T.L.places k) i) =
      (actualFaithfulTensorBasis e T).basis ⟨k,i⟩ := h
  exact (congrArg e h').trans (by simp [actualFaithfulTensorBasis])

variable {H τ:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {L ι:Type} [Group L] [TopologicalSpace L] [MeasurableSpace L]
  {S:JointSpectrum H} {Z:ContinuumSector S L ι}
  {F:PointMultiplet Z.fields.susy V τ} {C:MultipletChart Z F}
  {B:SpinKinematics Z.action} {R:PointLorentz C B} (P:PointParity R)
  (a:L→*Module.End ℂ W) (Γ:Module.End ℂ W)
  (hR:∀ g v,e (R.act g v)=a g (e v))
  (hP:∀ v,e (P.sign v)=Γ (e v))
  (hTurn:∀ g k u d,a g (T.inject k (spinPairPower _ _ u d))=
    T.inject k (spinPairPower _ _ (B.matrix g u) (dottedMap (B.matrix g) d)))
  (hGrade:∀ k (x:T.space k),Γ (T.inject k x)=if T.L.odd k then -T.inject k x else T.inject k x)
include hR hP hTurn hGrade in
theorem actualFaithfulTensorLaw:
    TensorLaw P (actualFaithfulTensorBasis e T) where
  grade k x:=by
    apply e.injective
    rw [hP,actualFaithfulTensorBasis_inject,hGrade]
    change (if T.L.odd k then -T.inject k x else T.inject k x) =
        e (if T.L.odd k then -(actualFaithfulTensorBasis e T).inject k x else
          (actualFaithfulTensorBasis e T).inject k x)
    cases hk:T.L.odd k <;> simp [hk,actualFaithfulTensorBasis_inject]
  turn g k u d:=by
    apply e.injective
    rw [hR,actualFaithfulTensorBasis_inject]
    change a g (T.inject k (spinPairPower (T.L.undotted k) (T.L.dotted k) u d)) =
      e ((actualFaithfulTensorBasis e T).inject k
        (spinPairPower (T.L.undotted k) (T.L.dotted k) (B.matrix g u) (dottedMap (B.matrix g) d)))
    rw [hTurn,actualFaithfulTensorBasis_inject]
include hR hP hTurn hGrade in
theorem actualFaithfulTensorWeights:R.Weights:=
  (actualFaithfulTensorLaw e T P a Γ hR hP hTurn hGrade).weights
theorem actualPointLorentz_chargeLaw (R:PointLorentz C B):B.chargeLaw:=by
  intro g j v
  have h:=R.charge g (spinUnit j) v
  cases j using Fin.cases with
  | zero => simpa [ContinuumSector.coreQ,spinEval,spinUnit] using h
  | succ j =>
    have hj:j=0:=Subsingleton.elim _ _
    subst j
    simpa [ContinuumSector.coreQ,spinEval,spinUnit] using h
#print axioms XuGap.actualFaithfulTensorBasis_inject
#print axioms XuGap.actualFaithfulTensorLaw
#print axioms XuGap.actualFaithfulTensorWeights
#print axioms XuGap.actualPointLorentz_chargeLaw
end XuGap


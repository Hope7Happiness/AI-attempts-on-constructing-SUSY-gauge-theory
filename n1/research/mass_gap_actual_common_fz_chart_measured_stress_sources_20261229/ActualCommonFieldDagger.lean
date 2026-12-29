import XuGap.ActualSUSYDerivativeAdjoint
import XuGap.ActualFaithfulChart
import XuGap.HookPhases
noncomputable section
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (e:ActualFaithfulFieldSpace Z.fields K A≃ₗ[ℂ]W)
  (M:W→ₛₗ[starRingEnd ℂ]W)
  (hRead:∀ f p v,(actualFaithfulPointMultiplet Z.fields K A).smear f p v=
    (Z.fields.smear (p,e v) f.val).act)
  (hConj:∀ p w,Z.fields.conjugate (p,w)=(p,M w))
def actualCommonPullDagger :
    ActualFaithfulFieldSpace Z.fields K A→ₛₗ[starRingEnd ℂ]ActualFaithfulFieldSpace Z.fields K A where
  toFun v:=e.symm (M (e v))
  map_add' v w:=by simp
  map_smul' c v:=by simp
theorem actualCommonPullDagger_read (v:ActualFaithfulFieldSpace Z.fields K A):
    e (actualCommonPullDagger Z K A e M v)=M (e v):=by
  simp [actualCommonPullDagger]
include hRead hConj in
theorem actualCommonPullDagger_adjoint (f:OriginalRealCompactTest) (p:Bool)
    (v:ActualFaithfulFieldSpace Z.fields K A):
    CoreAdjoint ((actualFaithfulPointMultiplet Z.fields K A).smear f p v)
      ((actualFaithfulPointMultiplet Z.fields K A).smear f p (actualCommonPullDagger Z K A e M v)):=by
  rw [hRead,hRead,actualCommonPullDagger_read,←hConj]
  exact actualRealCompactAdjoint Z.fields (p,e v) f
include hRead hConj in
theorem actualCommonPullDagger_derivative (i j:Fin 2) (v:ActualFaithfulFieldSpace Z.fields K A):
    actualCommonPullDagger Z K A e M ((actualFaithfulPointMultiplet Z.fields K A).deriv i j v)=
      (actualFaithfulPointMultiplet Z.fields K A).deriv j i (actualCommonPullDagger Z K A e M v):=by
  apply (actualFaithfulPointMultiplet Z.fields K A).detects
  intro f p
  have h1:=actualCommonPullDagger_adjoint Z K A e M hRead hConj f p
    ((actualFaithfulPointMultiplet Z.fields K A).deriv i j v)
  have h2:=actualCommonPullDagger_adjoint Z K A e M hRead hConj f p v
  rw [(actualFaithfulPointMultiplet Z.fields K A).hd] at h1
  rw [(actualFaithfulPointMultiplet Z.fields K A).hd]
  exact h1.unique (actualSUSYDerivative_adjoint Z.fields.susy i j _ _ h2)
include hRead hConj in
theorem actualCommonFieldDagger : FieldDagger (actualFaithfulPointMultiplet Z.fields K A)
    (actualCommonPullDagger Z K A e M) :=
  ⟨actualCommonPullDagger_adjoint Z K A e M hRead hConj,
   actualCommonPullDagger_derivative Z K A e M hRead hConj⟩
#print axioms XuGap.actualCommonPullDagger_read
#print axioms XuGap.actualCommonPullDagger_adjoint
#print axioms XuGap.actualCommonPullDagger_derivative
#print axioms XuGap.actualCommonFieldDagger
end XuGap

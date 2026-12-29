import XuGap.ActualCommonParityProject
import XuGap.PointParity
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] [MeasurableSpace L]
  {S:JointSpectrum H} (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)
  (e:ActualFaithfulFieldSpace Z.fields K A≃ₗ[ℂ]W)
  (Γ:Module.End ℂ W) (hΓ:Γ*Γ=1)
  (Rall:OriginalRealCompactTest→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (hRead:∀ f p v,(actualFaithfulPointMultiplet Z.fields K A).smear f p v=
    actualCommonTaggedRead Γ Rall f p (e v))
  (B:SpinKinematics Z.action)
  (T:PointLorentz (actualFaithfulChart Z K A L₀) B)
  (a:L→*Module.End ℂ W)
  (hAct:∀ g v,e (T.act g v)=a g (e v))
  (hEven:∀ g w,a g (Γ w)=Γ (a g w))
def actualCommonPullParity : Module.End ℂ (ActualFaithfulFieldSpace Z.fields K A):=
  e.symm.toLinearMap.comp (Γ.comp e.toLinearMap)
omit [MeasurableSpace L] in
theorem actualCommonPullParity_read (v:ActualFaithfulFieldSpace Z.fields K A):
    e (actualCommonPullParity Z K A e Γ v)=Γ (e v):=by
  simp [actualCommonPullParity]
include hΓ hRead hAct hEven in
def actualCommonPointParity : PointParity T where
  sign := actualCommonPullParity Z K A e Γ
  test f p v:=by
    rw [hRead,actualCommonPullParity_read,actualCommonTaggedRead_sign Γ hΓ Rall]
    cases p <;> simp only [Bool.false_eq_true,if_false,if_true,hRead]
  label p v:=L₀.parity p (actualFaithfulRep Z K A v)
  rotate g v:=by
    apply e.injective
    rw [hAct,actualCommonPullParity_read,actualCommonPullParity_read,hAct,hEven]
#print axioms XuGap.actualCommonPullParity_read
#print axioms XuGap.actualCommonPointParity
end XuGap


import XuGap.ActualTaggedCommonEquiv
import XuGap.ChartAssembly
import XuGap.SingleParity
noncomputable section
open scoped ComplexConjugate SchwartzMap
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)
  (e:ActualFaithfulFieldSpace Z.fields K A≃ₗ[ℂ]W)
  (hRead:∀ f p v,(actualFaithfulPointMultiplet Z.fields K A).smear f p v=
    (Z.fields.smear (p,e v) f.val).act)
include hRead in
theorem actualTaggedChart_readTest (p:Bool) (v:ActualFaithfulFieldSpace Z.fields K A)
    (f:SpaceTest) (hf:HasCompactSupport (⇑f:Momentum→ℂ)):
    (actualFaithfulChart Z K A L₀).readTest p f v=(Z.fields.smear (p,e v) f).act:=by
  change (actualFaithfulPointMultiplet Z.fields K A).smear (actualChartTest f).1 p v+
    Complex.I • (actualFaithfulPointMultiplet Z.fields K A).smear (actualChartTest f).2 p v=_
  rw [hRead,hRead,(actualChartTest_eq f hf).1,(actualChartTest_eq f hf).2]
  exact actualPhysicalCompactSmear_split Z (p,e v) f hf
include hRead in
theorem actualTaggedChart_evenRepresents (v:ActualFaithfulFieldSpace Z.fields K A)
    (hv:SingleParity (actualFaithfulPointMultiplet Z.fields K A) false v):
    (actualFaithfulChart Z K A L₀).represents (false,e v) v:=by
  intro f hf
  rw [actualTaggedChart_readTest Z K A L₀ e hRead false v f hf]
  change _+((actualFaithfulPointMultiplet Z.fields K A).smear (actualChartTest f).1 true v+
    Complex.I • (actualFaithfulPointMultiplet Z.fields K A).smear (actualChartTest f).2 true v)=_
  have h (t:OriginalRealCompactTest):
      (actualFaithfulPointMultiplet Z.fields K A).smear t true v=0:=hv t
  rw [h,h,smul_zero,add_zero,add_zero]
#print axioms XuGap.actualTaggedChart_readTest
#print axioms XuGap.actualTaggedChart_evenRepresents
end XuGap

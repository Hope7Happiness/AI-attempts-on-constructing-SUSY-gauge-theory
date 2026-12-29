import XuGap.ActualTaggedCommonEquivWard
import XuGap.ActualFaithfulScalarSource
import XuGap.ActualCommonChartCovarianceFromMix
noncomputable section
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)
  (R:OriginalRealCompactTest→Bool→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (read:∀ f p w,R f p w=(Z.fields.smear (p,w) f.val).act)
  (hTag:∀ i,Z.fields.parity i=i.1)
  (π:Bool→Module.End ℂ W)
  (hSum:∀ w,π false w+π true w=w)
  (hProj:∀ f p t w,R f t (π p w)=if p=t then R f t w else 0)
  (detect:∀ w:W,(∀ f t,R f t w=0)→w=0)
  (B:ActualFreeScalarAnchors Z A) (s l:W)
  (hs:B.scalar=Finsupp.single (false,s) 1)
  (hl:B.one=Finsupp.single (false,l) 1)
  (hse:π false s=s) (hle:π false l=l)
local notation "E" => actualTaggedCommonEquiv Z K A R read hTag π hSum hProj detect
include hs hse in
theorem actualTaggedCommonEquiv_scalar:E (actualFaithfulScalar Z K A B)=s:=by
  unfold actualFaithfulScalar
  rw [hs,actualTaggedCommonEquiv_single,hse]
include hl hle in
theorem actualTaggedCommonEquiv_one:E (actualFaithfulOne Z K A B)=l:=by
  unfold actualFaithfulOne
  rw [hl,actualTaggedCommonEquiv_single,hle]
variable (a:L→*Module.End ℂ W)
  (hMix:∀ g p w,(Z.mix g (p,w)).sum (fun j c=>c • j.2)=a g w)
  (hParity:∀ g p w j,j∈(Z.mix g (p,w)).support→j.1=p)
  (hInvariant:∀ g,a g s=s)
include read hTag hSum hProj detect hs hse hMix hParity hInvariant in
theorem actualTaggedScalarSource:
    ScalarSource (actualFaithfulChart Z K A L₀) (actualFaithfulScalar Z K A B) (actualFaithfulOne Z K A B):=by
  apply actualFaithfulScalar_source Z K A L₀ B
  intro g
  intro u v
  unfold MultipletChart.point
  have hRead:=actualTaggedCommonEquiv_smear Z K A R read hTag π hSum hProj detect
  rw [actualFaithfulChart_commonForms Z K A L₀ E (fun p w=>(p,w)) hRead,
    actualFaithfulChart_commonForms Z K A L₀ E (fun p w=>(p,w)) hRead,
    actualTaggedCommonEquiv_scalar Z K A R read hTag π hSum hProj detect B s hs hse]
  have h (p:Bool):(Z.fields.form (p,s)).read 0 u v=
      (Z.fields.form (p,s)).read 0 (Z.action.transform g u) (Z.action.transform g v):=by
    simpa only [hInvariant,map_zero] using actualTaggedPointRead_mix Z R read a hMix hParity g p s 0 u v
  rw [h false,h true]
#print axioms XuGap.actualTaggedCommonEquiv_scalar
#print axioms XuGap.actualTaggedCommonEquiv_one
#print axioms XuGap.actualTaggedScalarSource
end XuGap

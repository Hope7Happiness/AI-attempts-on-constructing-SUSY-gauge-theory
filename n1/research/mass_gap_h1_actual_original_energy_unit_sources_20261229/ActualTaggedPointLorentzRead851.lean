import XuGap.ActualTaggedPointLorentz851

noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
set_option maxHeartbeats 1000000
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] [MeasurableSpace L]
  {S:JointSpectrum H} (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (reader:OriginalRealCompactTest→Bool→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (read:∀ f p w,reader f p w=(Z.fields.smear (p,w) f.val).act)
  (hTag:∀ i,Z.fields.parity i=i.1)
  (π:Bool→Module.End ℂ W)
  (hSum:∀ w,π false w+π true w=w)
  (hProj:∀ f p t w,reader f t (π p w)=if p=t then reader f t w else 0)
  (detect:∀ w:W,(∀ f t,reader f t w=0)→w=0)
  (a:L→*Module.End ℂ W)
  (hMix:Z.mix=actualTaggedOriginalMix a)
  (B:SpinKinematics Z.action)
  (q bar:Fin 2→Module.End ℂ W) (J:Fin 2→Fin 2→W)
  (hq:∀ i p w,K.qLabel i (p,w)=(!p,q i w))
  (hb:∀ i p w,K.barLabel i (p,w)=(!p,bar i w))
  (hJ:∀ i j,A.J i j=Finsupp.single (false,J i j) 1)
  (hEven:∀ i j,π false (J i j)=J i j)
  (hAxial:∀ g u d,a g (commonAxial J u d)=commonAxial J (B.matrix g u) (dottedMap (B.matrix g) d))
  (hLeft:∀ g u w,a g (spinEval u q w)=spinEval (B.matrix g u) q (a g w))
  (hRight:∀ g u w,a g (spinEval u bar w)=spinEval (dottedMap (B.matrix g) u) bar (a g w))


local notation "E" => actualTaggedCommonEquiv Z K A reader read hTag π hSum hProj detect
local notation "R" => actualTaggedPointLorentz Z K A reader read hTag π hSum hProj detect
    a hMix B q bar J hq hb hJ hEven hAxial hLeft hRight
theorem actualTaggedPointLorentz_read (g:L) (v:ActualFaithfulFieldSpace Z.fields K A):
    E ((R).act g v)=a g (E v) := by
  change E (commonPullAction E a g v)=a g (E v)
  exact commonPullAction_read E a g v
#print axioms XuGap.actualTaggedPointLorentz_read
end XuGap

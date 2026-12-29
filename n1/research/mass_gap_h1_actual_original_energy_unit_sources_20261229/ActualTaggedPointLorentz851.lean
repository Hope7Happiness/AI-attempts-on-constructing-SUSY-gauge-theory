import XuGap.ActualCommonPointLorentz
import XuGap.ActualTaggedCommonEquivWard
import XuGap.ActualTaggedOriginalSector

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

def actualTaggedPointLorentz :=
  @actualCommonPointLorentz H W L _ _ _ _ _ _ _ _ S Z K A
    (ActualFreeLabelClosure.fromTagged Z.fields hTag reader read) reader read
    (actualTaggedCommonEquiv Z K A reader read hTag π hSum hProj detect) a
    (fun g p w=>by rw [hMix]; exact actualTaggedOriginalMix_sum a g p w)
    (fun g p w j hj=>by rw [hMix] at hj; exact actualTaggedOriginalMix_parity a g p w j hj)
    (actualTaggedCommonEquiv_smear Z K A reader read hTag π hSum hProj detect)
    B q bar J hTag hq
    (actualTaggedCommonEquiv_Q Z K A reader read hTag π hSum hProj detect q hq)
    (actualTaggedCommonEquiv_bar Z K A reader read hTag π hSum hProj detect bar hb)
    (actualTaggedCommonEquiv_J Z K A reader read hTag π hSum hProj detect J hJ hEven)
    hAxial hLeft hRight Z.cyclic

#print axioms XuGap.actualTaggedPointLorentz
end XuGap

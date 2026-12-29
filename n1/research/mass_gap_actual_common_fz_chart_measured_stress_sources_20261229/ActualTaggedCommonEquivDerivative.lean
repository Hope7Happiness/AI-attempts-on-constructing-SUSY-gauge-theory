import XuGap.ActualTaggedCommonEquivWard
noncomputable section
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (R:OriginalRealCompactTest→Bool→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (read:∀ f p w,R f p w=(Z.fields.smear (p,w) f.val).act)
  (hTag:∀ i,Z.fields.parity i=i.1)
  (π:Bool→Module.End ℂ W)
  (hSum:∀ w,π false w+π true w=w)
  (hProj:∀ f p t w,R f t (π p w)=if p=t then R f t w else 0)
  (detect:∀ w:W,(∀ f t,R f t w=0)→w=0)
  (q bar:Fin 2→Module.End ℂ W)
  (hq:∀ i p w,K.qLabel i (p,w)=(!p,q i w))
  (hb:∀ i p w,K.barLabel i (p,w)=(!p,bar i w))
local notation "P" => actualTaggedCommonMap π
local notation "Raw" => actualFreeRawPointMultiplet Z.fields K A
local notation "E" => actualTaggedCommonEquiv Z K A R read hTag π hSum hProj detect
local notation "F" => actualFaithfulPointMultiplet Z.fields K A
include read hTag hProj detect hSum hq hb in
theorem actualTaggedCommonEquiv_deriv (i j:Fin 2) (v:ActualFaithfulFieldSpace Z.fields K A):
    E ((F).deriv i j v)=actualCommonClassDeriv q bar i j (E v):=by
  apply (Raw).commonEquiv_deriv P (actualTaggedCommonKernel Z K A R read hTag π hProj detect)
    (actualTaggedCommonMap_surjective π hSum) (actualCommonClassDeriv q bar) _
  intro i' j' w
  apply (Raw).commonRead_deriv P R (actualTaggedCommonMap_read Z R read hTag π hProj) detect
  intro f t k l a
  exact (actualCommonClassDeriv_read Z.fields K R read hTag q bar hq hb f t k l a).symm
#print axioms XuGap.actualTaggedCommonEquiv_deriv
end XuGap

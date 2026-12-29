import XuGap.ActualTaggedCommonEquiv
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
include read hTag hProj detect hSum hq in
theorem actualTaggedCommonEquiv_Q (i:Fin 2) (v:ActualFaithfulFieldSpace Z.fields K A):
    E ((F).Q i v)=(descentPhase • q i) (E v):=by
  apply (Raw).commonEquiv_Q P (actualTaggedCommonKernel Z K A R read hTag π hProj detect)
    (actualTaggedCommonMap_surjective π hSum) (fun i=>descentPhase • q i) _
  intro j w
  apply (Raw).commonRead_Q P R (actualTaggedCommonMap_read Z R read hTag π hProj) detect
  intro f t k a
  have h:=actualCommonClassQ_read Z.fields K R read hTag q hq f (!t) k a
  simpa only [Bool.not_not,LinearMap.smul_apply,map_smul] using h.symm
include read hTag hProj detect hSum hb in
theorem actualTaggedCommonEquiv_bar (i:Fin 2) (v:ActualFaithfulFieldSpace Z.fields K A):
    E ((F).bar i v)=(descentPhase • bar i) (E v):=by
  apply (Raw).commonEquiv_bar P (actualTaggedCommonKernel Z K A R read hTag π hProj detect)
    (actualTaggedCommonMap_surjective π hSum) (fun i=>descentPhase • bar i) _
  intro j w
  apply (Raw).commonRead_bar P R (actualTaggedCommonMap_read Z R read hTag π hProj) detect
  intro f t k a
  have h:=actualCommonClassBar_read Z.fields K R read hTag bar hb f (!t) k a
  simpa only [Bool.not_not,LinearMap.smul_apply,map_smul] using h.symm
include read hTag hProj detect hSum in
theorem actualTaggedCommonEquiv_J (J:Fin 2→Fin 2→W)
    (hJ:∀ i j,A.J i j=Finsupp.single (false,J i j) 1)
    (hEven:∀ i j,π false (J i j)=J i j) (i j:Fin 2):E ((F).J i j)=J i j:=by
  change E ((Raw).null.mkQ (A.J i j))=J i j
  rw [hJ,actualTaggedCommonEquiv_single,hEven]
#print axioms XuGap.actualTaggedCommonEquiv_Q
#print axioms XuGap.actualTaggedCommonEquiv_bar
#print axioms XuGap.actualTaggedCommonEquiv_J
end XuGap

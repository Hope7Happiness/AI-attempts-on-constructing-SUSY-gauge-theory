import XuGap.ActualFaithfulChart
import XuGap.ActualCommonClassDerivative
import XuGap.NativeActualCommonFieldEquiv947
import XuGap.NativeActualCommonLabelRead947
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
def actualTaggedCommonMap : ((Bool×W)→₀ ℂ)→ₗ[ℂ]W:=
  actualCommonLabelMap (fun i=>π i.1 i.2)
include hSum in
theorem actualTaggedCommonMap_surjective : Function.Surjective (actualTaggedCommonMap π):=by
  intro w
  refine ⟨Finsupp.single (false,w) 1+Finsupp.single (true,w) 1,?_⟩
  simp only [actualTaggedCommonMap,actualCommonLabelMap,map_add,Finsupp.linearCombination_single,one_smul]
  exact hSum w
include read hTag hProj in
theorem actualTaggedCommonMap_read (f:OriginalRealCompactTest) (p:Bool) (v:(Bool×W)→₀ ℂ):
    R f p (actualTaggedCommonMap π v)=actualFreePointSmear Z.fields f p v:=by
  apply actualCommonLabelMap_read
  intro i
  simp only [actualFreePointSmear,Finsupp.linearCombination_single,one_smul,hTag,hProj]
  split
  next hi => have h:(p,i.2)=i:=Prod.ext hi.symm rfl
             rw [read,h]
  next => rfl
local notation "P" => actualTaggedCommonMap π
local notation "Raw" => actualFreeRawPointMultiplet Z.fields K A
include read hTag hProj detect in
theorem actualTaggedCommonKernel : (Raw).null=LinearMap.ker P :=
  (Raw).commonKernel P R (actualTaggedCommonMap_read Z R read hTag π hProj) detect
include read hTag hProj detect hSum in
def actualTaggedCommonEquiv : ActualFaithfulFieldSpace Z.fields K A≃ₗ[ℂ]W :=
  (Raw).commonEquiv P (actualTaggedCommonKernel Z K A R read hTag π hProj detect)
    (actualTaggedCommonMap_surjective π hSum)
local notation "E" => actualTaggedCommonEquiv Z K A R read hTag π hSum hProj detect
include read hTag hProj detect hSum in
theorem actualTaggedCommonEquiv_smear (f:OriginalRealCompactTest) (p:Bool) (v:ActualFaithfulFieldSpace Z.fields K A):
    (actualFaithfulPointMultiplet Z.fields K A).smear f p v=
      (Z.fields.smear (p,E v) f.val).act:=by
  rw [←read]
  exact ((Raw).commonEquiv_smear P (actualTaggedCommonKernel Z K A R read hTag π hProj detect)
    (actualTaggedCommonMap_surjective π hSum) R (actualTaggedCommonMap_read Z R read hTag π hProj) f p v).symm
include read hTag hProj detect hSum in
theorem actualTaggedCommonEquiv_single (p:Bool) (w:W):
    E ((Raw).null.mkQ (Finsupp.single (p,w) 1))=π p w:=by
  rw [actualTaggedCommonEquiv,(Raw).commonEquiv_mk]
  simp [actualTaggedCommonMap,actualCommonLabelMap]
#print axioms XuGap.actualTaggedCommonMap_surjective
#print axioms XuGap.actualTaggedCommonMap_read
#print axioms XuGap.actualTaggedCommonKernel
#print axioms XuGap.actualTaggedCommonEquiv
#print axioms XuGap.actualTaggedCommonEquiv_smear
#print axioms XuGap.actualTaggedCommonEquiv_single
end XuGap

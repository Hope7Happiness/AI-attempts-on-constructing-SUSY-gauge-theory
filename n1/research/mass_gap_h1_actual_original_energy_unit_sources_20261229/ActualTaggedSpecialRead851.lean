import XuGap.ActualFaithfulSpecialTensor851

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
local notation "E" => actualTaggedCommonEquiv Z K A reader read hTag π hSum hProj detect
local notation "C" => actualFaithfulChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag reader read)
variable (a:L→*Module.End ℂ W) {B:SpinKinematics Z.action}
  (R:PointLorentz C B)
  (hAct:∀ g v,E (R.act g v)=a g (E v))
  (b:SpinSlots 1 (4+1)→ₗ[ℂ] W)
  (bref:W)
  (hAnchor:A.Bstar=Finsupp.single (false,bref) 1)
  (href:b (dottedMonomial 4 (spinUnit 0))=bref)
  (hEven:∀ x,π false (b x)=b x)
  (hTurn:∀ g d,a g (b (dottedMonomial 4 d))=b (dottedMonomial 4 (dottedMap (B.matrix g) d)))

include hAnchor href hEven in
omit [MeasurableSpace L] in
theorem actualTaggedSpecialAnchor :
    E (actualFaithfulPointMultiplet Z.fields K A).Bstar=b (dottedMonomial 4 (spinUnit 0)) := by
  change E ((actualFreeRawPointMultiplet Z.fields K A).null.mkQ A.Bstar)=_
  calc
    _ = E ((actualFreeRawPointMultiplet Z.fields K A).null.mkQ (Finsupp.single (false,bref) 1)) :=
      congrArg (fun x => E ((actualFreeRawPointMultiplet Z.fields K A).null.mkQ x)) hAnchor
    _ = π false bref := actualTaggedCommonEquiv_single Z K A reader read hTag π hSum hProj detect false bref
    _ = π false (b (dottedMonomial 4 (spinUnit 0))) := congrArg (π false) href.symm
    _ = b (dottedMonomial 4 (spinUnit 0)) := hEven _

include hEven in
omit [MeasurableSpace L] in
theorem actualTaggedSpecialEven (x:SpinSlots 1 (4+1)) (f:OriginalRealCompactTest) :
    (actualFaithfulPointMultiplet Z.fields K A).smear f true ((E).symm (b x))=0 := by
  calc
    _ = reader f true (b x) := by
      have hs := actualTaggedCommonEquiv_smear Z K A reader read hTag π hSum hProj detect f true ((E).symm (b x))
      exact hs.trans ((congrArg (fun w => (Z.fields.smear (true,w) f.val).act)
        ((E).apply_symm_apply (b x))).trans (read f true (b x)).symm)
    _ = reader f true (π false (b x)) := congrArg (reader f true) (hEven x).symm
    _ = 0 := by simpa only [Bool.false_eq_true,if_false] using hProj f false true (b x)

#print axioms XuGap.actualTaggedSpecialAnchor
#print axioms XuGap.actualTaggedSpecialEven
end XuGap

import XuGap.ActualTaggedJointTensorLaw851
import XuGap.ActualTaggedSpecialRead851
import XuGap.OriginalCollisionWindow851

noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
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

local notation "L0" => ActualFreeLabelClosure.fromTagged Z.fields hTag reader read
local notation "V0" => ActualFaithfulFieldSpace Z.fields K A
local notation "F0" => actualFaithfulPointMultiplet Z.fields K A
local notation "hAct" => actualTaggedPointLorentz_read Z K A reader read hTag π hSum hProj detect
    a hMix B q bar J hq hb hJ hEven hAxial hLeft hRight

variable (T0:TensorBasis W)

variable (b:SpinSlots 1 (4+1)→ₗ[ℂ] W)
  (bref:W)
  (hAnchor:A.Bstar=Finsupp.single (false,bref) 1)
  (href:b (dottedMonomial 4 (spinUnit 0))=bref)
  (hBEven:∀ x,π false (b x)=b x)
  (hTurnB:∀ g d,a g (b (dottedMonomial 4 d))=b (dottedMonomial 4 (dottedMap (B.matrix g) d)))
local notation "Y0" => actualFaithfulSpecialTensor Z K A L0 E a R hAct b
  (actualTaggedSpecialAnchor Z K A reader read hTag π hSum hProj detect b bref hAnchor href hBEven)
  (actualTaggedSpecialEven Z K A reader read hTag π hSum hProj detect b hBEven) hTurnB


variable (B0:ActualFreeScalarAnchors Z A)
/-- The exact same tagged chart contains the full original collision roster
and arbitrary finite output labels in a common tensor-copy complete window. -/

theorem actualTaggedJointCollisionWindow (extra:Finset V0) :
    ∃ m,∃ W0:TensorWindow (actualFaithfulTensorBasis E T0) m,
      CollisionSpace Y0 (actualFaithfulScalar Z K A B0) (LinearMap.range W0.restore) ∧
      ∀ v∈extra,v∈LinearMap.range W0.restore :=
  originalCollisionWindow (actualFaithfulTensorBasis E T0) Y0 (actualFaithfulScalar Z K A B0) extra
#print axioms XuGap.actualTaggedJointCollisionWindow
end XuGap

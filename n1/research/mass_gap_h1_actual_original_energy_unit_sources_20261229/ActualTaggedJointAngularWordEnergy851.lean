import XuGap.ActualTaggedJointTensorLaw851
import XuGap.ActualTaggedSpecialRead851
import XuGap.ActualTaggedSharedAngularWordEnergy851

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

variable (Γ:Module.End ℂ W) (hΓ:Γ*Γ=1)
  (Rall:OriginalRealCompactTest→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (hReader:∀ f p,reader f p=actualCommonTaggedRead Γ Rall f p)
  (hEvenLorentz:∀ g w,a g (Γ w)=Γ (a g w))
local notation "P0" => actualCommonPointParity Z K A L0 E Γ hΓ Rall
    (actualTaggedJointParity_read Z K A reader read hTag π hSum hProj detect Γ Rall hReader)
    B R a hAct hEvenLorentz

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

variable (B0:ActualFreeScalarAnchors Z A) (s:W)
  (hs:B0.scalar=Finsupp.single (false,s) 1) (hse:π false s=s)
  (hInv:∀ g,a g s=s)
  (cap:CapLift Z.action)
/-- Literal one-chart partial application: the angular and energy theorems
read one canonical coordinate array, with R/Y/parity from this same tagged chart.
The collision window has the transported actual tensor basis. -/
def actualTaggedJointAngularWordEnergy {T:Type} :=
  fun support one two detects smooth hOne hTwo hPos {q₀ d k m:ℕ} =>
    actualTagged_sharedOriginalAngularWordEnergy Z K A reader read hTag π hSum hProj detect
      B0 s hs hse a
      (fun g p w=>by rw [hMix]; exact actualTaggedOriginalMix_sum a g p w)
      (fun g p w j hj=>by rw [hMix] at hj; exact actualTaggedOriginalMix_parity a g p w j hj)
      hInv (T:=T) (inferInstance : MeasurableSpace L) B R Y0 P0 cap support one two detects smooth hOne hTwo hPos
      (tb:=actualFaithfulTensorBasis E T0) (q:=q₀) (d:=d) (k:=k) (m:=m)

#print axioms XuGap.actualTaggedJointAngularWordEnergy
end XuGap

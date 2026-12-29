import XuGap.ActualTaggedJointAngularWordEnergy851
import XuGap.ActualOriginalCompactDerivative944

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


variable (Γ:Module.End ℂ W) (hΓ:Γ*Γ=1)
  (Rall:OriginalRealCompactTest→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (hReader:∀ f p,reader f p=actualCommonTaggedRead Γ Rall f p)
  (hEvenLorentz:∀ g w,a g (Γ w)=Γ (a g w))
variable (T0:TensorBasis W)

variable (b:SpinSlots 1 (4+1)→ₗ[ℂ] W)
  (bref:W)
  (hAnchor:A.Bstar=Finsupp.single (false,bref) 1)
  (href:b (dottedMonomial 4 (spinUnit 0))=bref)
  (hBEven:∀ x,π false (b x)=b x)
  (hTurnB:∀ g d,a g (b (dottedMonomial 4 d))=b (dottedMonomial 4 (dottedMap (B.matrix g) d)))
variable (B0:ActualFreeScalarAnchors Z A) (s:W)
  (hs:B0.scalar=Finsupp.single (false,s) 1) (hse:π false s=s)
  (hInv:∀ g,a g s=s)
  (cap:CapLift Z.action)

/-- Specialize to the original Schwartz spectator profiles with their literal
topological supports. Derivative and rotation preserve these same profiles. -/
def actualTaggedJointCompactAngularWordEnergy :=
  fun one two detects smooth hOne hTwo hPos {q₀ d k m:ℕ} =>
    actualTaggedJointAngularWordEnergy Z K A reader read hTag π hSum hProj detect
      a hMix B q bar J hq hb hJ hEven hAxial hLeft hRight Γ hΓ Rall hReader hEvenLorentz
      T0 b bref hAnchor href hBEven hTurnB B0 s hs hse hInv cap
      NativeOriginalSpectatorSupports947.actualProfileSupport one two detects smooth hOne hTwo hPos
      (q₀:=q₀) (d:=d) (k:=k) (m:=m)
#print axioms XuGap.actualTaggedJointCompactAngularWordEnergy
end XuGap

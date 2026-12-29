import XuGap.OriginalSharedAngularWordEnergy851Core
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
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
  (B₀:ActualFreeScalarAnchors Z A) (s:W)
  (hs:B₀.scalar=Finsupp.single (false,s) 1) (hse:π false s=s)
  (a:L→*Module.End ℂ W)
  (hMix:∀ g p w,(Z.mix g (p,w)).sum (fun j c=>c • j.2)=a g w)
  (hParity:∀ g p w j,j∈(Z.mix g (p,w)).support→j.1=p)
  (hInvariant:∀ g,a g s=s)

local notation "Vₐ" => ActualFaithfulFieldSpace Z.fields K A
local notation "Fₐ" => actualFaithfulPointMultiplet Z.fields K A
local notation "Lₐ" => ActualFreeLabelClosure.fromTagged Z.fields hTag reader read
local notation "Cₐ" => actualFaithfulChart Z K A Lₐ
/-- Both actual angular finite part and physical full radial unit words
use the same original tagged chart, scalar, finite coefficient array,
and true exterior support. -/
def actualTagged_sharedOriginalAngularWordEnergy {T:Type} :=
  @originalShared_angularWordEnergy
    Vₐ OriginalRealCompactTest H L (Bool×W) T _ _ _ _ _ _ _ S Z Fₐ
    (C := actualFaithfulChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag reader read))
    (s := actualFaithfulScalar Z K A B₀) (l := actualFaithfulOne Z K A B₀)
    (src := actualTaggedScalarSource Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag reader read)
      reader read hTag π hSum hProj detect B₀ s hs hse a hMix hParity hInvariant)

#print axioms XuGap.actualTagged_sharedOriginalAngularWordEnergy
end XuGap

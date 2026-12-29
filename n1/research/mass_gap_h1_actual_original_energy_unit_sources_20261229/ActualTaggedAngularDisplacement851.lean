import XuGap.OriginalAngularCartesian851Core
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
set_option maxHeartbeats 1000000

variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] [MeasurableSpace L]
  {S:JointSpectrum H} (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (R:OriginalRealCompactTest→Bool→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (read:∀ f p w,R f p w=(Z.fields.smear (p,w) f.val).act)
  (hTag:∀ i,Z.fields.parity i=i.1)
  (π:Bool→Module.End ℂ W)
  (hSum:∀ w,π false w+π true w=w)
  (hProj:∀ f p t w,R f t (π p w)=if p=t then R f t w else 0)
  (detect:∀ w:W,(∀ f t,R f t w=0)→w=0)
  (B₀:ActualFreeScalarAnchors Z A) (s:W)
  (hs:B₀.scalar=Finsupp.single (false,s) 1) (hse:π false s=s)
  (a:L→*Module.End ℂ W)
  (hMix:∀ g p w,(Z.mix g (p,w)).sum (fun j c=>c • j.2)=a g w)
  (hParity:∀ g p w j,j∈(Z.mix g (p,w)).support→j.1=p)
  (hInvariant:∀ g,a g s=s)

local notation "Vₐ" => ActualFaithfulFieldSpace Z.fields K A
local notation "Fₐ" => actualFaithfulPointMultiplet Z.fields K A
local notation "Lₐ" => ActualFreeLabelClosure.fromTagged Z.fields hTag R read
local notation "Cₐ" => actualFaithfulChart Z K A Lₐ
/-- Literal original tagged specialization, with proof inputs inherited
from the abstract theorem before the large faithful quotient elaborates. -/
def actualTagged_angularDisplacementFromRaw :=
  @originalAngular_cartesianFromRaw
    Vₐ OriginalRealCompactTest H L (Bool×W) _ _ _ _ _ _ _ S Z Fₐ
    (C := actualFaithfulChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read))
    (s := actualFaithfulScalar Z K A B₀) (l := actualFaithfulOne Z K A B₀)
    (actualTaggedScalarSource Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read)
      R read hTag π hSum hProj detect B₀ s hs hse a hMix hParity hInvariant)

#print axioms XuGap.actualTagged_angularDisplacementFromRaw
end XuGap

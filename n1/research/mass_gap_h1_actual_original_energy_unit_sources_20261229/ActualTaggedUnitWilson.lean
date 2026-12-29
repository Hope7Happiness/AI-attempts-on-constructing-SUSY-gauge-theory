import XuGap.ActualTaggedScalarSource
import XuGap.ActualFaithfulUnitWilson

/-! The exact same tagged original chart as the A2 normalized chart.
The scalar source is supplied by the literal original common Lorentz mix,
not an independent invariant-field choice. -/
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
  (B:ActualFreeScalarAnchors Z A) (s:W)
  (hs:B.scalar=Finsupp.single (false,s) 1) (hse:π false s=s)
  (a:L→*Module.End ℂ W)
  (hMix:∀ g p w,(Z.mix g (p,w)).sum (fun j c=>c • j.2)=a g w)
  (hParity:∀ g p w j,j∈(Z.mix g (p,w)).support→j.1=p)
  (hInvariant:∀ g,a g s=s)

def actualTagged_unitWilson_distinct_orders
    {x : Spatial} {u z : WeylPair} {d b : ActualFaithfulFieldSpace Z.fields K A} :=
  @unitWilson_distinct_orders
    (ActualFaithfulFieldSpace Z.fields K A) OriginalRealCompactTest
    _ _ H _ _ _ L (Bool×W) _ _ S Z (actualFaithfulPointMultiplet Z.fields K A)
    (C := actualFaithfulChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read))
    (x := x) (u := u) (z := z) (d := d) (b := b)
    (s := actualFaithfulScalar Z K A B) (l := actualFaithfulOne Z K A B)
    (src := actualTaggedScalarSource Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read)
       R read hTag π hSum hProj detect B s hs hse a hMix hParity hInvariant)

#print axioms XuGap.actualTagged_unitWilson_distinct_orders
end XuGap

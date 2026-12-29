import XuGap.ActualNormalizedChart
import XuGap.ActualCommonFieldDagger
import XuGap.ActualTaggedCommonEquivDerivative
noncomputable section
open MeasureTheory
open scoped ComplexConjugate InnerProductSpace
namespace XuGap.NativeSchwartz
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
  (J:Fin 2→Fin 2→W)
  (hJ:∀ i j,A.J i j=Finsupp.single (false,J i j) 1)
  (hJE:∀ i j,π false (J i j)=J i j)
  (U:SpinStress W)
  (M:W→ₛₗ[starRingEnd ℂ]W)
  (hConj:∀ p w,Z.fields.conjugate (p,w)=(p,M w))

include read hTag hSum hProj detect hq hb hJ hJE hConj in
/-- Full conditional A2 chart at the literal calibrated lower Pauli
phase κ=2, on the same selected abstract continuum sector. Actual
original common class registration and measured stress/Ward inputs
remain explicit, but there is no independent choice of dagger, weak
stress, Q/bar/derivative or translated test map. -/
theorem actualTaggedCommonNormalizedChart
    (hBlock:ActualCommonFullStressBlocks (fun i=>descentPhase • q i) (fun i=>descentPhase • bar i) (actualCommonClassDeriv q bar) J U (κ:=2))
    (hWard:ActualOriginalStressWard (Z:=Z) (fun j=>(false,upperStress U j 0))):
    ActualNormalizedChart (actualFaithfulChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read)) 2 (actualCommonPullDagger Z K A (actualTaggedCommonEquiv Z K A R read hTag π hSum hProj detect) M):=by
  have hRead:=actualTaggedCommonEquiv_smear Z K A R read hTag π hSum hProj detect
  have hDagger:=actualCommonFieldDagger Z K A (actualTaggedCommonEquiv Z K A R read hTag π hSum hProj detect) M hRead hConj
  have hEq:=actualCommonFullStress_identify Z K A (actualTaggedCommonEquiv Z K A R read hTag π hSum hProj detect) (fun i=>descentPhase • q i) (fun i=>descentPhase • bar i) (actualCommonClassDeriv q bar) J
    (actualTaggedCommonEquiv_Q Z K A R read hTag π hSum hProj detect q hq)
    (actualTaggedCommonEquiv_bar Z K A R read hTag π hSum hProj detect bar hb)
    (actualTaggedCommonEquiv_deriv Z K A R read hTag π hSum hProj detect q bar hq hb)
    (actualTaggedCommonEquiv_J Z K A R read hTag π hSum hProj detect J hJ hJE)
    U (by norm_num:(2:ℝ)≠0) hBlock
  have hNorm:=actualFZStress_originalNormalization Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read) (actualTaggedCommonEquiv Z K A R read hTag π hSum hProj detect) hRead U hEq hWard
  exact actualFaithfulNormalizedChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read) (by norm_num) hDagger hNorm

#print axioms XuGap.NativeSchwartz.actualTaggedCommonNormalizedChart
end XuGap.NativeSchwartz

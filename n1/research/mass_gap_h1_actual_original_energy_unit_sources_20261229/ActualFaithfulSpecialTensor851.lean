import XuGap.SpecialTensor
import XuGap.ActualTaggedCommonEquivWard
import XuGap.ActualFaithfulScalarSource

/-! Transport the original full dotted quartic tensor (not merely one
component) through the same faithful common field chart. The reference
component is the actual original Bstar label in the FZ curl. -/
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] [MeasurableSpace L]
  {S:JointSpectrum H} (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)
  (e:ActualFaithfulFieldSpace Z.fields K A≃ₗ[ℂ]W)
  (a:L→*Module.End ℂ W)
  {B:SpinKinematics Z.action}
  (R:PointLorentz (actualFaithfulChart Z K A L₀) B)
  (hAct:∀ g v,e (R.act g v)=a g (e v))
  (b:SpinSlots 1 (4+1)→ₗ[ℂ] W)
  (hAnchor:e (actualFaithfulPointMultiplet Z.fields K A).Bstar=b (dottedMonomial 4 (spinUnit 0)))
  (hEven:∀ x f,(actualFaithfulPointMultiplet Z.fields K A).smear f true (e.symm (b x))=0)
  (hTurn:∀ g d,a g (b (dottedMonomial 4 d))=b (dottedMonomial 4 (dottedMap (B.matrix g) d)))

def actualFaithfulSpecialTensor : SpecialTensor R where
  table := e.symm.toLinearMap.comp b
  anchor := by
    apply e.injective
    simp [hAnchor]
  even x := by
    apply MultipletChart.parity_iff.mpr
    refine ⟨fun f=>hEven x f,Or.inl ?_⟩
    exact L₀.parity _ _
  rotate g d := by
    apply e.injective
    rw [hAct]
    simp only [LinearMap.comp_apply,LinearEquiv.coe_coe,LinearEquiv.apply_symm_apply,hTurn]

#print axioms XuGap.actualFaithfulSpecialTensor
end XuGap

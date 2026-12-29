import XuGap.ActualFaithfulLabelPoint
import XuGap.DetectParity
import XuGap.FieldNames
noncomputable section
open scoped ComplexConjugate SchwartzMap
namespace XuGap
variable {H ι L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [Group L] [TopologicalSpace L] {S:JointSpectrum H} (Z:ContinuumSector S L ι)
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)
theorem actualFaithfulChart_allTests:(actualFaithfulChart Z K A L₀).allTests:=by
  intro t
  refine ⟨t.val,t.property.1,t.property.2,?_⟩
  change (actualChartTest t.val).1=t
  apply Subtype.ext
  rw [(actualChartTest_eq t.val t.property.1).1]
  have h:=actualChartRealImag_eq t.val
  rw [actualChartImag_zero t.val t.property.2,smul_zero,add_zero] at h
  exact h
theorem actualFaithfulChart_exhausts:(actualFaithfulChart Z K A L₀).exhausts:=by
  intro i
  exact ⟨actualFaithfulLabel Z K A i,actualFaithfulLabel_compact Z K A L₀ i⟩
#print axioms XuGap.actualFaithfulChart_allTests
#print axioms XuGap.actualFaithfulChart_exhausts
end XuGap

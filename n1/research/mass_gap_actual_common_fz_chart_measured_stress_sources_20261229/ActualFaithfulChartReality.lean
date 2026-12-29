import XuGap.ActualFaithfulChart
import XuGap.TestReality
noncomputable section
open MeasureTheory
open scoped SchwartzMap InnerProductSpace ComplexConjugate
namespace XuGap
variable {H ι L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [Group L] [TopologicalSpace L] {S:JointSpectrum H} (Z:ContinuumSector S L ι)
variable (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)
theorem actualFaithfulChart_realTests:(actualFaithfulChart Z K A L₀).realTests:=by
  intro f hf hr p v
  change (actualFaithfulPointMultiplet Z.fields K A).smear (actualChartTest f).2 p v=0
  let w:=actualFaithfulRep Z K A v
  have he:(actualFreeRawPointMultiplet Z.fields K A).null.mkQ w=v:=actualFaithfulRep_mk Z K A v
  rw [actualChartTest_imagZero f hf hr,←he,actualFaithfulPointSmear_mk,L₀.read]
  exact actualPhysicalCompactSmear_zero Z (L₀.label p w)
#print axioms XuGap.actualFaithfulChart_realTests
end XuGap

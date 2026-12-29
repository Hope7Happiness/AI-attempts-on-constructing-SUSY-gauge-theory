import XuGap.MomentumMesh
import Mathlib.MeasureTheory.Measure.CharacteristicFunction
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace RealInnerProductSpace
namespace XuGap

theorem actualJointMeasure_splitVector (p:FourMomentum):splitPosition (jointVector p)=p:=by
  apply Prod.ext
  · rfl
  · ext j
    rfl

theorem actualJointChar_phase (p:FourMomentum) (x:Momentum):
    Complex.exp ((↑(⟪jointVector p,x⟫_ℝ):ℂ)*Complex.I)=
      translationWave (splitPosition x) p:=by
  rw [real_inner_comm,jointVector_pair]
  simp only [translationWave,timePhase,mul_one]

theorem actualJointMeasure_char (μ:Measure FourMomentum) (x:Momentum):
    charFun (μ.map jointVector) x=∫ p,translationWave (splitPosition x) p ∂μ:=by
  have hc : Continuous (fun y:Momentum=>Complex.exp ((↑(⟪y,x⟫_ℝ):ℂ)*Complex.I)) :=
    Complex.continuous_exp.comp ((Complex.continuous_ofReal.comp
      (continuous_id.inner continuous_const)).mul continuous_const)
  rw [charFun_apply,integral_map jointVector.continuous.measurable.aemeasurable
    hc.measurable.aestronglyMeasurable]
  apply integral_congr_ae
  exact Eventually.of_forall fun p=>actualJointChar_phase p x

theorem actualJointMeasure_mapSplit (μ:Measure FourMomentum):
    (μ.map jointVector).map splitPosition=μ:=by
  rw [Measure.map_map splitPosition_continuous.measurable jointVector.continuous.measurable,
    show splitPosition ∘ jointVector=id from funext actualJointMeasure_splitVector,Measure.map_id]

/-- Equality on the actual translation characters determines the whole
finite joint vector measure, using the genuine Euclidean coordinates. -/
theorem actualJointMeasure_ext (μ ν:Measure FourMomentum)
    [IsFiniteMeasure μ] [IsFiniteMeasure ν]
    (h:∀ x:Momentum,
      (∫ p,translationWave (splitPosition x) p ∂μ)=
      ∫ p,translationWave (splitPosition x) p ∂ν):μ=ν:=by
  have he:μ.map jointVector=ν.map jointVector:=by
    apply Measure.ext_of_charFun
    funext x
    rw [actualJointMeasure_char,actualJointMeasure_char,h x]
  have hm:=congrArg (fun m:Measure Momentum=>m.map splitPosition) he
  change (μ.map jointVector).map splitPosition=(ν.map jointVector).map splitPosition at hm
  rw [actualJointMeasure_mapSplit,actualJointMeasure_mapSplit] at hm
  exact hm

#print axioms XuGap.actualJointMeasure_splitVector
#print axioms XuGap.actualJointChar_phase
#print axioms XuGap.actualJointMeasure_char
#print axioms XuGap.actualJointMeasure_mapSplit
#print axioms XuGap.actualJointMeasure_ext
end XuGap

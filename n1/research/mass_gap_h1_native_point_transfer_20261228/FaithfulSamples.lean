import D4Bridge.ChartNames
import XuGap.ActualFaithfulLabelPoint

/-! Evaluate the original physical label in the faithful chart on the whole smooth domain, including the otherwise unused parity component. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}

variable (Z : ContinuumSector J Λ ι) (K : ActualOperators8Labels Z.fields)
    (A : ActualFreeFZAnchors Z.fields) (L : ActualFreeLabelClosure Z.fields)
local notation "CT" => actualFaithfulChart Z K A L
local notation "FT" => actualFaithfulPointMultiplet Z.fields K A
local notation "VT" => ActualFaithfulFieldSpace Z.fields K A

theorem faithful_sample (i : ι) (a b : J.resolution.smooth) :
    (CT).point (actualFaithfulLabel Z K A i) a b = (Z.fields.form i).read 0 a b := by
  apply point_of_sum
  intro f hf
  have hz : (CT).readTest (!Z.fields.parity i) f (actualFaithfulLabel Z K A i) = 0 := by
    have h (t : OriginalRealCompactTest) :
        (FT).smear t (!Z.fields.parity i) (actualFaithfulLabel Z K A i) = 0 := by
      rw [actualFaithfulLabel_real]
      cases Z.fields.parity i <;> simp
    rw [MultipletChart.readTest,LinearMap.add_apply,LinearMap.smul_apply,h,h,smul_zero,add_zero]
  rw [← actualFaithfulLabel_compact Z K A L i f hf]
  cases he : Z.fields.parity i <;> rw [he] at hz
  · rw [show (CT).readTest true f (actualFaithfulLabel Z K A i) = 0 from hz,add_zero]
  rw [show (CT).readTest false f (actualFaithfulLabel Z K A i) = 0 from hz,zero_add]

theorem faithful_cover : pointLabels (actualFaithfulChart Z K A L) :=
  fun i => ⟨actualFaithfulLabel Z K A i,faithful_sample Z K A L i⟩

#print axioms XuGap.NativeSchwartz.faithful_sample
#print axioms XuGap.NativeSchwartz.faithful_cover
end XuGap.NativeSchwartz

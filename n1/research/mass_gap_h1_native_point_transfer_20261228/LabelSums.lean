import D4Bridge.FaithfulSamples
import XuGap.PointEvaluation

/-! Evaluate a finitely supported physical source against any two original smooth vectors before taking the faithful quotient. -/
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

def labelValue (Z : ContinuumSector J Λ ι) (a b : J.resolution.smooth) :
    (ι →₀ ℂ) →ₗ[ℂ] ℂ :=
  Finsupp.linearCombination ℂ fun i => (Z.fields.form i).read 0 a b

theorem faithful_combination (a b : J.resolution.smooth) :
    (CT).formAt a b ∘ₗ (actualFreeRawPointMultiplet Z.fields K A).null.mkQ =
      labelValue Z a b := by
  ext i
  simp only [LinearMap.comp_apply,Finsupp.lsingle_apply,labelValue,Finsupp.linearCombination_single,one_smul]
  exact faithful_sample Z K A L i a b

theorem faithful_row (v : ι →₀ ℂ) (a b : J.resolution.smooth) :
    (CT).point ((actualFreeRawPointMultiplet Z.fields K A).null.mkQ v) a b =
      labelValue Z a b v :=
  DFunLike.congr_fun (faithful_combination Z K A L a b) v

#print axioms XuGap.NativeSchwartz.labelValue
#print axioms XuGap.NativeSchwartz.faithful_combination
#print axioms XuGap.NativeSchwartz.faithful_row
end XuGap.NativeSchwartz

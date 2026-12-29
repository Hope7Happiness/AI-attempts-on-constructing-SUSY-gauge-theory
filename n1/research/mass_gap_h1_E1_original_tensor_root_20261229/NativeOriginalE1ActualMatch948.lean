import XuGap.ActualTaggedChartRepresents
import XuGap.ActualCommonFieldDagger
import D4Bridge.EvenStress
import D4Bridge.CurrentReality
import XuGap.RawStress

/-! Exact actual selected label of the real relative stress/axial
tensor, with physical FZ normalization +2. No auxiliary test label. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 2200000
variable {H W L : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] [AddCommGroup W] [Module ℂ W] [Group L]
  [TopologicalSpace L] {S : JointSpectrum H}
  (Z : ContinuumSector S L (Bool×W))
  (K : ActualOperators8Labels Z.fields) (A : ActualFreeFZAnchors Z.fields)
  (L₀ : ActualFreeLabelClosure Z.fields)
  (e : ActualFaithfulFieldSpace Z.fields K A≃ₗ[ℂ]W)
  (hRead : ∀ f p v,(actualFaithfulPointMultiplet Z.fields K A).smear f p v =
    (Z.fields.smear (p,e v) f.val).act)
  (M : W →ₛₗ[starRingEnd ℂ] W)
  (hConj : ∀ p w,Z.fields.conjugate (p,w)=(p,M w))
local notation "F" => actualFaithfulPointMultiplet Z.fields K A
local notation "C" => actualFaithfulChart Z K A L₀
local notation "U" => fzStress F 2
local notation "D" => actualCommonPullDagger Z K A e M

def nativeE1TensorField (p : TripleIndex) :=
  stressReading F 2 Complex.I p

def nativeE1TensorLabel (p : TripleIndex) : Bool×W :=
  (false,e (nativeE1TensorField Z K A p))

include hRead in
theorem nativeE1TensorLabel_match (p : TripleIndex) :
    (C).represents (nativeE1TensorLabel Z K A e p) (nativeE1TensorField Z K A p) :=
  actualTaggedChart_evenRepresents Z K A L₀ e hRead _
    (stress_even F 2 Complex.I p)

#print axioms XuGap.NativeSchwartz.nativeE1TensorLabel_match
end XuGap.NativeSchwartz

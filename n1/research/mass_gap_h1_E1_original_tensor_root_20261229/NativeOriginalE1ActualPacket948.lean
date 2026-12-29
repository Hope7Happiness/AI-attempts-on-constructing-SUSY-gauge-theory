import XuGap.NativeOriginalE1ActualMatch948
import XuGap.NativeOriginalE1RelativePhase948
import XuGap.NativeOriginalE1Packet948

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
local notation "D" => actualCommonPullDagger Z K A e M
include hRead hConj in
theorem nativeE1ActualLabel_real (p : TripleIndex) :
    Z.fields.conjugate (nativeE1TensorLabel Z K A e p) = nativeE1TensorLabel Z K A e p := by
  have h := actualCommonFieldDagger Z K A e M hRead hConj
  have hd : D (nativeE1TensorField Z K A p) = nativeE1TensorField Z K A p :=
    nativeE1_fieldReal h p
  unfold nativeE1TensorLabel
  rw [hConj,←actualCommonPullDagger_read Z K A e M,hd]

/-- Exact actual selected packet. The root component theorem consumes
this packet at exactly the original C, label and B3 root. -/
def nativeE1ActualPacket : NativeE1SourcePacket C (nativeE1TensorLabel Z K A e) where
  dagger := D
  law := actualCommonFieldDagger Z K A e M hRead hConj
  test := nativeE1TensorLabel_match Z K A L₀ e hRead
  real := nativeE1ActualLabel_real Z K A e hRead M hConj

#print axioms XuGap.NativeSchwartz.nativeE1ActualPacket
#print axioms XuGap.NativeSchwartz.nativeE1ActualLabel_real
end XuGap.NativeSchwartz

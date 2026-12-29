import XuGap.NativeOriginalE1ActualMatch948
import XuGap.NativeOriginalE1RelativePhase948
import XuGap.NativeOriginalE4SourcePacket948
import XuGap.NativeOriginalE1ActualPacket948
import XuGap.NativeOriginalE4ActualWard948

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
variable (hParity : ∀ i,Z.fields.parity i=i.1)

/-- Actual original terminal packet, same tagged field chart, exact
native E1 packet and derived compact Ward support. -/
def nativeE4ActualSourcePacket : NativeE4SourcePacket C (nativeE1TensorLabel Z K A e) where
  E1 := nativeE1ActualPacket Z K A L₀ e hRead M hConj
  ward := nativeE4ActualWardLocality Z K A L₀ e hRead hParity

theorem nativeE4ActualSourcePacket_dagger :
    (nativeE4ActualSourcePacket Z K A L₀ e hRead M hConj hParity).E1.dagger = D := rfl

#print axioms XuGap.NativeSchwartz.nativeE4ActualSourcePacket
#print axioms XuGap.NativeSchwartz.nativeE4ActualSourcePacket_dagger
end XuGap.NativeSchwartz

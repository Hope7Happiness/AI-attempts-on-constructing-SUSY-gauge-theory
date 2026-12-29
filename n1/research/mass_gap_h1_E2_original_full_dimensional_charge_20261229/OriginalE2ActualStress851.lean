import XuGap.NativeOriginalE1Packet948
import XuGap.ActualNormalizedChart
import XuGap.StressRealization
import XuGap.SectorCharges

/-! The literal E1 actual source packet fixes labels and dagger.
The A2 chart on that SAME C and dagger supplies the whole hook
stress system, not an independently chosen stress Ward. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ContDiff ENat
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1000000
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
  {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
  {C:MultipletChart Z F} {i:TripleIndex→ι}
  (Q:NativeE1SourcePacket C i)
  (norm:ActualNormalizedChart C 2 Q.dagger)
  [MeasurableSpace Λ] {B:SpinKinematics Z.action} {R:PointLorentz C B}
  (P:PointParity R)

/-- One exact stress system, with the actual E1 tensor labels and
A2 fixed FZ normalization and ordinary source reads. The actual
packet builder nativeE1ActualPacket fixes the same named C and i. -/
def originalE2StressSystem:StressSystem Z.fields i :=
  norm.norm.realize P i Q.test (Or.inl rfl)

include Q norm P in
theorem originalE2StressInputs:Z.fields.stressInputs i :=
  (originalE2StressSystem Q norm P).inputs

include Q norm P in
theorem originalE2CompactWard:Z.fields.compactLaw (Z.fields.tensors i) :=
  Z.fields.stress_translation i (originalE2StressInputs Q norm P)

omit [MeasurableSpace Λ] in
include Q in
theorem originalE2RealCharge (j:HookIdx) {r:ℝ} (hr:0<r):
    SymmetricOnCore (Z.fields.localCharge i j r) :=
  Z.fields.charge_real i Q.real j hr

#print axioms XuGap.NativeSchwartz.originalE2StressSystem
#print axioms XuGap.NativeSchwartz.originalE2StressInputs
#print axioms XuGap.NativeSchwartz.originalE2CompactWard
#print axioms XuGap.NativeSchwartz.originalE2RealCharge
end XuGap.NativeSchwartz

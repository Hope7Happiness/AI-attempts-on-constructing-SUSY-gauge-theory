import D4Bridge.CurrentProfile
import D4Bridge.OrbitFrame
import XuGap.ActualNormalizedChart

/-! On a calibrated chart, pass from the original translation limit to the word tests using exactly the parity recovered by the orbit argument. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}

variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    [IsTopologicalGroup Λ] [BorelSpace Λ] [LocallyCompactSpace Λ] [SecondCountableTopology Λ]
    {κ : ℝ} {M : V →ₛₗ[starRingEnd ℂ] V}

theorem calibrated_current (n : ActualNormalizedChart C κ M) (cover : pointLabels C)
    (h : orbitReadings C B) : weakNormalization C κ :=
  (current_limit_iff (orbitFrame (detect_of_real_tests n.real n.all) cover h).2.1 κ).mp
    n.norm.charge

#print axioms XuGap.NativeSchwartz.calibrated_current
end XuGap.NativeSchwartz

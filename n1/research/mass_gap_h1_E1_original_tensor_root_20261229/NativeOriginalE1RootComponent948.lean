import XuGap.RootComponent
import XuGap.CoreChart
import XuGap.BothCircles
import D4Bridge.CurrentReality
import D4Bridge.EvenStress

/-! Original E1 even tensor estimates from the actual B3 physical
circles, not an assumed small-core field space or strict vacuum. The
A2 FZ normalized +2 fixes the mixed variation coefficient. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1800000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
    [LocallyCompactSpace Λ] [SecondCountableTopology Λ]
    (C : MultipletChart Z F)
    (B : SpinKinematics Z.action) (hb : C.axialCovariance B)
    (T : CapLift Z.action) (k : C.realTests) {v : ℂ} (hv : v ≠ 0)
    {M : V →ₛₗ[starRingEnd ℂ] V} (h : FieldDagger F M)
    (i : TripleIndex → ι)
    (matchTest : ∀ p, C.represents (i p) (stressReading F 2 Complex.I p))

include h hv T k in
omit [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ] [LocallyCompactSpace Λ] [SecondCountableTopology Λ] in
theorem nativeE1RootTensor (a : PhysicalCircles C v)
    (χ : CompactTransfer) (away : 0 ∉ tsupport χ.f) (p : TripleIndex) :
    ShellEstimate J.interior Z.fields.vacuum 1 5 (3/2)
      (lowShell (Z.shell.read χ.test (C.full (stressReading F 2 Complex.I p)))) := by
  obtain ⟨d,d'⟩ := a.both T k (S:=1)
  exact C.root_tensor hv d d' h (fz_dagger h 2) (by norm_num)
    (fz_identity F (κ:=2) (by norm_num)) (Or.inl rfl) χ away p.1 p.2.1 p.2.2

include hb hv T k h matchTest in
theorem nativeE1RootComponent (a : PhysicalCircles C v) (p : TripleIndex) :
    ∃ R : ℝ, 0 ≤ R ∧
      (∀ E : ℝ, 0 < E → E ≤ 1/8 → ‖Z.tensorFamily i p E‖ ≤ R*E^5) ∧
      StrictVacuum (Z.tensorFamily i p) Z.fields.vacuum ∧
      ∀ E, 0 < E → E ≤ 1/8 → ∀ n : ℕ,
        ‖Z.shell.innerCut (Z.tensorFamily i p) E n‖ ≤ R*E^5*(1/2:ℝ)^(3*n) := by
  obtain ⟨d,d'⟩ := a.both T k (S:=1)
  obtain ⟨P⟩ := F.small_core (fzStress F 2) M
  refine (C.wordChart P).root_component B (C.word_covariance P hb) hv ?_ ?_
    (P.dagger_law h) (P.stress_star (fz_dagger h 2)) (by norm_num)
    (P.stress_identity (fz_identity F (κ:=2) (by norm_num))) (Or.inl rfl) i
    (C.word_test P i matchTest) P.small p
  · rw [C.word_primary]
    exact d
  · rw [C.word_secondary]
    exact d'

#print axioms XuGap.NativeSchwartz.nativeE1RootTensor
#print axioms XuGap.NativeSchwartz.nativeE1RootComponent
end XuGap.NativeSchwartz

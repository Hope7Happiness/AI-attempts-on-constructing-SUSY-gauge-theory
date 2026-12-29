import XuGap.NativeOriginalE1RootComponent948

noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1200000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)
    (i : TripleIndex → ι)

/-- One actual E1 source packet: the label map is fixed and the
dagger and point match are on the same C and F. -/
structure NativeE1SourcePacket where
  dagger : V →ₛₗ[starRingEnd ℂ] V
  law : FieldDagger F dagger
  test : ∀ p, C.represents (i p) (stressReading F 2 Complex.I p)
  real : ∀ p, Z.fields.conjugate (i p) = i p

variable [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
    [LocallyCompactSpace Λ] [SecondCountableTopology Λ]
    (B : SpinKinematics Z.action) (hb : C.axialCovariance B)
    (T : CapLift Z.action) (k : C.realTests) {v : ℂ} (hv : v ≠ 0)
    (Q : NativeE1SourcePacket C i)

include hb T k hv Q in
theorem NativeE1SourcePacket.component (a : PhysicalCircles C v) (p : TripleIndex) :
    ∃ R : ℝ, 0 ≤ R ∧
      (∀ E : ℝ, 0 < E → E ≤ 1/8 → ‖Z.tensorFamily i p E‖ ≤ R*E^5) ∧
      StrictVacuum (Z.tensorFamily i p) Z.fields.vacuum ∧
      ∀ E, 0 < E → E ≤ 1/8 → ∀ n : ℕ,
        ‖Z.shell.innerCut (Z.tensorFamily i p) E n‖ ≤ R*E^5*(1/2:ℝ)^(3*n) :=
  nativeE1RootComponent C B hb T k hv Q.law i Q.test a p

#print axioms XuGap.NativeSchwartz.NativeE1SourcePacket.component
end XuGap.NativeSchwartz

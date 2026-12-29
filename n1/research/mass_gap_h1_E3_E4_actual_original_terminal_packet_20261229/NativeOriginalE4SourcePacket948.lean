import XuGap.OriginalE4OddShellTerminal851

/-! One typed H1 terminal source packet binds E1 label/dagger and
actual compact Ward locality to the identical original chart.
The actual hStrong is the reviewed C2/B3 odd shell source. -/
noncomputable section
open Filter Topology Set MeasureTheory
open scoped InnerProductSpace ComplexConjugate
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1400000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F) (i : TripleIndex → ι)

structure NativeE4SourcePacket where
  E1 : NativeE1SourcePacket C i
  ward : WardLocality Z.fields

variable [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
    [LocallyCompactSpace Λ] [SecondCountableTopology Λ]
    {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R)
    (Q : NativeE4SourcePacket C i)
    (norm : ActualNormalizedChart C 2 Q.E1.dagger)
    (T : CapLift Z.action) {v : ℂ} (hv : v≠0) (a : PhysicalCircles C v)

include P norm T hv a in
theorem NativeE4SourcePacket.terminal
    (hr : ∀ z : WeylPair, OriginalE4OddShellBound851 C (F.rightHook.currentCurl z))
    (hl : ∀ z : WeylPair, OriginalE4OddShellBound851 C (F.leftHook.currentCurl z)) :
    ∃ d : ℝ, 0<d ∧ J.HP d=0 ∧
      LinearMap.range (J.cut d).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum:H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p=0 ∨ d^2≤p.1^2-‖p.2‖^2 :=
  originalE4NormalizedTerminalFromAllShells851 C Q.ward i P Q.E1 norm T hv a hr hl

#print axioms XuGap.NativeSchwartz.NativeE4SourcePacket.terminal
end XuGap.NativeSchwartz

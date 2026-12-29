import XuGap.NativeOriginalE4Terminal948
import XuGap.OriginalE2ActualStress851

/-! The stress system is derived from the same E1 packet and named
A2 normalized chart, rather than carried as an independent premise. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1200000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F) (i : TripleIndex → ι)
    [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
    [LocallyCompactSpace Λ] [SecondCountableTopology Λ]
    {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R)
    (Q : NativeE1SourcePacket C i)
    (norm : ActualNormalizedChart C 2 Q.dagger)
    (T : CapLift Z.action) {v : ℂ} (hv : v ≠ 0) (a : PhysicalCircles C v)

include P norm T hv a in
theorem nativeE4NormalizedTerminalFromOdd
    (hr : ∀ z : WeylPair, nativeE4CurlDecay C (F.rightHook.currentCurl z))
    (hl : ∀ z : WeylPair, nativeE4CurlDecay C (F.leftHook.currentCurl z)) :
    ∃ d : ℝ, 0<d ∧ J.HP d=0 ∧
      LinearMap.range (J.cut d).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum:H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p=0 ∨ d^2≤p.1^2-‖p.2‖^2 :=
  nativeE4TerminalFromOdd C i B R.current T norm.real hv Q a
    (originalE2StressSystem Q norm P) hr hl

#print axioms XuGap.NativeSchwartz.nativeE4NormalizedTerminalFromOdd
end XuGap.NativeSchwartz

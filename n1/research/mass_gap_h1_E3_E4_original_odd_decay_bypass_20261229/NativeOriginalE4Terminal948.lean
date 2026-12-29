import XuGap.NativeOriginalE4OddToEven948
import XuGap.NativeOriginalE3Packet948

/-! End-to-end conditional E4 terminal from the genuine original
odd-field D6 direct point decay, not graph affiliation of remote
unbounded fields. Same E1 packet and E2 stress normalization. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1400000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F) (i : TripleIndex → ι)
    [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
    [LocallyCompactSpace Λ] [SecondCountableTopology Λ]
    (B : SpinKinematics Z.action) (hb : C.axialCovariance B)
    (T : CapLift Z.action) (k : C.realTests) {v : ℂ} (hv : v ≠ 0)
    (Q : NativeE1SourcePacket C i) (a : PhysicalCircles C v)
    (stress : StressSystem Z.fields i)

include hb hv Q T k a stress in
theorem nativeE4TerminalFromOdd
    (hr : ∀ z : WeylPair, nativeE4CurlDecay C (F.rightHook.currentCurl z))
    (hl : ∀ z : WeylPair, nativeE4CurlDecay C (F.leftHook.currentCurl z)) :
    ∃ d : ℝ, 0<d ∧ J.HP d=0 ∧
      LinearMap.range (J.cut d).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum:H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p=0 ∨ d^2≤p.1^2-‖p.2‖^2 :=
  nativeE3Terminal_direct Z i Q.real stress
    (nativeE3E1ComponentData C i B hb T k hv Q a)
    (nativeE4OddToDirectPoint C i Q hr hl)

#print axioms XuGap.NativeSchwartz.nativeE4TerminalFromOdd
end XuGap.NativeSchwartz

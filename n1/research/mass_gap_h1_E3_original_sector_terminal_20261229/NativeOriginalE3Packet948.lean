import XuGap.NativeOriginalE3Terminal948
import XuGap.NativeOriginalE1Packet948

noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1400000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)
    (i : TripleIndex → ι)
    [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
    [LocallyCompactSpace Λ] [SecondCountableTopology Λ]
    (B : SpinKinematics Z.action) (hb : C.axialCovariance B)
    (T : CapLift Z.action) (k : C.realTests) {v : ℂ} (hv : v ≠ 0)
    (Q : NativeE1SourcePacket C i)
    (a : PhysicalCircles C v)
    (loc : OperatorLocality Z.fields) (ward : WardLocality Z.fields)
    (stress : StressSystem Z.fields i)

include hb hv Q T k a in
theorem nativeE3E1ComponentData : OriginalE1ComponentData Z i :=
  Q.component C i B hb T k hv a

include hb hv Q T k a loc ward stress in
theorem nativeE3FromE1Packet :
    ∃ d : ℝ, 0 < d ∧ J.HP d = 0 ∧
      LinearMap.range (J.cut d).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum:H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p=0 ∨ d^2≤p.1^2-‖p.2‖^2 :=
  nativeE3Terminal Z i Q.real loc ward stress
    (nativeE3E1ComponentData C i B hb T k hv Q a)

#print axioms XuGap.NativeSchwartz.nativeE3E1ComponentData
#print axioms XuGap.NativeSchwartz.nativeE3FromE1Packet
end XuGap.NativeSchwartz

import XuGap.OriginalE4OddShellReceiver851
import XuGap.NativeOriginalE4NormalizedTerminal948
import XuGap.NativeOriginalE4OddForward948

/-! Full conditional original E4 receiver on the original normalized
chart. The four-vector shell source is mathematical Eq.(9)-(11),
registered here on precisely the same compact source and labels. -/
noncomputable section
open Filter Topology Set MeasureTheory
open scoped InnerProductSpace ComplexConjugate
namespace XuGap.NativeSchwartz
open ActualUltraPreHilbert
set_option maxHeartbeats 1200000

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)

def OriginalE4OddShellBound851 (x : V) : Prop :=
  ∀ (e:ℕ→ℝ), (∀ n,0<e n) → (∀ n,e n≤1) → Tendsto e atTop (𝓝 0) →
  ∀ U:Ultrafilter ℕ, (U:Filter ℕ)≤atTop →
  ∀ (f:SpaceTest) (η:ℝ), 0<η → η≤1 → NativeSchwartz.LocalTest η f →
  ∀ r:ℕ,
  ActualRawLinearShell J U e
    (actualOriginalTimeReadFamily Z e (Z.fields.conjugate (C.label true x)) f
      (fun n=>↑((e n)^(-((9:ℝ)/2)))) r) ∧
  ActualRawLinearShell J U e
    (actualOriginalTimeReadFamily Z e (Z.fields.conjugate (Z.fields.conjugate (C.label true x)))
      (actualConjugateSpaceTest f) (fun n=>↑((e n)^(-((9:ℝ)/2)))) r)

def OriginalE4OddSource851 (x : V) : Prop :=
  (∃ B₀ : ℝ, 0≤B₀ ∧ ∀ E:ℝ, 0<E → E≤1/8 → ‖C.full x E‖≤B₀*E^((9:ℝ)/2)) ∧
  Tendsto (fun E:ℝ=>‖C.full x E Z.fields.vacuum‖/E^((9:ℝ)/2))
      (𝓝[>] 0) (𝓝 0) ∧ OriginalE4OddShellBound851 C x

def originalE4Seed851 : ShortSeed (1/16) := bumpSeed ⟨1/32,1/16,by norm_num,by norm_num⟩ le_rfl

variable (w : WardLocality Z.fields)
variable (i : TripleIndex → ι)
    [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
    [LocallyCompactSpace Λ] [SecondCountableTopology Λ]
    {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R)
    (Q : NativeE1SourcePacket C i)
    (norm : ActualNormalizedChart C 2 Q.dagger)
    (T : CapLift Z.action) {v : ℂ} (hv : v ≠ 0) (a : PhysicalCircles C v)

include w P norm T hv a in
theorem originalE4NormalizedTerminalFromAllShells851
    (hr : ∀ z : WeylPair, OriginalE4OddShellBound851 C (F.rightHook.currentCurl z))
    (hl : ∀ z : WeylPair, OriginalE4OddShellBound851 C (F.leftHook.currentCurl z)) :
    ∃ d : ℝ, 0<d ∧ J.HP d=0 ∧
      LinearMap.range (J.cut d).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum:H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p=0 ∨ d^2≤p.1^2-‖p.2‖^2 := by
  apply nativeE4NormalizedTerminalFromOdd C i P Q norm T hv a
  · intro z
    obtain ⟨⟨b,hb,hG⟩,hV⟩:=(nativeE4OddForwardActual C B R.current T norm.real hv a z).1
    exact originalE4OddDecayFromAllShells851 C w originalE4Seed851 (F.right_odd z) hb hG hV (hr z)
  intro z
  obtain ⟨⟨b,hb,hG⟩,hV⟩:=(nativeE4OddForwardActual C B R.current T norm.real hv a z).2
  exact originalE4OddDecayFromAllShells851 C w originalE4Seed851 (F.left_odd z) hb hG hV (hl z)

#print axioms XuGap.NativeSchwartz.originalE4NormalizedTerminalFromAllShells851
end XuGap.NativeSchwartz

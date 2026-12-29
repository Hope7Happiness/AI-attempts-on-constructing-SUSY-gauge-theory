import XuGap.ActualOddCurlStrict
import XuGap.RootComponent
import XuGap.CoreChart
import XuGap.BothCircles
import XuGap.MultipletCurrents

/-! Bind actual odd curl coarse point and unprojected strict vacuum
to the very same physical chart/root source, without a separate field. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1700000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)
    [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
    [LocallyCompactSpace Λ] [SecondCountableTopology Λ]
    (B : SpinKinematics Z.action) (hb : C.axialCovariance B)
    (T : CapLift Z.action) (k : C.realTests) {v : ℂ} (hv : v ≠ 0)

omit [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
  [LocallyCompactSpace Λ] [SecondCountableTopology Λ] in
theorem nativeE4OddLabel {x : V} (h : ∀ f, F.smear f false x=0) :
    C.full x = originOp (Z.fields.form (C.label true x)) := by
  funext E
  rw [C.split,C.absent h E,zero_add]
  rfl

variable (d : ∀ w : Momentum, ‖w‖=1 → w 0=0 → Z.shell.RootedGradient 1 C.primary v w)
    (d' : ∀ w : Momentum, ‖w‖=1 → w 0=0 →
      Z.shell.reflect.RootedGradient 1 C.secondary (conj v * Complex.I) w)

omit [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
  [LocallyCompactSpace Λ] [SecondCountableTopology Λ] in
include hv d d' in
theorem nativeE4OddShellBoth (z : WeylPair) :
    ShellEstimate J.interior Z.fields.vacuum 1 (9/2) (3/2)
      (lowShell (Z.shell.read centerRing.test (C.full (F.rightHook.currentCurl z)))) ∧
    ShellEstimate J.interior Z.fields.vacuum 1 (9/2) (3/2)
      (lowShell (Z.shell.read centerRing.test (C.full (F.leftHook.currentCurl z)))) := by
  constructor
  · exact C.right_orbit.odd_curl_estimate centerRing z (ShellTranslations.root_curl hv
      (fun u _ => C.right_band u) d centerRing centerRing_zero (spinUnit 0) (spinUnit 1) z)
  rw [← Z.shell.reflect_read centerRing]
  have k : conj v * Complex.I ≠ 0 := mul_ne_zero (by simpa using hv) Complex.I_ne_zero
  exact C.left_orbit.odd_curl_estimate centerRing.reflect z (ShellTranslations.root_curl k
    (fun u _ => C.left_band u) d' centerRing.reflect
      (CompactTransfer.reflect_away centerRing_zero) (spinUnit 0) (spinUnit 1) z)

omit [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
  [LocallyCompactSpace Λ] [SecondCountableTopology Λ] in
theorem nativeE4OddShellPoint {x : V}
    (hz : ∀ E : ℝ, 0<E → E≤1/8 → x∈vanishingReads Z.shell C.full E)
    (ht : ShellEstimate J.interior Z.fields.vacuum 1 (9/2) (3/2)
      (lowShell (Z.shell.read centerRing.test (C.full x))))
    (hf : ∀ E : ℝ, 0<E → E≤1/8 →
      J.interior E (C.full x E Z.fields.vacuum)=C.full x E Z.fields.vacuum) :
    (∃ K : ℝ,0≤K ∧ ∀ E : ℝ,0<E→E≤1/8→‖C.full x E‖≤K*E^((9:ℝ)/2)) ∧
      Tendsto (fun E => ‖C.full x E Z.fields.vacuum‖/E^((9:ℝ)/2)) (𝓝[>] 0) (𝓝 0) := by
  obtain ⟨K,hK,hb⟩ := ht.bound
  have k (E : ℝ) (he : 0<E) (hu : E≤1/8) (s : ℝ) (hs : 0<s) (hs' : s≤1) :
      ‖Z.shell.read centerRing.test (C.full x) E s‖ ≤ K*E^((9:ℝ)/2)*s^((3:ℝ)/2) := by
    have a := hb E he (by linarith) s hs hs'
    rwa [lowShell_apply,if_pos hu] at a
  have b : OuterBands Z.shell (C.full x) := Z.shell_agrees.outer (fun e _ _=>C.in_band x e)
  refine ⟨⟨8/7*K,mul_nonneg (by norm_num) hK,fun E he hu =>
    b.bound_real (9/2) hz hK k he hu⟩,?_⟩
  have h := b.strict_real (9/2) hz hK k (fun _ he=>Z.jointInterior.contract he) (fun s hs hs'=>?_ )
  · refine h.congr' ?_
    filter_upwards [low_energy] with E he
    rw [hf E he.1 he.2]
  · refine (ht.strict s hs hs').congr' ?_
    filter_upwards [low_energy] with E he
    rw [lowShell_apply,if_pos he.2]

include hb hv d d' in
theorem nativeE4OddForwardCountable (hc : countableFields V) (z : WeylPair) :
    let x := F.rightHook.currentCurl z
    let y := F.leftHook.currentCurl z
    ((∃ K : ℝ,0≤K ∧ ∀ E : ℝ,0<E→E≤1/8→‖C.full x E‖≤K*E^((9:ℝ)/2)) ∧
      Tendsto (fun E => ‖C.full x E Z.fields.vacuum‖/E^((9:ℝ)/2)) (𝓝[>] 0) (𝓝 0)) ∧
    ((∃ K : ℝ,0≤K ∧ ∀ E : ℝ,0<E→E≤1/8→‖C.full y E‖≤K*E^((9:ℝ)/2)) ∧
      Tendsto (fun E => ‖C.full y E Z.fields.vacuum‖/E^((9:ℝ)/2)) (𝓝[>] 0) (𝓝 0)) := by
  obtain ⟨μ,hμ,⟨S⟩⟩ := C.local_spectrum hc
  letI := hμ
  have hf (E : ℝ) (he : 0<E) (hu : E≤1/8) :=
    (C.cover S B hb).current_fixed Measure.haar (C.resolution S)
      Z.ground_energy he (by linarith : E≤1) (C.actions he.le) z
  have tail (E : ℝ) (he : 0<E) (hu : E≤1/8) :=
    F.currentCurl_submodule (vanishingReads Z.shell C.full E)
      (C.right_orbit.vanishing he (by linarith)) z
  obtain ⟨hr,hl⟩ := nativeE4OddShellBoth C hv d d' z
  exact ⟨nativeE4OddShellPoint C (fun E he hu => (tail E he hu).1) hr
      (fun E he hu => (sub_eq_zero.mp (hf E he hu).1).symm),
    nativeE4OddShellPoint C (fun E he hu => (tail E he hu).2) hl
      (fun E he hu => (sub_eq_zero.mp (hf E he hu).2).symm)⟩

include hb hv T k in
theorem nativeE4OddForwardActual (a : PhysicalCircles C v) (z : WeylPair) :
    let x := F.rightHook.currentCurl z
    let y := F.leftHook.currentCurl z
    ((∃ K : ℝ,0≤K ∧ ∀ E : ℝ,0<E→E≤1/8→‖C.full x E‖≤K*E^((9:ℝ)/2)) ∧
      Tendsto (fun E => ‖C.full x E Z.fields.vacuum‖/E^((9:ℝ)/2)) (𝓝[>] 0) (𝓝 0)) ∧
    ((∃ K : ℝ,0≤K ∧ ∀ E : ℝ,0<E→E≤1/8→‖C.full y E‖≤K*E^((9:ℝ)/2)) ∧
      Tendsto (fun E => ‖C.full y E Z.fields.vacuum‖/E^((9:ℝ)/2)) (𝓝[>] 0) (𝓝 0)) := by
  obtain ⟨d,d'⟩ := a.both T k (S:=1)
  obtain ⟨P⟩ := F.small_core 0 0
  have hr : ∀ w : Momentum, ‖w‖=1 → w 0=0 → Z.shell.RootedGradient 1 (C.wordChart P).primary v w := by
    rw [C.word_primary]
    exact d
  have hl : ∀ w : Momentum, ‖w‖=1 → w 0=0 →
      Z.shell.reflect.RootedGradient 1 (C.wordChart P).secondary (conj v * Complex.I) w := by
    rw [C.word_secondary]
    exact d'
  exact nativeE4OddForwardCountable (C.wordChart P) B (C.word_covariance P hb) hv hr hl P.small z

#print axioms XuGap.NativeSchwartz.nativeE4OddLabel
#print axioms XuGap.NativeSchwartz.nativeE4OddShellBoth
#print axioms XuGap.NativeSchwartz.nativeE4OddShellPoint
#print axioms XuGap.NativeSchwartz.nativeE4OddForwardCountable
#print axioms XuGap.NativeSchwartz.nativeE4OddForwardActual
end XuGap.NativeSchwartz

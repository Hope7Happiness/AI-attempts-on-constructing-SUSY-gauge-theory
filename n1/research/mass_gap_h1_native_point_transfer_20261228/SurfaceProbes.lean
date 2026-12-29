import D4Bridge.MeasuredError
import D4Bridge.SurfaceTests

/-! Three tests on unprojected products at shrinking spacetime support. The current uses no distance factor, while the gradient and curl use one each. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}


variable {α : Type} {G : SphereFlows α} {ρ : SphereLaw}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {A : AngleModes ρ G E}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    {Y : SpecialTensor R} {s : V}
    {O O' : WilsonTable E V}
variable {l : V}
variable {p : (J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ) → (ℝ → V) → Prop}

def surfaceProbes (p : (J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ) → (ℝ → V) → Prop)
    (Y : SpecialTensor R) (A : AngleModes ρ G E) (O : WilsonTable E V) (s : V) : Prop :=
  O.integrable ∧
  (∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ i : Fin 2,
    let v := F.oneForm (spaceVector (halfSite ω)) (spinUnit i)
    p (measuredN C (halfSite ω) s v) (O.gradientAt A ω s v)) ∧
  (∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ u, spinRay u 0 = 1 → ⟪ω.val,spinRay u⟫_ℝ = 0 →
    p (measuredCurrent C (halfSite ω) s (F.rayCurrent u))
      (O.rayValue A ω s (F.rayCurrent u))) ∧
  (∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ u, spinRay u 0 = 1 → ⟪ω.val,spinRay u⟫_ℝ = 0 →
    p (measuredM C (halfSite ω) s (F.rayCurrent u) (F.oneForm (spaceVector (halfSite ω)) (conj u))
        (Y.primitive u (halfSite ω)))
      (O.curlAt A ω s (F.rayCurrent u) (F.oneForm (spaceVector (halfSite ω)) (conj u))
        (Y.primitive u (halfSite ω))))

theorem probes_smooth (T : CapLift Z.action) (src : ScalarSource C s l) (P : PointParity R) :
    surfaceProbes (observedError C) Y A O s ↔ surfaceTests (smoothRemainder C) Y A O s := by
  have grad (ω : UnitSphere₃) (hw : ω.val 0 = 0) (i : Fin 2) :=
    observed_error_iff C _ _ (measured_N_match C src.scalar.1
      (F.oneForm_odd (spaceVector (halfSite ω)) (spinUnit i)) (halfSite_ne hw))
  have cur (ω : UnitSphere₃) (hw : ω.val 0 = 0) (u : WeylPair) :=
    observed_error_iff C _ _ (measured_current_match C src.scalar.1
      (F.current_odd u) (halfSite_ne hw))
  have prim (ω : UnitSphere₃) (hw : ω.val 0 = 0) (u : WeylPair) (hu : spinRay u 0 = 1)
      (hp : ⟪ω.val,spinRay u⟫_ℝ = 0) :=
    let a := Y.motion T src P.axial (B.rest hu) (halfSite_normal hw hp)
    observed_error_iff C _ _ (measured_M_match C a.scalar a.current a.velocity a.primitive
      (halfSite_ne hw))
  constructor
  · rintro ⟨hi,hg,hc,hr⟩
    exact ⟨hi,fun ω hw i => (grad ω hw i _).mp (hg ω hw i),
      fun ω hw u hu hp => (cur ω hw u _).mp (hc ω hw u hu hp),
      fun ω hw u hu hp => (prim ω hw u hu hp _).mp (hr ω hw u hu hp)⟩
  · rintro ⟨hi,hg,hc,hr⟩
    exact ⟨hi,fun ω hw i => (grad ω hw i _).mpr (hg ω hw i),
      fun ω hw u hu hp => (cur ω hw u _).mpr (hc ω hw u hu hp),
      fun ω hw u hu hp => (prim ω hw u hu hp _).mpr (hr ω hw u hu hp)⟩

theorem probes_iff (T : CapLift Z.action) (src : ScalarSource C s l) (P : PointParity R) :
    surfaceProbes (observedError C) Y A O s ↔ SurfaceRemainders Y A O s :=
  (probes_smooth T src P).trans (smooth_surface T src P)

#print axioms XuGap.NativeSchwartz.surfaceProbes
#print axioms XuGap.NativeSchwartz.probes_smooth
#print axioms XuGap.NativeSchwartz.probes_iff
end XuGap.NativeSchwartz

import D4Bridge.SmoothEquivalence
import D4Bridge.PhysicalCap
import XuGap.SurfaceCurl

/-! One predicate for the three measured surface errors, using the ordinary annular bounds at each axis and each time separately. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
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
variable {l : V} {p : (ℝ → ℝ → H →L[ℂ] H) → (ℝ → V) → Prop}
def surfaceTests (p : (ℝ → ℝ → H →L[ℂ] H) → (ℝ → V) → Prop)
    (Y : SpecialTensor R) (A : AngleModes ρ G E) (O : WilsonTable E V) (s : V) : Prop :=
  O.integrable ∧
  (∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ i : Fin 2,
    let v := F.oneForm (spaceVector (halfSite ω)) (spinUnit i)
    p (C.logN (halfSite ω) s v) (O.gradientAt A ω s v)) ∧
  (∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ u, spinRay u 0 = 1 → ⟪ω.val,spinRay u⟫_ℝ = 0 →
    p (C.logCurrent (halfSite ω) s (F.rayCurrent u))
      (O.rayValue A ω s (F.rayCurrent u))) ∧
  (∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ u, spinRay u 0 = 1 → ⟪ω.val,spinRay u⟫_ℝ = 0 →
    p (Y.logPrimitive u (halfSite ω) s)
      (O.curlAt A ω s (F.rayCurrent u) (F.oneForm (spaceVector (halfSite ω)) (conj u))
        (Y.primitive u (halfSite ω))))

theorem surface_tests_iff (T : CapLift Z.action) (src : ScalarSource C s l) (P : PointParity R)
    (h : ∀ M K, AnnularCuts J M → (p M K ↔ CutRemainder C M K)) :
    surfaceTests p Y A O s ↔ SurfaceRemainders Y A O s := by
  have grad (ω : UnitSphere₃) (hw : ω.val 0 = 0) (i : Fin 2) :=
    C.annular_N src.scalar.1 (F.oneForm_odd (spaceVector (halfSite ω)) (spinUnit i)) (halfSite_ne hw)
  have cur (ω : UnitSphere₃) (hw : ω.val 0 = 0) (u : WeylPair) :=
    C.annular_current (halfSite_ne hw) src.scalar.1 u
  have prim (ω : UnitSphere₃) (hw : ω.val 0 = 0) (u : WeylPair) (hu : spinRay u 0 = 1)
      (hp : ⟪ω.val,spinRay u⟫_ℝ = 0) : AnnularCuts J (Y.logPrimitive u (halfSite ω) s) :=
    C.annular_M (Y.motion T src P.axial (B.rest hu) (halfSite_normal hw hp)) (halfSite_ne hw)
  constructor
  · rintro ⟨hi,hg,hc,hr⟩
    exact ⟨hi,fun ω hw i => (h _ _ (grad ω hw i)).mp (hg ω hw i),
      fun ω hw u hu hp => (h _ _ (cur ω hw u)).mp (hc ω hw u hu hp),
      fun ω hw u hu hp => (h _ _ (prim ω hw u hu hp)).mp (hr ω hw u hu hp)⟩
  · intro b
    exact ⟨b.local_c,fun ω hw i => (h _ _ (grad ω hw i)).mpr (b.gradient ω hw i),
      fun ω hw u hu hp => (h _ _ (cur ω hw u)).mpr (b.current ω hw u hu hp),
      fun ω hw u hu hp => (h _ _ (prim ω hw u hu hp)).mpr (b.curl ω hw u hu hp)⟩

theorem smooth_surface (T : CapLift Z.action) (src : ScalarSource C s l) (P : PointParity R) :
    surfaceTests (smoothRemainder C) Y A O s ↔ SurfaceRemainders Y A O s :=
  surface_tests_iff T src P (fun _ _ a => smooth_iff a)

#print axioms XuGap.NativeSchwartz.surfaceTests
#print axioms XuGap.NativeSchwartz.surface_tests_iff
#print axioms XuGap.NativeSchwartz.smooth_surface
end XuGap.NativeSchwartz

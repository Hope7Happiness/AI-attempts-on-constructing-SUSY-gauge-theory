import D4Bridge.RingReconstruction

/-! Use the same finite detector panel for the vacuum. A linear calibration needs to be exact only on the identity and the mean coefficient span. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V} {c : FinitePart} {ξ : ℂ}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} {Y : SpecialTensor R} {d : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
attribute [local instance] mean_finite
variable {O : WilsonTable (AngularHilbert d) V}

def readsVacuum (C : MultipletChart Z F) (P₀ : Separated I V)
    (O : WilsonTable (AngularHilbert d) V) (s l : V)
    (f : (meanSensors P₀ O s l → ℂ) →ₗ[ℂ] ℂ) : Prop :=
  ∀ x ∈ meanSpan O s l, f (panel P₀ (meanSensors P₀ O s l) x) = C.mean x

omit [MeasurableSpace Λ] in
theorem vacuum_calibration (C : MultipletChart Z F) (P₀ : Separated I V)
    (O : WilsonTable (AngularHilbert d) V) (s l : V) :
    ∃ f, readsVacuum C P₀ O s l f :=
  extend_reading P₀ (meanSpan O s l) C.mean

def readAverage (P₀ : Separated I V) (A₀ : SiteData I V) (O : WilsonTable (AngularHilbert d) V)
    (s l : V) (f : (meanSensors P₀ O s l → ℂ) →ₗ[ℂ] ℂ) (t : ℝ) :=
  f (fun i => siteAverage A₀ s i.val t)

theorem read_average_part (e : observedMoments Y s P₀ A₀ O)
    {f : (meanSensors P₀ O s l → ℂ) →ₗ[ℂ] ℂ} (hf : readsVacuum C P₀ O s l f) (c : FinitePart) :
    c.value (readAverage P₀ A₀ O s l f) = C.mean (O.collision c s) := by
  have hs : O.collision c s ∈ meanSpan O s l := by
    simpa using mean_span_sub O c s l 0
  refine (part_combination c (fun t i => siteAverage A₀ s i.val t) f).trans ?_
  simp only [site_part e]
  exact hf _ hs

theorem panel_mean (e : observedMoments Y s P₀ A₀ O)
    {f : (meanSensors P₀ O s l → ℂ) →ₗ[ℂ] ℂ} (hf : readsVacuum C P₀ O s l f) :
    Tendsto (fun t => readAverage P₀ A₀ O s l f t - C.mean (O.value s s (1,0) t))
      atTop (𝓝 0) := by
  apply (vanishing_parts (f := readAverage P₀ A₀ O s l f)
    (g := fun t => C.mean (O.value s s (1,0) t))).mp
  intro c
  rw [read_average_part e hf,tested_collision]

#print axioms XuGap.NativeSchwartz.readsVacuum
#print axioms XuGap.NativeSchwartz.vacuum_calibration
#print axioms XuGap.NativeSchwartz.readAverage
#print axioms XuGap.NativeSchwartz.read_average_part
#print axioms XuGap.NativeSchwartz.panel_mean
end XuGap.NativeSchwartz

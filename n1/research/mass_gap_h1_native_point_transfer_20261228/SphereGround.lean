import D4Bridge.AngularPart

/-! Transport a scalar finite part to the equator along one allowed plane. Average only after the finite part has become a linear form on the finite angular modes. -/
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

variable {P : PointParity R} {K : TensorBasis V} {u : WeylPair} {ω : UnitSphere₃}

theorem sphere_ground (D : TensorLaw P K) (src : ScalarSource C s l)
    (hs : ∀ g, R.act g s = s) (cov : channelTests P K Y s P₀ O)
    (hp : sampledProducts Y (cartesianModes d) O s) (c : FinitePart) (ω : UnitSphere₃) :
    C.mean (onSpherePart O c s (sphereInput d ω)) = (C.mean s)^2 := by
  let r := B.rest (spinUnit_time 0)
  obtain ⟨t,L,h,hω⟩ := reach_equator P K r ω
  rw [← mean_plane D r r.rot (t : ℂ),onSphere_turn cov h (fixed_plane D r r.rot _ hs),
    onSphere_read]
  exact ground_equator_part src hp hω c

theorem centered_mode {α : Type} {G : SphereFlows α} {ρ : SphereLaw}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    (A : AngleModes ρ G E) (f : ℂ × E →ₗ[ℂ] ℂ) (b : ℂ)
    (h : ∀ ω, f (1,A.eval ω) = b) : f (1,0) = b := by
  letI := ρ.prob
  have e := A.shape_test 1 f
  rw [A.constant] at e
  simpa [h] using e.symm

theorem collision_mean (D : TensorLaw P K) (src : ScalarSource C s l)
    (hs : ∀ g, R.act g s = s) (cov : channelTests P K Y s P₀ O)
    (hp : sampledProducts Y (cartesianModes d) O s) (c : FinitePart) :
    C.mean (O.collision c s) = (C.mean s)^2 := by
  rw [← onSphere_center]
  exact centered_mode (cartesianModes d) (C.mean.comp (onSpherePart O c s)) _
    (sphere_ground D src hs cov hp c)

theorem ordered_vacuum (D : TensorLaw P K) (src : ScalarSource C s l)
    (hs : ∀ g, R.act g s = s) (cov : channelTests P K Y s P₀ O)
    (hp : sampledProducts Y (cartesianModes d) O s) (e : observedMoments Y s P₀ A₀ O) :
    vacuumFit C P₀ A₀ O s l :=
  (comparison_iff e src).mpr (collision_mean D src hs cov hp)

#print axioms XuGap.NativeSchwartz.sphere_ground
#print axioms XuGap.NativeSchwartz.centered_mode
#print axioms XuGap.NativeSchwartz.collision_mean
#print axioms XuGap.NativeSchwartz.ordered_vacuum
end XuGap.NativeSchwartz

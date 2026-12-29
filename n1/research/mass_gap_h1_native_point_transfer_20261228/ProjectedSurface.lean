import D4Bridge.ProjectedRead
import D4Bridge.ProfileMoments

/-! The same unprojected and projected tables give the same scalar moment tests and all three radial measurements. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped InnerProductSpace ComplexConjugate ENNReal Classical


variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {B₀ : TensorBasis V} {R : PointLorentz C B}
    {P : PointParity R} {Y : SpecialTensor R}
open scoped TensorProduct
variable {W : Submodule ℂ (V ⊗[ℂ] V)} {p : Module.End ℂ (V ⊗[ℂ] V)}
variable {m : ℕ} {A : TensorWindow B₀ m}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {O : WilsonTable E V} {s : V}

variable {ρ : SphereLaw} {G : SphereFlows PlanePair} {L : AngleModes ρ G E}

theorem projected_gradient {x y : V} (L : AngleModes ρ G E) (ω : UnitSphere₃)
    (e : onBoth (agreesAt O A p) x y) :
    ((projectedSlots O A p).extend A.read).gradientAt L ω y x = O.gradientAt L ω y x := by
  funext t
  rw [WilsonTable.gradientAt,WilsonTable.gradientAt,projected_value e.1,projected_value e.2]

theorem projected_current {x y : V} (L : AngleModes ρ G E) (ω : UnitSphere₃)
    (e : onBoth (agreesAt O A p) x y) :
    ((projectedSlots O A p).extend A.read).rayValue L ω x y = O.rayValue L ω x y := by
  funext t
  rw [WilsonTable.rayValue,WilsonTable.rayValue,projected_value e.1,projected_value e.2]

theorem projected_curl {x y v w : V} (L : AngleModes ρ G E) (ω : UnitSphere₃)
    (e : onBoth (agreesAt O A p) w x) (b : onBoth (agreesAt O A p) v y) :
    ((projectedSlots O A p).extend A.read).curlAt L ω x y v w = O.curlAt L ω x y v w := by
  funext t
  rw [WilsonTable.curlAt,WilsonTable.curlAt,projected_gradient L ω e,
    projected_current L ω (show onBoth (agreesAt O A p) y v from ⟨b.2,b.1⟩)]

theorem projected_surface (h : CollisionList Y s (fun _ => agreesAt O A p))
    (r : SurfaceRemainders Y L O s) :
    SurfaceRemainders Y L ((projectedSlots O A p).extend A.read) s := by
  refine ⟨r.local_c,?_,?_,?_⟩
  · intro ω hω i
    have e := projected_axes (F.covector_axis (spinUnit i)) (h.gradient (spinUnit i))
      (spaceVector (halfSite ω))
    change onBoth (agreesAt O A p) (F.oneForm (spaceVector (halfSite ω)) (spinUnit i)) s at e
    dsimp only
    rw [projected_gradient L ω e]
    exact r.gradient ω hω i
  · intro ω hω u hu h0
    have e := h.light u
    rw [projected_current L ω e]
    exact r.current ω hω u hu h0
  · intro ω hω u hu h0
    have e := projected_axes (Y.velocity_axis u) (h.curl u) (spaceVector (halfSite ω))
    have b := projected_axes (F.covector_axis (conj u)) (h.two u) (spaceVector (halfSite ω))
    change onBoth (agreesAt O A p) (Y.primitive u (halfSite ω)) s at e
    change onBoth (agreesAt O A p) (F.oneForm (spaceVector (halfSite ω)) (conj u))
      (F.rayCurrent u) at b
    rw [projected_curl L ω e b]
    exact r.curl ω hω u hu h0

attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V} {d : ℕ}

theorem projected_moments {U : WilsonTable (AngularHilbert d) V}
    (h : CollisionList Y s (fun _ => agreesAt U A p)) (e : observedMoments Y s P₀ A₀ U) :
    observedMoments Y s P₀ A₀ ((projectedSlots U A p).extend A.read) := by
  intro b x hx k a ha
  have he : agreesAt U A p x.1 x.2 := (collision_samples Y s b).choose_spec.1 x hx _ h
  simp only [projected_value he]
  exact e b x hx k a ha

#print axioms XuGap.NativeSchwartz.projected_gradient
#print axioms XuGap.NativeSchwartz.projected_current
#print axioms XuGap.NativeSchwartz.projected_curl
#print axioms XuGap.NativeSchwartz.projected_surface
#print axioms XuGap.NativeSchwartz.projected_moments
end XuGap.NativeSchwartz

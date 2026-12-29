import D4Bridge.RawInterpolation
import D4Bridge.SphereGround

/-! Derive consistency of all measured rows without using integrability of the original radial coefficients. -/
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

variable {n : ℕ} {D : LocalShapes V d n} {f : Fin n → ℝ → ℂ}

theorem radial_consistency (T : CapLift Z.action) (src : ScalarSource C s l) (P : PointParity R)
    (hp : sampledProducts Y (cartesianModes d) (shapeTable D f) s) :
    ∀ x ∈ radialRows D Y s, fitsRow f x := by
  have h := products_iff.mp hp
  rw [all_surfaces]
  refine ⟨?_,?_,?_⟩
  · intro ω hw i
    have e := F.oneForm_odd (spaceVector (halfSite ω)) (spinUnit i)
    have k := measured_N_match C src.scalar.1 e (halfSite_ne hw)
    apply (fits_radial C true _ k f (shape_N D ω s _ f)).mpr
    exact word_observed (C.annular_N src.scalar.1 e (halfSite_ne hw)) k
      (signal_gradient src.scalar.1 e (sample_form _ _ ((h ω hw).gradient (spinUnit i))))
  · intro ω hw u _ _
    have e := F.current_odd u
    have k := measured_current_match C src.scalar.1 e (halfSite_ne hw)
    apply (fits_radial C false _ k f (shape_current D ω s _ f)).mpr
    exact word_observed (C.annular_current (halfSite_ne hw) src.scalar.1 u) k
      (signal_current src.scalar.1 e ((h ω hw).light u))
  intro ω hw u hu hn
  have m := Y.motion T src P.axial (B.rest hu) (halfSite_normal hw hn)
  have k := measured_M_match C m.scalar m.current m.velocity m.primitive (halfSite_ne hw)
  apply (fits_radial C true _ k f (shape_M D ω s _ _ _ f)).mpr
  exact word_observed (C.annular_M m (halfSite_ne hw)) k
    (signal_curl m.scalar m.current m.velocity m.primitive
      (sample_primitive u (halfSite ω) ((h ω hw).curl u))
      (sample_form (conj u) _ ((h ω hw).two u)))

theorem product_rows (T : CapLift Z.action) (src : ScalarSource C s l)
    (cov : channelTests P K Y s P₀ O) (hp : sampledProducts Y (cartesianModes d) O s)
    (e : observedMoments Y s P₀ A₀ O) :
    sparseReadings (physicalRows O.op P K Y s P₀ A₀) := by
  apply raw_interpolation (usable_physical T src) (f := O.c)
  rw [physicalRows,reading_union,reading_union,fits_spin,fits_angles]
  exact ⟨⟨cov,e⟩,radial_consistency T src P hp⟩

#print axioms XuGap.NativeSchwartz.radial_consistency
#print axioms XuGap.NativeSchwartz.product_rows
end XuGap.NativeSchwartz

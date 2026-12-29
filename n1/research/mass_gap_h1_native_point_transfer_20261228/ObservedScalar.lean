import D4Bridge.ProfileMoments
import D4Bridge.ProfileCollision

/-! The common finite part on the actual scalar spherical average agrees with the table collision, even for a redundant table. -/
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
variable {c : FinitePart} {l : V}
variable {m d : ℕ} {A : TensorWindow B₀ m}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V}
    {O : WilsonTable (AngularHilbert d) V} {s : V}

theorem observed_list (e : observedMoments Y s P₀ A₀ O) :
    CollisionList Y s (SiteData.moments P₀ A₀ (cartesianTable d) O) := by
  apply (samples_iff (Y := Y) (s := s)
    (p := SiteData.moments P₀ A₀ (cartesianTable d) O) ?_).mpr
  · intro b x hx
    rw [finite_moments_iff]
    intro k a ha
    let h := indexedMonomial (sampleDegree d b) a
    change Tendsto (fun t => SiteData.rate b t * uniformAngle.moment
      (O.angularError (cartesianModes d) P₀ A₀ x.1 x.2 k t) h) atTop (𝓝 0)
    refine (e b x hx k a ha).congr' ?_
    filter_upwards [eventually_radial (A₀.pos k)] with t ht
    congr 1
    apply integral_congr_ae
    filter_upwards with ω
    rw [O.angularError_apply _ _ _ _ _ _ _ ht]
    rfl
  · intro b v w hv h
    exact moments_of_samples (Y := cartesianTable d) (O := O) (P₀ := P₀) (A₀ := A₀)
      (b := b) (S := collisionSamples Y s b) (v := v) (w := w) h hv

def siteAverage (A₀ : SiteData I V) (s : V) (i : I) (t : ℝ) :=
  ∫ ω : UnitSphere₃, A₀.obs i (relativeSite t ω.val) s s ∂angularProbability

theorem mean_error (e : observedMoments Y s P₀ A₀ O) (k : I) :
    Tendsto (fun t => siteAverage A₀ s k t - P₀.eval k (O.value s s (1,0) t))
      atTop (𝓝 0) := by
  have u := (observed_list e).scalar.weak.scalar.rem () k
  refine u.congr' ?_
  filter_upwards [eventually_radial (A₀.pos k)] with t ht
  rw [uniformAngle.scalar_mean]
  congr 1
  · apply integral_congr_ae
    filter_upwards with ω
    exact A₀.angular_apply k ht s s ω
  · simp only [WilsonTable.weak.scalar,WilsonTable.value,map_sum,map_smul]

theorem site_part (e : observedMoments Y s P₀ A₀ O) (c : FinitePart) (k : I) :
    c.value (siteAverage A₀ s k) = P₀.eval k (O.collision c s) := by
  rw [tested_collision,← sub_eq_zero,← map_sub]
  exact c.limit (mean_error e k)

#print axioms XuGap.NativeSchwartz.observed_list
#print axioms XuGap.NativeSchwartz.siteAverage
#print axioms XuGap.NativeSchwartz.mean_error
#print axioms XuGap.NativeSchwartz.site_part
end XuGap.NativeSchwartz

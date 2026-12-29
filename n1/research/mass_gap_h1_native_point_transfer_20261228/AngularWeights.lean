import D4Bridge.ShapeMoments

/-! The scalar angular fit is exactly the original moment estimate. A separated tail suffices even if the early observations meet the spectator support. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
attribute [local instance] sphere_compact angularHilbert_finite poleAngles_compact
variable {I V : Type} [AddCommGroup V] [Module ℂ V] {n d : ℕ}

theorem moment_tier (b : Bool) (f : ℝ → ℂ) :
    f ∈ errorTier (angularLevel b) ↔
      Tendsto (fun t => SiteData.rate b t * f t) atTop (𝓝 0) := by
  cases b
  · simp only [SiteData.rate,Bool.false_eq_true,if_false,one_mul]
    rfl
  · rfl

theorem angular_difference (D : LocalShapes V d n) (P₀ : Separated I V) (A₀ : SiteData I V)
    (i : I) (v w : V) (b : Bool) (z : AngleTest) (c : Fin n → ℝ → ℂ)
    {t : ℝ} (ht : Real.exp (-t)/2 < A₀.radius i) :
    let x := angularRow D P₀ A₀ i v w b z
    (x.datum - channelMix c x.weights) t =
      ∫ ω : UnitSphere₃, (A₀.obs i (relativeSite t ω.val) v w -
        P₀.eval i ((shapeTable D c).value v w (sphereInput d ω) t)) * z ω ∂angularProbability := by
  have he : momentSignal A₀ i v w z t =
      uniformAngle.moment z (A₀.angular i t v w) := by
    refine integral_congr_ae ?_
    filter_upwards with ω
    rw [A₀.angular_apply _ ht,mul_comm]
  have hf : channelMix c (angularRow D P₀ A₀ i v w b z).weights t =
      uniformAngle.moment z ((shapeTable D c).prediction (cartesianModes d) P₀ v w i t) := by
    rw [shape_prediction,map_sum]
    simp only [map_smul,smul_eq_mul,channelMix,LinearMap.coe_mk,AddHom.coe_mk,angularRow]
  dsimp only [Pi.sub_apply]
  rw [hf,show (angularRow D P₀ A₀ i v w b z).datum t = _ from he,← map_sub]
  change uniformAngle.moment z
    ((shapeTable D c).angularError (cartesianModes d) P₀ A₀ v w i t) = _
  refine integral_congr_ae ?_
  filter_upwards with ω
  rw [(shapeTable D c).angularError_apply _ _ _ _ _ _ _ ht,mul_comm]
  rfl

theorem angular_fits (D : LocalShapes V d n) (P₀ : Separated I V) (A₀ : SiteData I V)
    (i : I) (v w : V) (b : Bool) (z : AngleTest) (c : Fin n → ℝ → ℂ) :
    fitsRow c (angularRow D P₀ A₀ i v w b z) ↔
    Tendsto (fun t => SiteData.rate b t * ∫ ω : UnitSphere₃,
      (A₀.obs i (relativeSite t ω.val) v w -
        P₀.eval i ((shapeTable D c).value v w (sphereInput d ω) t)) * z ω ∂angularProbability)
      atTop (𝓝 0) := by
  refine (moment_tier b _).trans (tendsto_congr' ?_)
  filter_upwards [eventually_radial (A₀.pos i)] with t ht
  exact congrArg (SiteData.rate b t * ·) (angular_difference D P₀ A₀ i v w b z c ht)

#print axioms XuGap.NativeSchwartz.moment_tier
#print axioms XuGap.NativeSchwartz.angular_difference
#print axioms XuGap.NativeSchwartz.angular_fits
end XuGap.NativeSchwartz

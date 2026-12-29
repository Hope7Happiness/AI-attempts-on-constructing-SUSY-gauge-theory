import D4Bridge.SignalRecovery
import D4Bridge.ObservedScalar

/-! Each spectator has a separated tail. Freezing the radius before that tail yields a continuous representative of the measured angular moment. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
attribute [local instance] sphere_compact angular_borel angularProbability_prob
variable {V I : Type} [AddCommGroup V] [Module ℂ V]

def momentSignal (A₀ : SiteData I V) (i : I) (v w : V) (z : AngleTest) (t : ℝ) : ℂ :=
  ∫ ω : UnitSphere₃, A₀.obs i (relativeSite t ω.val) v w * z ω ∂angularProbability

theorem readable_moment (A₀ : SiteData I V) (i : I) (v w : V) (z : AngleTest) :
    readableSignal (momentSignal A₀ i v w z) := by
  obtain ⟨a,ha⟩ := eventually_atTop.1 (eventually_radial (A₀.pos i))
  let g := fun (t : ℝ) (ω : UnitSphere₃) =>
    A₀.obs i (relativeSite (max t a) ω.val) v w * z ω
  have hg : Continuous (Function.uncurry g) := by
    let b := fun u : ℝ × UnitSphere₃ => relativeSite (max u.1 a) u.2.val
    have hb : Continuous b := by
      simp only [b,relativeSite_apply]
      fun_prop
    apply continuous_iff_continuousAt.mpr
    intro u
    have he := relativeSite_small (ha _ (le_max_right u.1 a)) u.2
    have ho : ContinuousAt (fun y => A₀.obs i y v w) (b u) := (A₀.smooth i _ he v w).continuousAt
    exact ((ho.comp hb.continuousAt).mul
      (z.continuous.comp continuous_snd).continuousAt)
  have hp : Continuous (fun t => ∫ ω : UnitSphere₃, g t ω ∂angularProbability) := by
    simpa only [Measure.restrict_univ] using
      (continuous_parametric_integral_of_continuous (μ := angularProbability)
        hg (isCompact_univ (X := UnitSphere₃)))
  refine ⟨_,fun t _ => hp.intervalIntegrable 0 t,?_⟩
  filter_upwards [eventually_ge_atTop a] with t ht
  simp only [g,max_eq_left ht,momentSignal]

#print axioms XuGap.NativeSchwartz.momentSignal
#print axioms XuGap.NativeSchwartz.readable_moment
end XuGap.NativeSchwartz

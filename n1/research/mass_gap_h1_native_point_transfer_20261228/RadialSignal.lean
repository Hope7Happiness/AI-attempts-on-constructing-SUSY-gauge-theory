import D4Bridge.AnnularSignal
import XuGap.PointEvaluation
import XuGap.EuclideanError

/-! Take the shrinking-test limit and strip the known single radius in the two derivative readings. The resulting scalar signal is locally integrable on every finite positive interval. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable [CompleteSpace H] {M : ℝ → ℝ → H →L[ℂ] H} {f : ℝ → ℂ} {u v : J.resolution.smooth}

def radialSignal (b : Bool) (X : ℝ → ℕ → ℂ) (t : ℝ) : ℂ :=
  if b then (Real.exp t : ℂ) * signalLimit X t else signalLimit X t

theorem radius_signal (b : Bool) (X : ℝ → ℕ → ℂ) (t : ℝ) :
    SiteData.rate b t * radialSignal b X t = signalLimit X t := by
  cases b
  · simp [SiteData.rate,radialSignal]
  · simp only [SiteData.rate,radialSignal,if_true,radiusC,← mul_assoc,
      ← Complex.ofReal_mul,← Real.exp_add,neg_add_cancel,Real.exp_zero,Complex.ofReal_one,one_mul]

theorem radial_integrable (b : Bool) (h : AnnularCuts J M) {X : ℝ → ℕ → ℂ}
    (e : ∀ t, matched (X t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ)) :
    radialSignal b X ∈ integrableSignals := by
  have hi : signalLimit X ∈ integrableSignals :=
    annular_signal (u := u) (v := v) h (fun t => (signal_match e t).2)
  cases b
  · exact hi
  · intro T hT
    exact (hi T hT).continuousOn_mul (show ContinuousOn (fun t => (Real.exp t : ℂ)) _ by fun_prop)

def radialLevel (b : Bool) : ℕ := if b then 2 else 0

theorem radial_tier (b : Bool) (f : ℝ → ℂ) :
    f ∈ errorTier (radialLevel b) ↔ exponentialTail (fun t => SiteData.rate b t * f t) := by
  cases b
  · simp only [SiteData.rate,Bool.false_eq_true,if_false,one_mul]
    rfl
  · rfl

theorem radial_residual (b : Bool) (X : ℝ → ℕ → ℂ) (g : ℝ → ℂ)
    (h : ∀ t, Tendsto (X t) atTop (𝓝 (signalLimit X t))) :
    radialSignal b X - g ∈ errorTier (radialLevel b) ↔
    measuredRate (fun t j => X t j - SiteData.rate b t * g t) := by
  rw [radial_tier]
  simp only [Pi.sub_apply,mul_sub,radius_signal]
  exact (rate_signal_iff (fun t => (h t).sub (tendsto_const_nhds
    (x := SiteData.rate b t * g t)))).symm

#print axioms XuGap.NativeSchwartz.radialSignal
#print axioms XuGap.NativeSchwartz.radius_signal
#print axioms XuGap.NativeSchwartz.radial_integrable
#print axioms XuGap.NativeSchwartz.radialLevel
#print axioms XuGap.NativeSchwartz.radial_tier
#print axioms XuGap.NativeSchwartz.radial_residual
end XuGap.NativeSchwartz

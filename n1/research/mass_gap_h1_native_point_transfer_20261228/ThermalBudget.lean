import D4Bridge.ThermalUndo
import D4Bridge.BallForms

/-! A polynomial form estimate on a dense family after a fixed positive heat time controls every original cut with the same order and constant. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable {A : ℝ → H →L[ℂ] H} {f : rapidGraph J × rapidGraph J → ℂ} {m : ℕ} {b e : ℝ}
theorem dense_thermal {W : Set H} (h : Dense W) (hf : Continuous f)
    (test : ∀ u ∈ W, ∀ v ∈ W, ‖f (bufferedGraph J u,bufferedGraph J v)‖ ≤
      ‖weightedBuffer J m u‖ * b * ‖weightedBuffer J m v‖) (u v : H) :
    ‖f (bufferedGraph J u,bufferedGraph J v)‖ ≤ ‖weightedBuffer J m u‖ * b * ‖weightedBuffer J m v‖ := by
  let g := bufferedGraph J
  let L := weightedBuffer J m
  let K := {z : H × H | ‖f (g z.1,g z.2)‖ ≤ ‖L z.1‖ * b * ‖L z.2‖}
  have hK : IsClosed K := isClosed_le
    (hf.comp (((buffered_continuous J).comp continuous_fst).prodMk
      ((buffered_continuous J).comp continuous_snd))).norm
    ((((L.continuous.comp continuous_fst).norm).mul continuous_const).mul
      (L.continuous.comp continuous_snd).norm)
  have hW : W ×ˢ W ⊆ K := fun z hz => test z.1 hz.1 z.2 hz.2
  exact closure_minimal hW hK ((h.prod h) (u,v))

theorem thermal_budget {W : Set H} (h : Dense W) (a : CoherentSlice J physicalUnit A)
    (hc : Continuous f) (hf : ∀ x y, Tendsto (graphEntry A x y) atTop (𝓝 (f (x,y))))
    (hb : 0 ≤ b)
    (test : ∀ u ∈ W, ∀ v ∈ W, ‖f (bufferedGraph J u,bufferedGraph J v)‖ ≤
      ‖weightedBuffer J m u‖ * b * ‖weightedBuffer J m v‖) (he : 0 < e) :
    ‖J.lower m (A e)‖ ≤ b := by
  apply ball_forms _ hb
  intro x y hx hy
  have H := dense_thermal h hc test (heatPreimage J m e x) (heatPreimage J m e y)
  rw [buffered_eval a hf m he, weighted_cut, weighted_cut] at H
  have h₁ := ((J.cut_band e).apply x).trans hx
  have h₂ := ((J.cut_band e).apply y).trans hy
  exact H.trans ((mul_le_of_le_one_right (by positivity) h₂).trans
    (mul_le_of_le_one_left hb h₁))

#print axioms XuGap.NativeSchwartz.dense_thermal
#print axioms XuGap.NativeSchwartz.thermal_budget
end XuGap.NativeSchwartz

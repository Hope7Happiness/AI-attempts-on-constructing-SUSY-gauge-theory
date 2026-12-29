import D4Bridge.GraphDifference
import D4Bridge.BallForms

/-! Pass from bounded readings in a single coordinate tube to a bound at every energy. No cutoff occurs between factors. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
theorem graph_bound {A : ℝ → H →L[ℂ] H} (a : CoherentSlice J physicalUnit A)
    {f : rapidGraph J × rapidGraph J → ℂ}
    (hf : ∀ x y, Tendsto (graphEntry A x y) atTop (𝓝 (f (x,y))))
    (x y : rapidGraph J) (m : ℕ) {b : ℝ} (hb : 0 ≤ b)
    (h : ∀ p q : rapidGraph J, (∀ k ≤ m, ‖p.val k - x.val k‖ ≤ graphRadius m) →
      (∀ k ≤ m, ‖q.val k - y.val k‖ ≤ graphRadius m) → ‖f (p,q)‖ ≤ b)
    (e : ℝ) (he : 0 < e) : ‖J.lower m (A e)‖ ≤ 4 * b / (graphRadius m)^2 := by
  have hpos := graphRadius_pos m
  apply ball_forms _ (by positivity)
  intro u v hu hv
  let p := graphStep x m he u
  let q := graphStep y m he v
  have h₁ : ∀ k ≤ m, ‖p.val k - x.val k‖ ≤ graphRadius m :=
    fun _ hk => step_inside x m he u hu hk
  have h₂ : ∀ k ≤ m, ‖q.val k - y.val k‖ ≤ graphRadius m :=
    fun _ hk => step_inside y m he v hv hk
  have hz (w : rapidGraph J) : ∀ k ≤ m, ‖w.val k - w.val k‖ ≤ graphRadius m :=
    fun k _ => by rw [sub_self,norm_zero]; exact hpos.le
  have hh : ‖f (p,q) - f (p,y) - (f (x,q) - f (x,y))‖ ≤ 4*b := by
    refine (norm_sub_le _ _).trans ?_
    apply le_trans (add_le_add (norm_sub_le _ _) (norm_sub_le _ _))
    linarith [h p q h₁ h₂,h p y h₁ (hz y),h x q (hz x) h₂,h x y (hz x) (hz y)]
  unfold p q at hh
  rw [limit_difference a hf,norm_mul,norm_pow,Complex.norm_real,
    Real.norm_of_nonneg hpos.le] at hh
  rwa [le_div_iff₀ (by positivity : 0 < (graphRadius m)^2),mul_comm]

#print axioms XuGap.NativeSchwartz.graph_bound
end XuGap.NativeSchwartz

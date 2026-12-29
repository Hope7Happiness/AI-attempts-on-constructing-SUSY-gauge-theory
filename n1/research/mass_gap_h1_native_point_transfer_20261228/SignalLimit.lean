import D4Bridge.SparseTests
import D4Bridge.MatchedRates

/-! The limit of a spacetime reading at fixed separation is taken before the large logarithmic parameter. This removes the shrinking-test index from comparisons. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000



def signalLimit (X : ℝ → ℕ → ℂ) (t : ℝ) : ℂ := limUnder atTop (X t)

theorem signal_match {X Y : ℝ → ℕ → ℂ} (h : ∀ t, matched (X t) (Y t)) (t : ℝ) :
    Tendsto (X t) atTop (𝓝 (signalLimit X t)) ∧ Tendsto (Y t) atTop (𝓝 (signalLimit X t)) := by
  obtain ⟨z,hx,hy⟩ := h t
  rw [signalLimit,hx.limUnder_eq]
  exact ⟨hx,hy⟩

theorem rate_signal_iff {X : ℝ → ℕ → ℂ} {z : ℝ → ℂ}
    (h : ∀ t, Tendsto (X t) atTop (𝓝 (z t))) :
    measuredRate X ↔ exponentialTail z := by
  constructor
  · rintro ⟨b,δ,hδ,he⟩
    refine ⟨b,δ,hδ,?_⟩
    filter_upwards [he] with t ht
    exact le_of_tendsto (h t).norm ht
  · rintro ⟨b,δ,hδ,he⟩
    refine ⟨b+1,δ,hδ,?_⟩
    filter_upwards [he] with t ht
    have hlt : ‖z t‖ < (b+1)*Real.exp (-δ*t) := by
      rw [add_mul,one_mul]
      exact ht.trans_lt (lt_add_of_pos_right _ (Real.exp_pos _))
    exact ((h t).norm.eventually (gt_mem_nhds hlt)).mono fun _ e => le_of_lt e

#print axioms XuGap.NativeSchwartz.signalLimit
#print axioms XuGap.NativeSchwartz.signal_match
#print axioms XuGap.NativeSchwartz.rate_signal_iff
end XuGap.NativeSchwartz

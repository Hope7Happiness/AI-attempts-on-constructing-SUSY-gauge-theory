import D4Bridge.MatchedReadings

/-! Exponential estimates at fixed separation pass between independent limiting procedures. Only the final index cutoff depends on the separation. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000



def measuredRate (f : ℝ → ℕ → ℂ) : Prop :=
  ∃ b δ : ℝ, 0 < δ ∧ ∀ᶠ t in atTop, ∀ᶠ j in atTop, ‖f t j‖ ≤ b * Real.exp (-δ*t)

theorem transfer_rate {f g : ℝ → ℕ → ℂ} (m : ∀ t, matched (f t) (g t))
    (h : measuredRate f) : measuredRate g := by
  obtain ⟨b,δ,hδ,e⟩ := h
  refine ⟨b+1,δ,hδ,?_⟩
  filter_upwards [e] with t he
  obtain ⟨z,hf,hg⟩ := m t
  have hz := le_of_tendsto hf.norm he
  have hlt : ‖z‖ < (b+1)*Real.exp (-δ*t) := by
    rw [add_mul,one_mul]
    exact hz.trans_lt (lt_add_of_pos_right _ (Real.exp_pos _))
  exact (hg.norm.eventually (gt_mem_nhds hlt)).mono fun _ h' => le_of_lt h'

theorem rates_iff {f g : ℝ → ℕ → ℂ} (m : ∀ t, matched (f t) (g t)) :
    measuredRate f ↔ measuredRate g := by
  refine ⟨transfer_rate m,transfer_rate (fun t => ?_)⟩
  obtain ⟨z,h,k⟩ := m t
  exact ⟨z,k,h⟩

#print axioms XuGap.NativeSchwartz.measuredRate
#print axioms XuGap.NativeSchwartz.transfer_rate
#print axioms XuGap.NativeSchwartz.rates_iff
end XuGap.NativeSchwartz

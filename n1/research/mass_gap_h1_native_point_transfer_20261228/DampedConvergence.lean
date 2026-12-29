import D4Bridge.GraphLimit

/-! Bounded kernels converging on all finite windows converge in operator norm after raising the weight by one. The argument uses a common high energy tail. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
theorem damped_convergence (J : JointSpectrum H) {D : ℕ → H →L[ℂ] H} {A : H →L[ℂ] H}
    {b : ℝ} (hb : ∀ j, ‖D j‖ ≤ b)
    (h : ∀ c, 0 < c → Tendsto (fun j => compressed (J.cut c) (D j)) atTop
      (𝓝 (compressed (J.cut c) A))) :
    Tendsto (fun j => J.lower 1 (D j)) atTop (𝓝 (J.lower 1 A)) := by
  rw [Metric.tendsto_nhds]
  intro ε hε
  have h₁ : Tendsto (fun c : ℝ => 2 * (b + ‖A‖) / (1+c)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_atTop_add_const_left _ _ tendsto_id)
  obtain ⟨c,hc,hc'⟩ := ((eventually_gt_atTop (0:ℝ)).and (h₁.eventually
    (gt_mem_nhds (half_pos hε)))).exists
  filter_upwards [(Metric.tendsto_nhds.mp (h c hc) (ε/2) (half_pos hε))] with j hj
  have he := J.lower_error (D j - A) 1 hc.le
  have hd := (J.lower_cost (compressed (J.cut c) (D j) - compressed (J.cut c) A) 1)
  rw [dist_eq_norm] at hj ⊢
  rw [← map_sub]
  have hc₀ : compressed (J.cut c) (D j - A) =
      compressed (J.cut c) (D j) - compressed (J.cut c) A := by
    simp only [compressed,mul_sub,sub_mul]
  rw [pow_one,hc₀] at he
  have ht := ((norm_sub_le (D j) A).trans (add_le_add_right (hb j) ‖A‖))
  have hu := (he.trans (div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_left ht (by norm_num : (0:ℝ) ≤ 2)) (by positivity : 0 ≤ 1+c))).trans_lt hc'
  let E := J.lower 1 (compressed (J.cut c) (D j) - compressed (J.cut c) A)
  have ha := norm_add_le (J.lower 1 (D j - A) - E) E
  rw [sub_add_cancel] at ha
  exact ha.trans_lt ((add_lt_add hu (hd.trans_lt hj)).trans_eq (add_halves ε))

#print axioms XuGap.NativeSchwartz.damped_convergence
end XuGap.NativeSchwartz

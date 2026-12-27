import XuGap.Interpolation

/-!
# Removing the zero transfer on the differentiated tensor

For the field of (7.1), the finite sum of derivatives has bounded
primitives after fixing both energy projections. No uniform estimate
on the primitives as the energy tends to zero is used.
-/

noncomputable section
open MeasureTheory Filter Topology
namespace XuGap

variable {F : Type*} [NormedAddCommGroup F] [NormedSpace ℂ F]

/-- One derivative in the tensor, with its coefficient already included. -/
structure DirectionalTerm (p : LowPass) (F : Type*) [NormedAddCommGroup F] [NormedSpace ℂ F] where
  v : Spacetime
  df : Spacetime → ℂ
  idf : Integrable df
  diff : ∀ x, HasLineDerivAt ℝ p.f (df x) x v
  U : Spacetime → F
  A : Spacetime → F
  cU : Continuous U
  cA : Continuous A
  M : ℝ
  bU : ∀ x, ‖U x‖ ≤ M
  bA : ∃ M' : ℝ, ∀ x, ‖A x‖ ≤ M'
  derive : ∀ x, HasLineDerivAt ℝ U (A x) x v

variable {p : LowPass}

theorem dilated_direction (t : DirectionalTerm p F) (R : ℝ) (x : Spacetime) :
    HasLineDerivAt ℝ (fun y => t.U (R • y)) (R • t.A (R • x)) x t.v := by
  have h := (t.derive (R • x)).smul R
  unfold HasLineDerivAt at *
  simpa only [smul_add, smul_comm R] using h

theorem DirectionalTerm.integrable (t : DirectionalTerm p F) (R : ℝ) :
    Integrable (fun x => p.f x • t.A (R • x)) := by
  obtain ⟨M,hM⟩ := t.bA
  exact scaled_integrable p.integrable
    (t.cA.comp (continuous_const.smul continuous_id)) (fun x => hM _)

theorem derivative_cut (t : DirectionalTerm p F) (R : ℝ) :
    R • p.cut t.A R = -∫ x, t.df x • t.U (R • x) := by
  have hi := scaled_integrable (A := fun y => t.U (R • y)) t.idf
    (t.cU.comp (continuous_const.smul continuous_id)) (fun _ => t.bU _)
  have hu := scaled_integrable (A := fun y => t.U (R • y)) p.integrable
    (t.cU.comp (continuous_const.smul continuous_id)) (fun _ => t.bU _)
  have ha : Integrable (fun y => p.f y • (R • t.A (R • y))) := by
    simp_rw [smul_comm _ R]
    exact (t.integrable R).smul R
  have h := integral_bilinear_hasLineDerivAt_right_eq_neg_left_of_integrable
    (B := ContinuousLinearMap.lsmul ℝ ℂ) hi ha hu t.diff (dilated_direction t R)
  change (∫ y, p.f y • (R • t.A (R • y))) = -∫ x, t.df x • t.U (R • x) at h
  simp_rw [smul_comm _ R, integral_smul] at h
  exact h

theorem derivative_tail (t : DirectionalTerm p F) {R : ℝ} (hr : 0 < R) :
    ‖p.cut t.A R‖ ≤ ((∫ x, ‖t.df x‖) * t.M) / R := by
  have eq : ‖R • p.cut t.A R‖ = R * ‖p.cut t.A R‖ := by
    rw [norm_smul, Real.norm_of_nonneg hr.le]
  rw [le_div_iff₀ hr, mul_comm, ← eq, derivative_cut, norm_neg, ← integral_mul_const]
  refine norm_integral_le_of_norm_le (t.idf.norm.mul_const t.M) ?_
  filter_upwards with x
  rw [norm_smul]
  exact mul_le_mul_of_nonneg_left (t.bU _) (norm_nonneg _)

theorem derivative_vanishes (t : DirectionalTerm p F) {R : ℕ → ℝ}
    (hr : ∀ m, 0 < R m) (h : Tendsto R atTop atTop) :
    Tendsto (fun m => p.cut t.A (R m)) atTop (𝓝 0) := by
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  exact squeeze_zero (fun _ => norm_nonneg _) (fun m => derivative_tail t (hr m))
    (tendsto_const_nhds.div_atTop h)

theorem divergence_vanishes {n : ℕ} (t : Fin n → DirectionalTerm p F)
    {A : Spacetime → F} (ha : ∀ x, A x = ∑ i, (t i).A x)
    {R : ℕ → ℝ} (hr : ∀ m, 0 < R m) (h : Tendsto R atTop atTop) :
    Tendsto (fun m => p.cut A (R m)) atTop (𝓝 0) := by
  have he (m : ℕ) : p.cut A (R m) = ∑ i, p.cut (t i).A (R m) := by
    unfold LowPass.cut
    simp_rw [ha, Finset.smul_sum]
    exact integral_finset_sum _ (fun i _ => (t i).integrable (R m))
  simp_rw [he]
  simpa using tendsto_finset_sum Finset.univ (fun i _ => derivative_vanishes (t i) hr h)

#print axioms XuGap.dilated_direction
#print axioms XuGap.DirectionalTerm.integrable
#print axioms XuGap.derivative_cut
#print axioms XuGap.derivative_tail
#print axioms XuGap.derivative_vanishes
#print axioms XuGap.divergence_vanishes

end XuGap

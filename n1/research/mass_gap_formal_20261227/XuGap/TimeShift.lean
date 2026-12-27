import XuGap.EnergyBlocks
import XuGap.TimeShell

/-!
# The first moment of a time regularization

The derivative of the block orbit costs one extra energy power.
Every input and output interval is retained.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

def timeMoment (f : TimeTest) : ℝ := ∫ t, ‖t‖ * ‖f t‖

theorem timeMoment_integrable (f : TimeTest) : Integrable (fun t => ‖t‖ * ‖f t‖) := by
  simpa only [pow_one] using f.integrable_pow_mul volume 1

theorem timeMoment_nonneg (f : TimeTest) : 0 ≤ timeMoment f :=
  integral_nonneg fun _ => by positivity

theorem timeDilate_mass (f : TimeTest) {K : ℝ} (hk : 0 < K) :
    (∫ t, timeDilate f K t) = ∫ t, f t := by
  simp_rw [timeDilate_apply f hk]
  exact time_change_scale _ hk

theorem timeDilate_moment (f : TimeTest) {K : ℝ} (hk : 0 < K) :
    timeMoment (timeDilate f K) = K⁻¹ * timeMoment f := by
  unfold timeMoment
  rw [← time_change_scale (fun t => ‖t‖ * ‖f t‖) hk, ← integral_const_mul]
  apply integral_congr_ae
  filter_upwards with t
  rw [timeDilate_apply f hk,norm_smul,smul_eq_mul,norm_mul,Real.norm_of_nonneg hk.le]
  field_simp
  ring

theorem dyadic_moment (f : TimeTest) :
    Tendsto (fun j : ℕ => timeMoment (timeDilate f (2^j))) atTop (𝓝 0) := by
  have h (j : ℕ) := timeDilate_moment f (by positivity : 0 < (2:ℝ)^j)
  simp_rw [h,← inv_pow]
  simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one
    (by norm_num : (0:ℝ) ≤ 2⁻¹) (by norm_num)).mul_const (timeMoment f)

variable {Y : Type*} [NormedAddCommGroup Y] [NormedSpace ℂ Y] [CompleteSpace Y]

theorem timeMoment_error (f : TimeTest) (hm : (∫ t, f t) = 1) {U : ℝ → Y}
    (hu : Integrable (fun t => f t • U t)) (x : Y) (C : ℝ)
    (h : ∀ t : ℝ, ‖U t - x‖ ≤ C * ‖t‖) :
    ‖(∫ t, f t • U t) - x‖ ≤ C * timeMoment f := by
  have e : (∫ t, f t • U t) - x = ∫ t, f t • (U t - x) := by
    simp_rw [smul_sub]
    rw [integral_sub hu (f.integrable.smul_const x),integral_smul_const,hm,one_smul]
  rw [e,timeMoment,← integral_const_mul]
  refine norm_integral_le_of_norm_le ((timeMoment_integrable f).const_mul _) ?_
  filter_upwards with t
  rw [norm_smul]
  exact (mul_le_mul_of_nonneg_left (h t) (norm_nonneg _)).trans_eq (by ring)

variable {D H : Type*} [AddCommGroup D] [Module ℂ D]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H] {E : EnergyPieces D H}

theorem unit_generator_bound {j : ℕ} {A : H →L[ℂ] H} (h : UnitInterval A j) :
    ‖A‖ ≤ 1+(j:ℝ) := by
  have hb : ‖(↑((j:ℝ) + 1/2) : ℂ) • (1 : H →L[ℂ] H)‖ ≤ (j:ℝ)+1/2 := by
    refine (norm_smul (↑((j:ℝ) + 1/2) : ℂ) (1 : H →L[ℂ] H)).trans_le ?_
    rw [Complex.norm_real, Real.norm_of_nonneg (by positivity : 0 ≤ (j:ℝ)+1/2)]
    exact mul_le_of_le_one_right (by positivity) ContinuousLinearMap.norm_id_le
  unfold UnitInterval at h
  linarith [norm_sub_norm_le A ((↑((j:ℝ)+1/2) : ℂ) • (1 : H →L[ℂ] H))]

variable {m : ℕ} {C : ℝ} (T : TimeField E m C)

theorem TimeField.deriv_bound (j k : ℕ) (t : ℝ) :
    ‖timeAction 1 (T.flow j) (T.flow k) (T.block j k t)‖ ≤
      2*C * (1+(j:ℝ)+k)^(m+1) := by
  rw [timeAction_norm _ _ _ _ zero_le_one,one_mul]
  have hl := unit_generator_bound (T.unit j)
  have hr := unit_generator_bound (T.unit k)
  have hu := T.point j k t
  have hc := T.nonneg
  refine (norm_sub_le _ _).trans ((add_le_add
    ((norm_mul_le _ _).trans (mul_le_mul hl hu (norm_nonneg _) (by positivity)))
    ((norm_mul_le _ _).trans (mul_le_mul hu hr (norm_nonneg _) (by positivity)))).trans ?_)
  rw [pow_succ]
  have he : 1+(j:ℝ) + (1+k) ≤ 2*(1+j+k) := by
    linarith [Nat.cast_nonneg (α := ℝ) j,Nat.cast_nonneg (α := ℝ) k]
  linarith [mul_le_mul_of_nonneg_right he (by positivity : 0 ≤ C*(1+(j:ℝ)+k)^m)]

theorem TimeField.shift_bound (j k : ℕ) (s t : ℝ) :
    ‖T.block j k (s+t) - T.block j k s‖ ≤
      2*C * (1+(j:ℝ)+k)^(m+1) * ‖t‖ := by
  have hd (x : ℝ) : HasDerivAt (fun r : ℝ => T.block j k (s+r))
      (timeAction 1 (T.flow j) (T.flow k) (T.block j k (s+x))) x := by
    have h := T.derivative j k (s+x)
    unfold HasLineDerivAt at h
    simp only [smul_eq_mul,mul_one,add_assoc] at h
    have h' : HasDerivAt (fun r => T.block j k (s+(x+r)))
        (timeAction 1 (T.flow j) (T.flow k) (T.block j k (s+x))) (x + -x) := by
      rw [add_neg_cancel]; exact h
    have a := h'.comp_add_const x (-x)
    convert a using 1
    funext r
    rw [show x+(r + -x) = r by ring]
  have h := (convex_univ : Convex ℝ (Set.univ : Set ℝ)).norm_image_sub_le_of_norm_hasDerivWithin_le
    (f := fun r => T.block j k (s+r))
    (f' := fun r => timeAction 1 (T.flow j) (T.flow k) (T.block j k (s+r)))
    (fun x _ => (hd x).hasDerivWithinAt) (fun x _ => T.deriv_bound j k (s+x))
    (Set.mem_univ 0) (Set.mem_univ t)
  simpa only [add_zero,sub_zero] using h

#print axioms XuGap.timeMoment_integrable
#print axioms XuGap.timeMoment_nonneg
#print axioms XuGap.timeDilate_mass
#print axioms XuGap.timeDilate_moment
#print axioms XuGap.dyadic_moment
#print axioms XuGap.timeMoment_error
#print axioms XuGap.unit_generator_bound
#print axioms XuGap.TimeField.deriv_bound
#print axioms XuGap.TimeField.shift_bound

end XuGap

import XuGap.TimeWindow

/-!
# The one-dimensional transfer phase of Xu C.1

In the phase exp(i t (E' - E)) a positive transfer can be moved to
the output and a negative transfer to the input.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

def timePhase (z t : ℝ) : ℂ := Complex.exp ((↑(t*z) : ℂ) * Complex.I)

theorem timePhase_norm (z t : ℝ) : ‖timePhase z t‖ = 1 := by
  simp [timePhase, Complex.norm_exp]

theorem timePhase_cont (z : ℝ) : Continuous (timePhase z) := by
  unfold timePhase
  fun_prop

def timeFreq (f : TimeTest) (z : ℝ) : ℂ := ∫ t, f t * timePhase z t

theorem timeFreq_fourier (f : TimeTest) (z : ℝ) :
    timeFreq f z = (SchwartzMap.fourierTransformCLE ℂ) f (-z/(2*π)) := by
  rw [timeFreq, SchwartzMap.fourierTransformCLE_apply, Real.fourierIntegral_eq]
  apply integral_congr_ae
  filter_upwards with t
  rw [Circle.smul_def, Real.fourierChar_apply,smul_eq_mul, mul_comm (f t),timePhase]
  have hh : ⟪t, -z/(2*π)⟫_ℝ = -z/(2*π) * t := by simp [RCLike.inner_apply]
  have h : 2*π * -(-z/(2*π)*t) = t*z := by field_simp; ring
  rw [hh,h]

theorem timeFreq_ext {f g : TimeTest} (h : ∀ z, timeFreq f z = timeFreq g z) :
    f = g := by
  apply (SchwartzMap.fourierTransformCLE ℂ).injective
  apply SchwartzMap.ext
  intro t
  specialize h (-t*(2*π))
  rw [timeFreq_fourier,timeFreq_fourier,
    show -(-t*(2*π))/(2*π) = t by field_simp] at h
  exact h

theorem timeFreq_add (f g : TimeTest) (z : ℝ) :
    timeFreq (f+g) z = timeFreq f z + timeFreq g z := by
  simp only [timeFreq_fourier, map_add,SchwartzMap.add_apply]

theorem timeFreq_sub (f g : TimeTest) (z : ℝ) :
    timeFreq (f-g) z = timeFreq f z - timeFreq g z := by
  simp only [timeFreq_fourier,map_sub,SchwartzMap.sub_apply]

def timeInverse (g : TimeTest) : TimeTest :=
  (SchwartzMap.fourierTransformCLE ℂ).symm
    (SchwartzMap.compCLMOfContinuousLinearEquiv ℂ
      (LinearEquiv.smulOfNeZero ℝ ℝ (-(2*π)) (neg_ne_zero.mpr (by positivity))).toContinuousLinearEquiv g)

theorem timeInverse_freq (g : TimeTest) (z : ℝ) : timeFreq (timeInverse g) z = g z := by
  rw [timeFreq_fourier,timeInverse,ContinuousLinearEquiv.apply_symm_apply]
  change g (-(2*π) * (-z/(2*π))) = _
  rw [show -(2*π) * (-z/(2*π)) = z by field_simp]

theorem time_change_scale {H : Type*} [NormedAddCommGroup H] [NormedSpace ℝ H]
    (F : ℝ → H) {K : ℝ} (hk : 0 < K) : (∫ t, K • F (K*t)) = ∫ t, F t := by
  rw [integral_smul]
  have h := (volume : Measure ℝ).integral_comp_smul_of_nonneg F K (hR := hk.le)
  simp only [smul_eq_mul, Module.finrank_self, pow_one] at h
  rw [h,smul_inv_smul₀ hk.ne']

theorem timeDilate_freq (f : TimeTest) {K : ℝ} (hk : 0 < K) (z : ℝ) :
    timeFreq (timeDilate f K) z = timeFreq f (z/K) := by
  unfold timeFreq
  rw [← time_change_scale (fun t => f t * timePhase (z/K) t) hk]
  apply integral_congr_ae
  filter_upwards with t
  rw [timeDilate_apply f hk, smul_mul_assoc,timePhase,timePhase,
    show K*t*(z/K) = t*z by field_simp; ring]

#print axioms XuGap.timePhase_norm
#print axioms XuGap.timePhase_cont
#print axioms XuGap.timeFreq_fourier
#print axioms XuGap.timeFreq_ext
#print axioms XuGap.timeFreq_add
#print axioms XuGap.timeFreq_sub
#print axioms XuGap.timeInverse_freq
#print axioms XuGap.time_change_scale
#print axioms XuGap.timeDilate_freq

end XuGap

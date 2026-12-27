import XuGap.ShellSplit
import Mathlib.Analysis.Distribution.FourierSchwartz
import Mathlib.Analysis.Calculus.BumpFunction.FiniteDimension

/-!
# A smooth shell for (7.5), in the phase convention of Xu §5

The Euclidean norm measures transfer, never the Minkowski square. The
argument of Mathlib's Fourier transform is adjusted so the phase of a
positive translation is exp(i k x). The two coordinate measures agree.
-/

noncomputable section
open MeasureTheory Real
open scoped FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

abbrev Momentum := EuclideanSpace ℝ (Fin 4)

def coordinates : Momentum ≃L[ℝ] Spacetime :=
  PiLp.continuousLinearEquiv 2 ℝ (fun _ : Fin 4 => ℝ)

def frequencyCut : ContDiffBump (0 : Momentum) :=
  ⟨1/(2*π), 2/(2*π), by positivity, (div_lt_div_iff_of_pos_right (by positivity)).mpr
    (by norm_num)⟩

def compactSchwartz {f : Momentum → ℂ} (hs : ContDiff ℝ ∞ f) (hc : HasCompactSupport f) :
    SchwartzMap Momentum ℂ where
  toFun := f
  smooth' := hs
  decay' k n := by
    have h : HasCompactSupport (fun x => ‖x‖^k * ‖iteratedFDeriv ℝ n f x‖) :=
      (hc.iteratedFDeriv (𝕜 := ℝ) n).norm.mul_left
    have hi : (n : WithTop ℕ∞) ≤ ∞ := WithTop.coe_le_coe.mpr (le_top : (n : ℕ∞) ≤ ⊤)
    obtain ⟨C,hC⟩ := h.exists_bound_of_continuous
      ((continuous_norm.pow k).mul (hs.continuous_iteratedFDeriv hi).norm)
    exact ⟨C,fun x => (le_trans (le_abs_self _) (hC x))⟩

def transferProfile : SchwartzMap Momentum ℂ :=
  compactSchwartz (f := fun k => (frequencyCut k : ℂ))
    (Complex.ofRealCLM.contDiff.comp (frequencyCut.contDiff (n := ⊤)))
    (frequencyCut.hasCompactSupport.comp_left (g := Complex.ofReal) (by simp))

def transferKernel : SchwartzMap Momentum ℂ :=
  (SchwartzMap.fourierTransformCLE ℂ).symm transferProfile

def kernel : SchwartzMap Spacetime ℂ :=
  SchwartzMap.compCLMOfContinuousLinearEquiv ℂ coordinates.symm transferKernel

theorem kernel_coordinates (x : Momentum) : kernel (coordinates x) = transferKernel x := by
  change transferKernel (coordinates.symm (coordinates x)) = _
  rw [ContinuousLinearEquiv.symm_apply_apply]

theorem kernel_transform (w : Momentum) :
    𝓕 (⇑transferKernel) w = (frequencyCut w : ℂ) := by
  rw [← SchwartzMap.fourierTransformCLE_apply ℂ]
  change (SchwartzMap.fourierTransformCLE ℂ) ((SchwartzMap.fourierTransformCLE ℂ).symm
    transferProfile) w = _
  rw [ContinuousLinearEquiv.apply_symm_apply]
  rfl

theorem kernel_integral :
    ∫ x, kernel x = 1 := by
  have hz : frequencyCut 0 = 1 := frequencyCut.one_of_mem_closedBall
    (Metric.mem_closedBall_self frequencyCut.rIn_pos.le)
  rw [← (EuclideanSpace.volume_preserving_measurableEquiv (Fin 4)).integral_comp' (⇑kernel)]
  change (∫ x : Momentum, kernel (coordinates x)) = 1
  simp_rw [kernel_coordinates]
  have h := kernel_transform 0
  simpa [Real.fourierIntegral_eq, hz] using h

def unitCut : LowPass where
  f := kernel
  cont := kernel.continuous
  integrable := kernel.integrable
  mass := kernel_integral
  first := by
    simpa only [pow_one, mul_comm] using kernel.integrable_pow_mul volume 1

theorem kernel_direction (v : Spacetime) :
    ∃ df : Spacetime → ℂ, Integrable df ∧ ∀ x, HasLineDerivAt ℝ unitCut.f (df x) x v := by
  refine ⟨SchwartzMap.pderivCLM ℂ v kernel,SchwartzMap.integrable _,?_⟩
  intro x
  rw [SchwartzMap.pderivCLM_apply]
  exact kernel.differentiableAt.hasFDerivAt.hasLineDerivAt v

def multiplier (k : Momentum) : ℂ := (frequencyCut ((-(2*π)⁻¹) • k) : ℂ)

theorem transfer_phase (k : Momentum) (R : ℝ) :
    (∫ x, unitCut.f x * Complex.exp ((↑⟪coordinates.symm (R • x), k⟫_ℝ : ℂ) * Complex.I))
      = multiplier (R • k) := by
  rw [← (EuclideanSpace.volume_preserving_measurableEquiv (Fin 4)).integral_comp'
         (fun x => unitCut.f x * Complex.exp
           ((↑⟪coordinates.symm (R • x), k⟫_ℝ : ℂ) * Complex.I))]
  unfold multiplier
  rw [← kernel_transform, Real.fourierIntegral_eq]
  apply integral_congr_ae
  filter_upwards with x
  change kernel (coordinates x) * Complex.exp
    ((↑⟪coordinates.symm (R • coordinates x), k⟫_ℝ : ℂ) * Complex.I) = _
  rw [kernel_coordinates, map_smul, ContinuousLinearEquiv.symm_apply_apply, real_inner_smul_left,
    real_inner_smul_right, real_inner_smul_right, Circle.smul_def, Real.fourierChar_apply,
    smul_eq_mul, mul_comm (transferKernel x)]
  have h (z : ℝ) : 2 * π * -(-(2*π)⁻¹ * (R*z)) = R*z := by
    field_simp [Real.pi_ne_zero]
  rw [h]

theorem multiplier_plateau (k : Momentum) (hk : ‖k‖ ≤ 1) : multiplier k = 1 := by
  have h : ‖(-(2*π)⁻¹) • k‖ ≤ 1/(2*π) := by
    rw [norm_smul, norm_neg, Real.norm_of_nonneg (by positivity : 0 ≤ (2*π)⁻¹), one_div]
    exact mul_le_of_le_one_right (by positivity) hk
  unfold multiplier
  rw [frequencyCut.one_of_mem_closedBall (by rw [Metric.mem_closedBall, dist_zero_right]; exact h)]
  simp

theorem multiplier_outside (k : Momentum) (hk : 2 ≤ ‖k‖) : multiplier k = 0 := by
  have h : 2/(2*π) ≤ ‖(-(2*π)⁻¹) • k‖ := by
    rw [norm_smul, norm_neg, Real.norm_of_nonneg (by positivity : 0 ≤ (2*π)⁻¹),
      div_eq_mul_inv, mul_comm]
    exact mul_le_mul_of_nonneg_left hk (by positivity)
  unfold multiplier
  rw [frequencyCut.zero_of_le_dist (by rw [dist_zero_right]; exact h)]
  simp

theorem shell_support {E : ℝ} (he : 0 < E) (m : ℕ) (k : Momentum)
    (hout : ‖k‖ ≤ E / 2^(2*(m+1)) ∨ 2 * (E / 2^(2*m)) ≤ ‖k‖) :
    multiplier (shellRadius E m • k) - multiplier (shellRadius E (m+1) • k) = 0 := by
  have h0 (j : ℕ) : 0 < shellRadius E j := by unfold shellRadius; positivity
  have hn (j : ℕ) : ‖shellRadius E j • k‖ = shellRadius E j * ‖k‖ := by
    rw [norm_smul, Real.norm_of_nonneg (h0 j).le]
  have hm : shellRadius E m ≤ shellRadius E (m+1) := by
    unfold shellRadius
    gcongr
    · norm_num
    · omega
  have hle : ‖shellRadius E m • k‖ ≤ ‖shellRadius E (m+1) • k‖ := by
    rw [hn, hn]; gcongr
  rcases hout with ht | ht
  · have h : ‖shellRadius E (m+1) • k‖ ≤ 1 := by
      rw [hn, shellRadius, div_mul_eq_mul_div, div_le_iff₀ he, one_mul, mul_comm]
      exact (le_div_iff₀ (by positivity)).mp ht
    rw [multiplier_plateau _ (hle.trans h), multiplier_plateau _ h, sub_self]
  · have h : 2 ≤ ‖shellRadius E m • k‖ := by
      rw [hn, shellRadius, div_mul_eq_mul_div, le_div_iff₀ he, mul_comm (2^(2*m):ℝ)]
      rw [← mul_div_assoc] at ht
      exact (div_le_iff₀ (by positivity)).mp ht
    rw [multiplier_outside _ h, multiplier_outside _ (h.trans hle), sub_self]

theorem smooth_multiplier : ContDiff ℝ ∞ multiplier := by
  have h : ContDiff ℝ ∞ (fun k : Momentum => (-(2*π)⁻¹) • k) :=
    contDiff_const.smul contDiff_id
  exact Complex.ofRealCLM.contDiff.comp ((frequencyCut.contDiff (n := ⊤)).comp h)

#print axioms XuGap.shell_support
#print axioms XuGap.smooth_multiplier
#print axioms XuGap.kernel_coordinates
#print axioms XuGap.kernel_transform
#print axioms XuGap.kernel_integral
#print axioms XuGap.kernel_direction
#print axioms XuGap.transfer_phase
#print axioms XuGap.multiplier_plateau
#print axioms XuGap.multiplier_outside

end XuGap

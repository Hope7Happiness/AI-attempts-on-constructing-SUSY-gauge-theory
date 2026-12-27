import XuGap.ScaledField

/-!
# The norm cost of transfer cutoffs, derivatives and division on a patch

The inverse Fourier kernel stays in its original coordinates. The
adjoint linear rescaling acts on the translation argument. Thus the
estimate remains valid even if the linear map is singular.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped InnerProductSpace SchwartzMap FourierTransform ENat ContDiff
namespace XuGap

def inverseKernel (g : 𝓢(Momentum, ℂ)) : 𝓢(Momentum, ℂ) :=
  (SchwartzMap.fourierTransformCLE ℂ).symm g

def translateBy (L : Momentum →L[ℝ] Momentum) (x : Momentum) : Momentum :=
  (-(2*π)) • (ContinuousLinearMap.adjoint L) x

theorem rescaled_phase (g : 𝓢(Momentum, ℂ)) (L : Momentum →L[ℝ] Momentum) (k : Momentum) :
    (∫ x, inverseKernel g x * Complex.exp
      ((↑⟪translateBy L x,k⟫_ℝ : ℂ) * Complex.I)) = g (L k) := by
  have h : 𝓕 (⇑(inverseKernel g)) (L k) = g (L k) := by
    rw [← SchwartzMap.fourierTransformCLE_apply ℂ, inverseKernel,
      ContinuousLinearEquiv.apply_symm_apply]
  rw [← h, Real.fourierIntegral_eq]
  apply integral_congr_ae
  filter_upwards with x
  rw [translateBy,real_inner_smul_left,ContinuousLinearMap.adjoint_inner_left,
    Circle.smul_def,Real.fourierChar_apply,smul_eq_mul,mul_comm (inverseKernel g x)]
  congr 2
  push_cast
  ring

variable {Y : Type*} [NormedAddCommGroup Y] [NormedSpace ℂ Y]

theorem patch_cost (g : 𝓢(Momentum, ℂ)) (L : Momentum →L[ℝ] Momentum)
    {A : Momentum → Y} {M : ℝ} (ha : Continuous A) (hm : ∀ x, ‖A x‖ ≤ M) :
    Integrable (fun x => inverseKernel g x • A (translateBy L x)) ∧
    ‖∫ x, inverseKernel g x • A (translateBy L x)‖ ≤ (∫ x, ‖inverseKernel g x‖) * M :=
  ⟨smear_integrable volume (inverseKernel g)
    (ha.comp (continuous_const.smul (ContinuousLinearMap.adjoint L).continuous))
    (fun _ => hm _), convolution_L1 volume _ (inverseKernel g).integrable (fun _ => hm _)⟩

theorem patch_reciprocal {χ : Momentum → ℂ} (hs : ContDiff ℝ ∞ χ)
    (h : Momentum →L[ℝ] ℝ) (hn : ∀ k ∈ tsupport χ, h k ≠ 0) :
    ContDiff ℝ ∞ (fun k => χ k * (h k : ℂ)⁻¹) := by
  rw [contDiff_iff_contDiffAt]
  intro k
  by_cases hk : k ∈ tsupport χ
  · have hh : ContDiff ℝ ∞ (fun k => (h k : ℂ)) := Complex.ofRealCLM.contDiff.comp h.contDiff
    exact hs.contDiffAt.mul (hh.contDiffAt.inv (by
      change (↑(h k) : ℂ) ≠ 0
      exact_mod_cast hn k hk))
  · apply (contDiffAt_const (c := (0 : ℂ))).congr_of_eventuallyEq
    filter_upwards [(isClosed_tsupport χ).isOpen_compl.mem_nhds hk] with x hx
    have hz : χ x = 0 := Classical.byContradiction fun hne =>
      hx (subset_closure (s := Function.support χ) hne)
    rw [hz,zero_mul]

/-- The inverse is applied only after restriction to a smooth compact patch. -/
theorem patch_kernels {χ : Momentum → ℂ} (hs : ContDiff ℝ ∞ χ) (hc : HasCompactSupport χ)
    (h : Momentum →L[ℝ] ℝ) (hn : ∀ k ∈ tsupport χ, h k ≠ 0) :
    ∃ g d : 𝓢(Momentum, ℂ), ∀ τ : ℝ, 0 < τ → ∀ k : Momentum,
      (↑τ : ℂ) * g (τ⁻¹ • k) = χ (τ⁻¹ • k) * (h k : ℂ) ∧
      (↑τ : ℂ)⁻¹ * d (τ⁻¹ • k) = χ (τ⁻¹ • k) * (h k : ℂ)⁻¹ := by
  have hh : ContDiff ℝ ∞ (fun k => (h k : ℂ)) := Complex.ofRealCLM.contDiff.comp h.contDiff
  refine ⟨compactSchwartz (hs.mul hh) hc.mul_right,
    compactSchwartz (patch_reciprocal hs h hn) hc.mul_right,?_⟩
  intro τ ht k
  change (↑τ : ℂ) * (χ _ * (↑(h (τ⁻¹ • k)) : ℂ)) = _ ∧
    (↑τ : ℂ)⁻¹ * (χ _ * (↑(h (τ⁻¹ • k)) : ℂ)⁻¹) = _
  rw [map_smul, smul_eq_mul, Complex.ofReal_mul, Complex.ofReal_inv,
    mul_inv_rev,inv_inv]
  have hp : (↑τ : ℂ) ≠ 0 := by exact_mod_cast ht.ne'
  constructor <;> field_simp

/-- A derivative on the whole shell costs one power of the radius,
including at zeros of the component. Only division requires a patch. -/
theorem shell_derivative {χ : Momentum → ℂ} (hs : ContDiff ℝ ∞ χ) (hc : HasCompactSupport χ)
    (h : Momentum →L[ℝ] ℝ) :
    ∃ g : 𝓢(Momentum, ℂ), ∀ τ : ℝ, 0 < τ →
      (∀ k, (↑τ : ℂ) * g (τ⁻¹ • k) = χ (τ⁻¹ • k) * (h k : ℂ)) ∧
      ∀ (A : Momentum → Y) (M : ℝ), Continuous A → (∀ x, ‖A x‖ ≤ M) →
        ‖(↑τ : ℂ) • (∫ x, inverseKernel g x •
          A (translateBy (τ⁻¹ • ContinuousLinearMap.id ℝ Momentum) x))‖ ≤
          τ * ((∫ x, ‖inverseKernel g x‖) * M) := by
  have hh : ContDiff ℝ ∞ (fun k => (h k : ℂ)) := Complex.ofRealCLM.contDiff.comp h.contDiff
  refine ⟨compactSchwartz (hs.mul hh) hc.mul_right,?_⟩
  intro τ ht
  constructor
  · intro k
    change (↑τ : ℂ) * (χ _ * (↑(h (τ⁻¹ • k)) : ℂ)) = _
    rw [map_smul, smul_eq_mul, Complex.ofReal_mul, Complex.ofReal_inv]
    have hp : (↑τ : ℂ) ≠ 0 := by exact_mod_cast ht.ne'
    field_simp
  · intro A M ha hm
    rw [norm_smul, Complex.norm_real, Real.norm_of_nonneg ht.le]
    exact mul_le_mul_of_nonneg_left (patch_cost _ _ ha hm).2 ht.le

theorem inverse_cost (g : 𝓢(Momentum, ℂ)) {τ : ℝ} (ht : 0 < τ)
    {A : Momentum → Y} {M : ℝ} (ha : Continuous A) (hm : ∀ x, ‖A x‖ ≤ M) :
    ‖(↑τ : ℂ)⁻¹ • (∫ x, inverseKernel g x •
        A (translateBy (τ⁻¹ • ContinuousLinearMap.id ℝ Momentum) x))‖ ≤
      τ⁻¹ * ((∫ x, ‖inverseKernel g x‖) * M) := by
  rw [norm_smul, norm_inv, Complex.norm_real, Real.norm_of_nonneg ht.le]
  exact mul_le_mul_of_nonneg_left (patch_cost _ _ ha hm).2 (inv_nonneg.mpr ht.le)

#print axioms XuGap.shell_derivative
#print axioms XuGap.inverse_cost
#print axioms XuGap.rescaled_phase
#print axioms XuGap.patch_cost
#print axioms XuGap.patch_reciprocal
#print axioms XuGap.patch_kernels

end XuGap

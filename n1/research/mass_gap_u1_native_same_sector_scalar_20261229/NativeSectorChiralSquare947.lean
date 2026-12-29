import Mathlib.Analysis.InnerProductSpace.Continuous
import Mathlib.Analysis.Complex.Basic
import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap

namespace XuGap.NativeSectorChiralSquare947
noncomputable section
open Filter MeasureTheory
open scoped Topology InnerProductSpace ComplexConjugate

variable {Λ H : Type*} [MeasurableSpace Λ]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- The actual central test in the original Sectors proof is
z=conj(v²-ξ). No separate sectorwise collision limit is required. -/
def chiralTest (v : Λ → ℂ) (ξ : ℂ) : Λ → ℂ := fun t => conj (v t ^ 2 - ξ)

theorem chiralTest_bounded (v : Λ → ℂ) (ξ : ℂ) (K : ℝ) (μ : Measure Λ)
    (hv : ∀ᵐ t ∂μ, ‖v t‖ ≤ K) :
    ∀ᵐ t ∂μ, ‖chiralTest v ξ t‖ ≤ K^2 + ‖ξ‖ := by
  filter_upwards [hv] with t ht
  simp only [chiralTest, Complex.norm_conj]
  calc
    ‖v t ^ 2 - ξ‖ ≤ ‖v t ^ 2‖ + ‖ξ‖ := norm_sub_le _ _
    _ = ‖v t‖^2 + ‖ξ‖ := by rw [norm_pow]
    _ ≤ _ := add_le_add_right (pow_le_pow_left₀ (norm_nonneg _) ht 2) _

/-- Ring(4) is on the common A Hilbert space. Test it against the
specific central vector (conj(v²-ξ))† Ω; Sectors(13) and the proof of
(6) give its exact pairing with the chiral word and the q word.
The one actual sector measure is retained. -/
theorem actual_sector_square
    (μ : Measure Λ) [IsFiniteMeasure μ] (v : Λ → ℂ) (ξ : ℂ)
    (hv : AEMeasurable v μ) (K : ℝ)
    (hBound : ∀ᵐ t ∂μ, ‖v t‖ ≤ K)
    (test Ω : H) (Φ qY : ℕ → H)
    (hRing : Tendsto (fun n => Φ n - ξ • Ω - qY n) atTop (𝓝 (0 : H)))
    (hPair : ∀ᶠ n in atTop, ⟪test, Φ n⟫_ℂ =
      ∫ t, chiralTest v ξ t * v t^2 ∂μ)
    (hVac : ⟪test, Ω⟫_ℂ = ∫ t, chiralTest v ξ t ∂μ)
    (hCharge : ∀ᶠ n in atTop, ⟪test,qY n⟫_ℂ = 0) :
    ∀ᵐ t ∂μ, v t ^ 2 = ξ := by
  let z := chiralTest v ξ
  have hz : AEMeasurable z μ := Complex.continuous_conj.measurable.comp_aemeasurable ((hv.pow_const 2).sub aemeasurable_const)
  have hb := chiralTest_bounded v ξ K μ hBound
  have hzi : Integrable z μ := (integrable_const (K^2 + ‖ξ‖)).mono' hz.aestronglyMeasurable hb
  have hmul : Integrable (fun t => z t * v t^2) μ := by
    refine (integrable_const ((K^2 + ‖ξ‖)*K^2)).mono' (hz.mul (hv.pow_const 2)).aestronglyMeasurable ?_
    filter_upwards [hb,hBound] with t hzt hvt
    rw [norm_mul,norm_pow]
    exact mul_le_mul hzt (pow_le_pow_left₀ (norm_nonneg _) hvt 2)
      (pow_nonneg (norm_nonneg _) _) (by positivity)
  have hconst : Tendsto (fun _ : ℕ =>
      (∫ t, z t * (v t^2 - ξ) ∂μ)) atTop (𝓝 0) := by
    have hc : Continuous (fun x : H => ⟪test,x⟫_ℂ) := continuous_const.inner continuous_id
    have h := hc.tendsto (0 : H)
    have hlim : Tendsto (fun n => ⟪test, Φ n - ξ • Ω - qY n⟫_ℂ) atTop (𝓝 0) := by
      simpa only [Function.comp_def,inner_zero_right] using h.comp hRing
    apply hlim.congr'
    filter_upwards [hPair,hCharge] with n hn hq
    rw [inner_sub_right,inner_sub_right,inner_smul_right,hn,hVac,hq,sub_zero]
    change (∫ t, z t * v t^2 ∂μ) - ξ * (∫ t, z t ∂μ) = _
    simp_rw [mul_sub]
    rw [integral_sub hmul (hzi.mul_const ξ),integral_mul_const,mul_comm ξ]
  have hi : (∫ t, z t * (v t^2 - ξ) ∂μ) = 0 :=
    tendsto_nhds_unique tendsto_const_nhds hconst
  have hi' : Integrable (fun t => z t * (v t^2 - ξ)) μ := by
    simpa only [mul_sub] using hmul.sub (hzi.mul_const ξ)
  have hsq : Integrable (fun t => Complex.normSq (v t^2 - ξ)) μ := by
    have hre := hi'.re
    simpa only [z,chiralTest,←Complex.normSq_eq_conj_mul_self,RCLike.re_to_complex,Complex.ofReal_re] using hre
  have hzero : (∫ t, Complex.normSq (v t^2 - ξ) ∂μ) = 0 := by
    have hre := integral_re hi'
    rw [hi] at hre
    simpa only [z,chiralTest,←Complex.normSq_eq_conj_mul_self,RCLike.re_to_complex,Complex.ofReal_re,map_zero] using hre
  have hae := (integral_eq_zero_iff_of_nonneg (fun t => Complex.normSq_nonneg _) hsq).mp hzero
  filter_upwards [hae] with t ht
  exact sub_eq_zero.mp (Complex.normSq_eq_zero.mp ht)

theorem actual_sector_nonzero
    (μ : Measure Λ) (v : Λ → ℂ) (ξ : ℂ)
    (hξ : 0 < ξ.re) (h : ∀ᵐ t ∂μ, v t^2 = ξ) :
    ∀ᵐ t ∂μ, v t ≠ 0 := by
  filter_upwards [h] with t ht
  intro hz
  rw [hz,zero_pow (by decide : (2:ℕ) ≠ 0)] at ht
  rw [←ht] at hξ
  simp at hξ

end
end XuGap.NativeSectorChiralSquare947
#print axioms XuGap.NativeSectorChiralSquare947.chiralTest_bounded
#print axioms XuGap.NativeSectorChiralSquare947.actual_sector_square
#print axioms XuGap.NativeSectorChiralSquare947.actual_sector_nonzero


import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.MeasureTheory.Measure.Real
import Mathlib.Tactic.Linarith
noncomputable section
open MeasureTheory Filter Topology Set
namespace XuGap
variable {I:Type*} [MeasurableSpace I] (μ:Measure I) [IsFiniteMeasure μ]

/-- Narrow a.e. odd-fiber step in Sectors(14). No simultaneous full
Gram injectivity and no subsequence is needed: the common-zero event
has measure zero from the one scalar squared-error limit.
The input limit must come from the actual two/four-field Short rows. -/
theorem actualGroundOddVariance_nonzeroAE (a:ℕ→I→ℝ) (c:ℝ)
    (hc:0<c) (hm:∀ n,Measurable (a n))
    (hi:∀ n,Integrable (fun x=>(a n x-c)^2) μ)
    (hlim:Tendsto (fun n=>∫ x,(a n x-c)^2 ∂μ) atTop (𝓝 0)):
    ∀ᵐ x ∂μ, ∃ n,a n x≠0 := by
  classical
  let Z:Set I:={x|∀ n,a n x=0}
  have hZ:MeasurableSet Z:=by
    have he:Z=⋂ n,{x|a n x=0}:=by ext x; simp [Z]
    rw [he]
    exact MeasurableSet.iInter fun n=>(hm n) (measurableSet_singleton 0)
  have hb(n:ℕ):μ.real Z*c^2≤∫ x,(a n x-c)^2 ∂μ:=by
    have hx:Integrable (Z.indicator (fun _:I=>c^2)) μ:=
      (integrable_const (c^2)).indicator hZ
    have hd:∀ x,Z.indicator (fun _:I=>c^2) x≤(a n x-c)^2:=by
      intro x
      by_cases h:x∈Z
      · rw [indicator_of_mem h,(show a n x=0 from h n)]
        ring_nf
        exact le_rfl
      · rw [indicator_of_not_mem h]
        exact sq_nonneg _
    have he:=integral_mono hx (hi n) hd
    rwa [integral_indicator_const _ hZ,smul_eq_mul] at he
  have hnon:μ.real Z≥0:=ENNReal.toReal_nonneg
  have hz:μ.real Z=0:=by
    have hle:μ.real Z*c^2≤0:=ge_of_tendsto hlim (Eventually.of_forall hb)
    have hmul:μ.real Z*c^2=0:=le_antisymm hle (mul_nonneg hnon (sq_nonneg c))
    exact (mul_eq_zero.mp hmul).resolve_right (pow_ne_zero _ (ne_of_gt hc))
  have hz':μ Z=0:=(measureReal_eq_zero_iff (measure_ne_top μ Z)).mp hz
  apply ae_iff.mpr
  simpa [Z,not_exists] using hz'

#print axioms XuGap.actualGroundOddVariance_nonzeroAE
end XuGap

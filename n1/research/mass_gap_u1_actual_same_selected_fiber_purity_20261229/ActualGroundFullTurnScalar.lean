import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
noncomputable section
open MeasureTheory Filter
namespace XuGap

/-- Scalar part of Sectors Theorem 1, equation (8), on the spectral
measure of the actual boost generator. Full turn with odd sign
has no nonzero spectral vector. The full turn itself is a
separate Euclidean word continuation premise. -/
theorem actualGroundFullTurn_odd (μ : Measure ℝ)
    (hInt : Integrable (fun s:ℝ=>(Real.exp (-(2*Real.pi)*s)+1)^2) μ)
    (h : ∫ s,(Real.exp (-(2*Real.pi)*s)+1)^2 ∂μ=0) : μ=0 := by
  have hz := (integral_eq_zero_iff_of_nonneg
    (fun s:ℝ=>sq_nonneg (Real.exp (-(2*Real.pi)*s)+1)) hInt).mp h
  have hfalse : ∀ᵐ s ∂μ, False := by
    filter_upwards [hz] with s hs
    have he : 0 < Real.exp (-(2*Real.pi)*s)+1 := by
      linarith [Real.exp_pos (-(2*Real.pi)*s)]
    have hh := sq_pos_of_pos he
    change (Real.exp (-(2*Real.pi)*s)+1)^2=0 at hs
    linarith
  have hnull := ae_iff.mp hfalse
  apply Measure.measure_univ_eq_zero.mp
  simpa using hnull

/-- Even full turn leaves the actual boost spectral measure
concentrated at zero; no spectral gap or isolated eigenvalue. -/
theorem actualGroundFullTurn_even (μ : Measure ℝ)
    (hInt : Integrable (fun s:ℝ=>(Real.exp (-(2*Real.pi)*s)-1)^2) μ)
    (h : ∫ s,(Real.exp (-(2*Real.pi)*s)-1)^2 ∂μ=0) :
    ∀ᵐ s ∂μ, s=0 := by
  have hz := (integral_eq_zero_iff_of_nonneg
    (fun s:ℝ=>sq_nonneg (Real.exp (-(2*Real.pi)*s)-1)) hInt).mp h
  filter_upwards [hz] with s hs
  change (Real.exp (-(2*Real.pi)*s)-1)^2=0 at hs
  have he : Real.exp (-(2*Real.pi)*s)=1 :=
    sub_eq_zero.mp (sq_eq_zero_iff.mp hs)
  have hg : -(2*Real.pi)*s=0 := Real.exp_injective (he.trans Real.exp_zero.symm)
  exact (mul_eq_zero.mp hg).resolve_left (by linarith [Real.pi_pos])

#print axioms XuGap.actualGroundFullTurn_odd
#print axioms XuGap.actualGroundFullTurn_even
end XuGap

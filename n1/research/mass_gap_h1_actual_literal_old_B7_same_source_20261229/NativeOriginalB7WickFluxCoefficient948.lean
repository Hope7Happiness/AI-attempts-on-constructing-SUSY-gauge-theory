import XuGap.NativeOriginalB7WickVelocity948

noncomputable section
open scoped BigOperators ComplexConjugate
namespace XuGap.NativeOriginalB7WickCartan947

/-- This coefficient expands the full symmetric spin stress flux
on the actual Cartesian Wick derivative and coordinate slots.
The field/stress normalization is a separate physical source. -/
def wickStressFluxCoeff (μ ν ρ l : Fin 4) : ℂ :=
  ∑ a : SpinSlot, ∑ b : SpinSlot, ∑ c : SpinSlot,
    wickA a l * contractedMetric a b * wickA b ν *
      (wickA c μ * leftEigen c.1 * wickX c ρ)

theorem wickStressFluxCoeff_read (μ ν ρ l : Fin 4) :
    wickStressFluxCoeff μ ν ρ l = (if l=ν then -2 else 0) * wickVelocity μ ρ := by
  unfold wickStressFluxCoeff
  simp_rw [← Finset.mul_sum]
  change (∑ a : SpinSlot, ∑ b : SpinSlot, (wickA a l * contractedMetric a b * wickA b ν) * wickVelocity μ ρ) = _
  simp_rw [← Finset.sum_mul]
  rw [wickA_metric]

#print axioms XuGap.NativeOriginalB7WickCartan947.wickStressFluxCoeff_read
end XuGap.NativeOriginalB7WickCartan947

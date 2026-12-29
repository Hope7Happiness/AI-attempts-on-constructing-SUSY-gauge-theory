import XuGap.NativeOriginalB7WickMetric947
import XuGap.LeftCartan

noncomputable section
open scoped BigOperators ComplexConjugate
namespace XuGap.NativeOriginalB7WickCartan947

/-- Cartesian velocity obtained by contracting the actual left Cartan
on the physical Wick derivative-coordinate dual pair. -/
def wickVelocity (μ ν : Fin 4) : ℂ :=
  ∑ a : SpinSlot, wickA a μ * leftEigen a.1 * wickX a ν

theorem wickVelocity_read (μ ν : Fin 4) :
    wickVelocity μ ν =
      if (μ=0 ∧ ν=3) ∨ (μ=1 ∧ ν=2) then Complex.I/2
      else if (μ=3 ∧ ν=0) ∨ (μ=2 ∧ ν=1) then -Complex.I/2
      else 0 := by
  fin_cases μ <;> fin_cases ν <;>
    simp [wickVelocity,wickA,wickX,pauliEntry,wickPhase,leftEigen,entryWeight,
      Fintype.sum_prod_type,Fin.sum_univ_two,Complex.inv_I] <;>
    norm_num <;> ring_nf

#print axioms XuGap.NativeOriginalB7WickCartan947.wickVelocity_read
end XuGap.NativeOriginalB7WickCartan947

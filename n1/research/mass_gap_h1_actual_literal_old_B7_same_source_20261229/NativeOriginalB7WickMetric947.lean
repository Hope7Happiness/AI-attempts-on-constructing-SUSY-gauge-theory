import D4Bridge.WickCoordinates
import XuGap.HookStress

noncomputable section
open scoped BigOperators ComplexConjugate
namespace XuGap.NativeOriginalB7WickCartan947
open NativeSchwartz

/-- Literal coefficient of the physical spin derivative in the chosen
Wick coordinate. This reads the official Pauli and phase, not a second
choice of matrices. -/
def wickA (a : SpinSlot) (μ : Fin 4) : ℂ :=
  pauliEntry (fun k : Fin 4 => if k=μ then (wickPhase k)⁻¹ else 0) a.1 a.2

/-- Literal transposed, half-normalized coordinate coefficients of
WickCoordinates.wickCoordinate. -/
def wickX (a : SpinSlot) (μ : Fin 4) : ℂ :=
  (1/2:ℂ) * pauliEntry (fun k : Fin 4 => if k=μ then wickPhase k else 0) a.2 a.1

def contractedMetric (a b : SpinSlot) : ℂ :=
  spinEps a.1 b.1 * spinEps a.2 b.2

/-- No Hermitian conjugation: the derivative-coordinate pairing is dual. -/
theorem wickA_X (μ ν : Fin 4) :
    ∑ a : SpinSlot, wickA a μ * wickX a ν = if μ=ν then 1 else 0 := by
  fin_cases μ <;> fin_cases ν <;>
    simp [wickA,wickX,pauliEntry,wickPhase,Fintype.sum_prod_type,
      Fin.sum_univ_two,Complex.I_mul_I,Complex.inv_I] <;> norm_num <;> ring_nf <;> norm_num [pow_two,Complex.I_mul_I]

/-- Both spin epsilon contractions give the Euclidean negative metric
with the exact factor two and the same Wick time convention. -/
theorem wickA_metric (μ ν : Fin 4) :
    ∑ a : SpinSlot, ∑ b : SpinSlot,
      wickA a μ * contractedMetric a b * wickA b ν =
      if μ=ν then -2 else 0 := by
  fin_cases μ <;> fin_cases ν <;>
    simp [wickA,contractedMetric,spinEps,pauliEntry,wickPhase,
      Fintype.sum_prod_type,Fin.sum_univ_two,Complex.I_mul_I,Complex.inv_I] <;>
    norm_num


#print axioms XuGap.NativeOriginalB7WickCartan947.wickA_X
#print axioms XuGap.NativeOriginalB7WickCartan947.wickA_metric
end XuGap.NativeOriginalB7WickCartan947

import TopGauge

/-!
# From point evaluations to a volume bound for the inverse square sum
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
variable {n m k r K : ℕ} {P : Submodule ℂ (Fields n)}
variable {u v w t : Fields n} {f g : Site n → ℝ}

variable [NeZero n] {U : Config n} {B D β : ℝ} {s : Selection}
variable {d : Band U B} {T : BandSlope d}
open Matrix
variable {Z : Reading d m} {c : ℝ}
variable {C : ℝ}

omit [NeZero n] in
theorem coordinates_sum (v : Fin m → ℂ) : (∑ j, v j • (Pi.single j 1 : Fin m → ℂ)) = v := by
  ext i
  simp [Finset.sum_apply,Pi.single_apply]

theorem reading_coordinates (o : Ordered Z) (v : Fin m → ℂ) :
    ‖Z.R v‖^2 = ∑ i, ‖v i‖^2 := by
  apply Complex.ofReal_injective
  have e : ⟪Z.R v,Z.R v⟫_ℂ = (‖Z.R v‖:ℂ)^2 := inner_self_eq_norm_sq_to_K _
  rw [Complex.ofReal_pow,←e,Complex.ofReal_sum]
  conv_lhs => lhs; rw [← coordinates_sum v,map_sum]
  rw [sum_inner]
  apply sum_congr rfl
  intro i _
  rw [map_smul,inner_smul_left,o.coordinate,←Complex.normSq_eq_conj_mul_self,Complex.sq_norm]

omit [NeZero n] in
theorem slot_expansion (A : (Fin m → ℂ) →ₗ[ℂ] Fields n) (i : Slot n) (v : Fin m → ℂ) :
    flatten n (A v) i = ∑ j, v j*flatten n (A (Pi.single j 1)) i := by
  conv_lhs => rw [← coordinates_sum v]
  simp [map_sum,Finset.sum_apply]

theorem inverse_row (o : Ordered Z) (A : (Fin m → ℂ) →ₗ[ℂ] Fields n)
    (b : ∀ v i, ‖flatten n (A v) i‖ ≤ C*‖Z.R v‖) (i : Slot n) :
    ∑ j, ‖flatten n (A (Pi.single j 1)) i‖^2 ≤ C^2 := by
  let v := fun j => conj (flatten n (A (Pi.single j 1)) i)
  have y : ‖Z.R v‖^2 = ∑ j, ‖flatten n (A (Pi.single j 1)) i‖^2 := by
    rw [reading_coordinates o]
    simp only [v,Complex.norm_conj]
  have e : flatten n (A v) i = (↑(‖Z.R v‖^2) : ℂ) := by
    rw [y,slot_expansion,Complex.ofReal_sum]
    simp only [v,←Complex.normSq_eq_conj_mul_self,Complex.sq_norm]
  have p := b v i
  rw [e,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (sq_nonneg _)] at p
  rw [←y]
  nlinarith only [p,sq_nonneg (C - ‖Z.R v‖)]

theorem inverse_volume (o : Ordered Z) (A : (Fin m → ℂ) →ₗ[ℂ] Fields n)
    (b : ∀ v i, ‖flatten n (A v) i‖ ≤ C*‖Z.R v‖) :
    ∑ j, ‖A (Pi.single j 1)‖^2 ≤ 12*(n:ℝ)^4 * C^2 := by
  simp_rw [flatten_norm_sq]
  rw [Finset.sum_comm]
  refine (Finset.sum_le_sum fun i _ => inverse_row o A b i).trans_eq ?_
  have a : Fintype.card (Slot n) = 12*n^4 := by simp [Slot,Site]; ring
  rw [Finset.sum_const,Finset.card_univ,a,nsmul_eq_mul]
  push_cast
  rfl

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.coordinates_sum
#print axioms XuGap.MagneticGrid.reading_coordinates
#print axioms XuGap.MagneticGrid.slot_expansion
#print axioms XuGap.MagneticGrid.inverse_row
#print axioms XuGap.MagneticGrid.inverse_volume

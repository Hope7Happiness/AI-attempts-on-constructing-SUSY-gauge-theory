import PairEntries

/-!
# Volume independent two-source estimate for the signed microscopic reading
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

theorem pair_bound_real (U : Config n) {C R : ℝ} (p : ∀ x, |f x| ≤ C)
    (q : ∀ x, |g x| ≤ R) (c : ℝ) :
    ‖barePair (plusKet n) (fineKet U) f g c‖ ≤ c^2*(C*R*(2*fourWeight U)) := by
  rw [reading_sum,Complex.norm_real,Real.norm_eq_abs,abs_mul,abs_of_nonneg (sq_nonneg _),
    ←sum_pairEntry]
  refine mul_le_mul_of_nonneg_left ((Finset.abs_sum_le_sum_abs _ _).trans ?_) (sq_nonneg _)
  rw [Finset.mul_sum]
  apply sum_le_sum
  intro i _
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  rw [Finset.mul_sum]
  refine sum_le_sum fun j _ => ?_
  have a : 0 ≤ pairEntry U i j := norm_nonneg _
  rw [abs_mul,abs_mul,abs_of_nonneg a]
  exact mul_le_mul_of_nonneg_right (mul_le_mul (p _) (q _) (abs_nonneg _)
    ((abs_nonneg _).trans (p i.1))) a

theorem clear_pair_bound (t : twistedGauge β U ≠ 0)
    (p : unitTest f) (q : unitTest g) (c : ℝ) :
    ‖barePair (plusKet n) (fineKet U) f g c‖ ≤ 2*c^2 := by
  refine (pair_bound_real U p q c).trans ?_
  rw [one_mul,one_mul,mul_comm 2 (c^2)]
  exact mul_le_mul_of_nonneg_left
    (mul_le_of_le_one_right (by norm_num) (four_ceiling t)) (sq_nonneg _)

theorem four_saturated (U : Config n) (c : ℝ) :
    barePair (plusKet n) (fineKet U) 1 1 c = ((2*c^2*fourWeight U : ℝ) : ℂ) := by
  rw [reading_sum]
  simp only [Pi.one_apply,one_mul,sum_pairEntry]
  congr 1
  ring

theorem four_empty (U : Config n) : fourWeight U * emptyRead U = 0 := by
  obtain ⟨_,a,e⟩ := plus_choice n
  obtain ⟨_,b,r⟩ := fine_choice U
  rw [fourWeight,emptyRead,e,r]
  by_cases p : barePair a.ket b.ket 1 1 1 = 0
  · simp [p]
  rw [(pair_sector a b p).2.2.2.2,Complex.zero_re,mul_zero]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.pair_bound_real
#print axioms XuGap.MagneticGrid.clear_pair_bound
#print axioms XuGap.MagneticGrid.four_saturated
#print axioms XuGap.MagneticGrid.four_empty

import LocalCount
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.ByContra

/-!
# A positive mesh pair from the exact sum and the cap
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped BigOperators
open Finset
variable {m : ℕ} [NeZero m]
theorem grid_row_cost (u : Fin 4 → ZMod m) (f : (Fin 4 → ZMod m) → ℝ) (D : ℝ)
    (b : ∀ v, f v ≤ 6*D^4*(m:ℝ)⁻¹^8)
    (q : ∀ v, v-u ∉ forbiddenGrid m → f v ≤ (m:ℝ)⁻¹^8) :
    ∑ v, f v ≤
      (m:ℝ)^4*(m:ℝ)⁻¹^8 + 48*(m:ℝ)^3*(6*D^4*(m:ℝ)⁻¹^8) := by
  classical
  let R := 6*D^4*(m:ℝ)⁻¹^8
  have p : 0 ≤ R := by dsimp [R]; positivity
  have e (w : (Fin 4 → ZMod m)) : f (w+u) ≤ (m:ℝ)⁻¹^8 + if w ∈ forbiddenGrid m then R else 0 := by
    split_ifs with h
    · exact (b (w+u)).trans (le_add_of_nonneg_left (by positivity))
    rw [add_zero]
    exact q (w+u) (by rwa [add_sub_cancel_right])
  rw [←Equiv.sum_comp (Equiv.addRight u) f]
  refine (sum_le_sum (fun w _ => e w)).trans ?_
  rw [sum_add_distrib,←sum_filter,filter_mem_eq_inter,univ_inter,sum_const,sum_const,
    card_univ,nsmul_eq_mul,nsmul_eq_mul]
  have c : Fintype.card (Fin 4 → ZMod m) = m^4 := by simp [Fintype.card_fun,ZMod.card]
  rw [c,Nat.cast_pow]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_right (by exact_mod_cast forbidden_total m) p)

theorem grid_positive_entry (D : ℝ)
    (f : (Fin 4 → ZMod m) → (Fin 4 → ZMod m) → ℝ)
    (q : 288*D^4 < (m:ℝ)) (p : ∑ u, ∑ v, f u v = 2)
    (c : ∀ u v, f u v ≤ 6*D^4*(m:ℝ)⁻¹^8) :
    ∃ u v, v-u ∉ forbiddenGrid m ∧ (m:ℝ)⁻¹^8 < f u v := by
  by_contra! h
  have b := sum_le_sum (s:=univ) (fun u _ => grid_row_cost u (f u) D (c u) (h u))
  rw [p,sum_const,card_univ,nsmul_eq_mul] at b
  have r : Fintype.card (Fin 4 → ZMod m) = m^4 := by simp [Fintype.card_fun,ZMod.card]
  have e : 0 < (m:ℝ) := by exact_mod_cast NeZero.pos m
  rw [r,Nat.cast_pow] at b
  field_simp at b
  rw [le_div_iff₀ (by positivity)] at b
  linarith only [b,mul_lt_mul_of_pos_right q (pow_pos e 7)]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.grid_row_cost
#print axioms XuGap.MagneticGrid.grid_positive_entry

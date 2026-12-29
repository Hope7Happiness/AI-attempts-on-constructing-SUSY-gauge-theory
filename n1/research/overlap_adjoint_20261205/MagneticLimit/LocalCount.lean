import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Order.Interval.Finset.Nat

/-!
# The exceptional displacements cost at most forty-eight layers
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped BigOperators
open Finset
variable {m : ℕ} [NeZero m]
def forbiddenAxis (m : ℕ) [NeZero m] : Finset (ZMod m) :=
  ((range 3 ∪ Ico (m-3) m) ∪ Ico (m/2-3) (m/2+3)).image (Nat.cast : ℕ → ZMod m)

theorem forbidden_card (m : ℕ) [NeZero m] : (forbiddenAxis m).card ≤ 12 := by
  unfold forbiddenAxis
  refine card_image_le.trans ((card_union_le _ _).trans
    ((Nat.add_le_add_right (card_union_le _ _) _).trans ?_))
  rw [card_range,Nat.card_Ico,Nat.card_Ico]
  omega

theorem forbidden_out {j : ZMod m} (h : j ∉ forbiddenAxis m) :
    3 ≤ j.val ∧ j.val+3 ≤ m ∧ (2*j.val+6 ≤ m ∨ m+5 ≤ 2*j.val) := by
  have b : j.val ∉ ((range 3 ∪ Ico (m-3) m) ∪ Ico (m/2-3) (m/2+3)) := by
    intro a
    exact h (mem_image.mpr ⟨_,a,ZMod.natCast_zmod_val j⟩)
  simp only [mem_union,mem_range,mem_Ico] at b
  have e := j.val_lt
  omega

def forbiddenLayer (m : ℕ) [NeZero m] (i : Fin 4) : Finset ((Fin 4 → ZMod m)) :=
  Fintype.piFinset (fun j => if j = i then forbiddenAxis m else univ)

def forbiddenGrid (m : ℕ) [NeZero m] : Finset ((Fin 4 → ZMod m)) :=
  univ.biUnion (forbiddenLayer m)

theorem layer_card (m : ℕ) [NeZero m] (i : Fin 4) :
    (forbiddenLayer m i).card ≤ 12*m^3 := by
  rw [forbiddenLayer,Fintype.card_piFinset,←mul_prod_erase _ _ (mem_univ i),if_pos rfl]
  have h : ∏ j ∈ univ.erase i, (if j = i then forbiddenAxis m else univ).card =
      ∏ _j ∈ univ.erase i, m := by
    apply prod_congr rfl
    intro j a
    rw [if_neg (ne_of_mem_erase a),card_univ,ZMod.card]
  rw [h,prod_const,card_erase_of_mem (mem_univ i),card_univ,Fintype.card_fin]
  exact Nat.mul_le_mul_right _ (forbidden_card _)

theorem forbidden_total (m : ℕ) [NeZero m] : (forbiddenGrid m).card ≤ 48*m^3 := by
  refine card_biUnion_le.trans ((sum_le_sum (fun i _ => layer_card m i)).trans ?_)
  rw [sum_const,card_univ,Fintype.card_fin,smul_eq_mul]
  omega

theorem allowed_axis {w : (Fin 4 → ZMod m)} (p : w ∉ forbiddenGrid m) (i : Fin 4) :
    w i ∉ forbiddenAxis m := by
  intro h
  refine p (mem_biUnion.mpr ⟨i,mem_univ _,Fintype.mem_piFinset.mpr ?_⟩)
  intro j
  split_ifs with e
  · exact e.symm ▸ h
  exact mem_univ _

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.forbidden_card
#print axioms XuGap.MagneticGrid.forbidden_out
#print axioms XuGap.MagneticGrid.layer_card
#print axioms XuGap.MagneticGrid.forbidden_total
#print axioms XuGap.MagneticGrid.allowed_axis

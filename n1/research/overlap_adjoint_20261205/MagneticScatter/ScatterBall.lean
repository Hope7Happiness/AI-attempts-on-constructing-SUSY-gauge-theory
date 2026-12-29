import ScatterEscape

/-!
# The least mass outside one ball controls both sides with no bound on the total
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped BigOperators
open Finset
set_option maxHeartbeats 1250000
variable {ι : Type*} [Fintype ι] {W : ι → ι → ℝ}
variable {X : Type*} [PseudoMetricSpace X] {x : ι → X} {r : ℝ}

variable [Nonempty ι]

def leastOutside (W : ι → ι → ℝ) (x : ι → X) (r : ℝ) :=
  univ.inf' univ_nonempty (outsideEnd W x r)

theorem least_nonneg (p : ∀ i j, 0 ≤ W i j) (x : ι → X) (r : ℝ) :
    0 ≤ leastOutside W x r :=
  le_inf' univ_nonempty (outsideEnd W x r) fun i _ => sum_nonneg fun j _ =>
    mul_nonneg (far_nonnegative x r i j) (end_nonneg p j)

theorem least_bound (p : ∀ i j, 0 ≤ W i j) (x : ι → X) (r : ℝ) :
    leastOutside W x r ≤ bothEnds W := by
  obtain ⟨i⟩ := ‹Nonempty ι›
  refine (inf'_le (outsideEnd W x r) (mem_univ i)).trans ?_
  refine sum_le_sum fun j _ => mul_le_of_le_one_left (end_nonneg p j) ?_
  unfold farEnd
  split <;> norm_num

theorem pair_from_end (s : PairSign W) (x : ι → X) (r : ℝ) :
    outsidePair W x (2*r) ≤ 2*leastOutside W x r := by
  obtain ⟨i,_,h⟩ := exists_mem_eq_inf' univ_nonempty (outsideEnd W x r)
  rw [leastOutside,h]
  exact outside_center s _ _ _

theorem end_from_pair (s : PairSign W) (x : ι → X) (p : 0 ≤ r) :
    2*leastOutside W x (2*r) ≤ 5*outsidePair W x r := by
  rcases (ends_nonneg s.pos).eq_or_lt with a|a
  · have v := (least_bound s.pos x (2*r)).trans_eq a.symm
    linarith only [v,outside_nonneg s.pos x r]
  apply le_of_mul_le_mul_left _ a
  refine le_trans ?_ (independent_outside s x p)
  conv_lhs => lhs; rw [bothEnds]
  rw [sum_mul]
  refine sum_le_sum fun i _ => ?_
  rw [mul_left_comm (oneEnd W i),←mul_assoc]
  exact mul_le_mul_of_nonneg_left (inf'_le (outsideEnd W x (2*r)) (mem_univ i))
    (mul_nonneg (by norm_num) (end_nonneg s.pos i))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.least_nonneg
#print axioms XuGap.MagneticGrid.least_bound
#print axioms XuGap.MagneticGrid.pair_from_end
#print axioms XuGap.MagneticGrid.end_from_pair

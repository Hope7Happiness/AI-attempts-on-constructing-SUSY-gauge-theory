import ScatterTwo

/-!
# A two-edge path covering every pair outside twice the radius
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped BigOperators
open Finset
set_option maxHeartbeats 1250000
variable {ι : Type*} [Fintype ι] {W : ι → ι → ℝ}
variable {X : Type*} [PseudoMetricSpace X] {x : ι → X} {r : ℝ}

def farEnd (x : ι → X) (r : ℝ) (i j : ι) : ℝ := if r < dist (x i) (x j) then 1 else 0

def outsidePair (W : ι → ι → ℝ) (x : ι → X) (r : ℝ) :=
  ∑ i, ∑ j, farEnd x r i j * W i j

omit [Fintype ι] in
theorem far_nonnegative (x : ι → X) (r : ℝ) (i j : ι) : 0 ≤ farEnd x r i j := by
  unfold farEnd
  split <;> norm_num

omit [Fintype ι] in
theorem far_cut (x : ι → X) (r : ℝ) (i j k : ι) :
    farEnd x (2*r) i j ≤ farEnd x r i k + farEnd x r j k := by
  have h := dist_triangle_right (x i) (x j) (x k)
  unfold farEnd
  split_ifs <;> linarith

theorem via_sum (s : PairSign W) (i k : ι) : ∑ j, viaSite W i j k = W i k := by
  simp only [viaSite,←sum_div,←mul_sum]
  rw [show ∑ j, W j k = oneEnd W k from sum_congr rfl fun j _ => s.sym j k]
  rcases eq_or_ne (oneEnd W k) 0 with h|h
  · simp [h,end_zero s h]
  exact mul_div_cancel_right₀ _ h

theorem via_first (s : PairSign W) (x : ι → X) (r : ℝ) :
    ∑ i, ∑ j, ∑ k, farEnd x r i k * viaSite W i j k = outsidePair W x r := by
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm]
  exact sum_congr rfl fun k _ => by rw [←mul_sum,via_sum s]

theorem via_second (s : PairSign W) (x : ι → X) (r : ℝ) :
    ∑ i, ∑ j, ∑ k, farEnd x r j k * viaSite W i j k = outsidePair W x r := by
  rw [sum_comm,←via_first s]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => sum_congr rfl fun k _ => ?_
  rw [viaSite,viaSite,mul_comm (W j k)]

theorem via_outside (s : PairSign W) (x : ι → X) (r : ℝ) :
    ∑ i, ∑ j, farEnd x (2*r) i j * ∑ k, viaSite W i j k ≤ 2*outsidePair W x r := by
  rw [two_mul (outsidePair W x r)]
  conv_rhs => lhs;rw [←via_first s]
  conv_rhs => rhs;rw [←via_second s]
  simp only [←sum_add_distrib,mul_sum]
  refine sum_le_sum fun i _ => sum_le_sum fun j _ => sum_le_sum fun k _ => ?_
  rw [←add_mul]
  exact mul_le_mul_of_nonneg_right (far_cut _ _ _ _ _) (via_nonneg s _ _ _)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.far_nonnegative
#print axioms XuGap.MagneticGrid.far_cut
#print axioms XuGap.MagneticGrid.via_sum
#print axioms XuGap.MagneticGrid.via_first
#print axioms XuGap.MagneticGrid.via_second
#print axioms XuGap.MagneticGrid.via_outside

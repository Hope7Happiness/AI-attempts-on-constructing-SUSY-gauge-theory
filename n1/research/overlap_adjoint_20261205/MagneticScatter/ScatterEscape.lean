import ScatterCut

/-!
# Escape of a single marginal and the tail of the coupled pair
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped BigOperators
open Finset
set_option maxHeartbeats 1250000
variable {ι : Type*} [Fintype ι] {W : ι → ι → ℝ}
variable {X : Type*} [PseudoMetricSpace X] {x : ι → X} {r : ℝ}

theorem outside_nonneg (p : ∀ i j, 0 ≤ W i j) (x : ι → X) (r : ℝ) : 0 ≤ outsidePair W x r :=
  sum_nonneg fun i _ => sum_nonneg fun j _ => mul_nonneg (far_nonnegative x r i j) (p i j)

theorem outside_anti (p : ∀ i j, 0 ≤ W i j) (x : ι → X) {q : ℝ} (h : r ≤ q) :
    outsidePair W x q ≤ outsidePair W x r := by
  refine sum_le_sum fun i _ => sum_le_sum fun j _ => mul_le_mul_of_nonneg_right ?_ (p i j)
  unfold farEnd
  split_ifs <;> linarith

def outsideEnd (W : ι → ι → ℝ) (x : ι → X) (r : ℝ) (i : ι) :=
  ∑ j, farEnd x r i j * oneEnd W j

theorem end_path (s : PairSign W) (x : ι → X) (r : ℝ) (i : ι) :
    2*oneEnd W i*outsideEnd W x (2*r) i ≤
      bothEnds W*((∑ j, farEnd x (2*r) i j * W i j) +
        2*(∑ j, farEnd x (2*r) i j * ∑ k, viaSite W i j k)) := by
  simp only [outsideEnd,mul_sum,←sum_add_distrib]
  refine sum_le_sum fun j _ => ?_
  have h := mul_le_mul_of_nonneg_left (independent_step s i j) (far_nonnegative x (2*r) i j)
  simp only [←mul_sum]
  linarith only [h]

theorem independent_outside (s : PairSign W) (x : ι → X) (q : 0 ≤ r) :
    ∑ i, 2*oneEnd W i*outsideEnd W x (2*r) i ≤ bothEnds W*(5*outsidePair W x r) := by
  refine (sum_le_sum (s:=univ) fun i _ => end_path s x r i).trans ?_
  rw [←mul_sum,sum_add_distrib,←mul_sum]
  apply mul_le_mul_of_nonneg_left _ (ends_nonneg s.pos)
  have b := outside_anti s.pos x (show r ≤ 2*r by linarith)
  unfold outsidePair at *
  have a := via_outside s x r
  unfold outsidePair at a
  linarith only [a,b]

theorem outside_center (s : PairSign W) (x : ι → X) (r : ℝ) (k : ι) :
    outsidePair W x (2*r) ≤ 2*outsideEnd W x r k := by
  have a : ∑ i, ∑ j, farEnd x r i k * W i j = outsideEnd W x r k := by
    refine sum_congr rfl fun i _ => ?_
    rw [←mul_sum,farEnd,farEnd,dist_comm]
    rfl
  have b : ∑ i, ∑ j, farEnd x r j k * W i j = outsideEnd W x r k := by
    rw [sum_comm,←a]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by rw [s.sym j i]
  rw [two_mul (outsideEnd W x r k)]
  conv_rhs => lhs;rw [←a]
  conv_rhs => rhs;rw [←b]
  simp only [outsidePair,←sum_add_distrib]
  refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
  rw [←add_mul]
  exact mul_le_mul_of_nonneg_right (far_cut _ _ _ _ _) (s.pos _ _)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.outside_nonneg
#print axioms XuGap.MagneticGrid.outside_anti
#print axioms XuGap.MagneticGrid.end_path
#print axioms XuGap.MagneticGrid.independent_outside
#print axioms XuGap.MagneticGrid.outside_center

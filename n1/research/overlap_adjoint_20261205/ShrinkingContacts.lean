import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.GeomSum
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
Finite bounds used in the shrinking six-run comparison. Inputs are the
geometric multiplicity, the square budgets and the scalar inequalities
from the analytical steps. This file makes no assumption about a
positive density for the marked output.
-/

noncomputable section
open Finset
namespace ShrinkingContacts

variable {ι κ : Type*}

/-- If a longer cycle pays the moving cut, two small widths pay for
the released vertex. The remaining charged width gives the gain. -/
theorem cycle_cost {u v w H t : ℝ} (hu : 0 < u) (hv : u ≤ v)
    (hw : 0 < w) (hH : 0 < H) (ha : H ≤ w) (ht : t ≤ w) :
    u^4 * t / (u^2 * v^2 * w^2) ≤ 1 / H := by
  have vp := hu.trans_le hv
  rw [div_le_div_iff₀ (by positivity) hH]
  have tH : t * H ≤ w^2 := (mul_le_mul_of_nonneg_right ht hH.le).trans
    (by rw [sq]; exact mul_le_mul_of_nonneg_left ha hw.le)
  calc
    _ = u^4 * (t * H) := by ring
    _ ≤ u^4 * w^2 := mul_le_mul_of_nonneg_left tH (by positivity)
    _ ≤ (u^2 * v^2) * w^2 := by
      have e := pow_le_pow_left₀ hu.le hv 2
      rw [show u^4 = u^2 * u^2 by ring]
      exact mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left e (sq_nonneg _)) (sq_nonneg _)
    _ = _ := by ring

/-- A moving cut costs the projection of one cell, with one endpoint of slack. -/
theorem tree_cost {h D : ℝ} (hh : 0 < h) (hd : 2 * D + 1 ≤ h) :
    (h + 2 * D + 1) / h^2 ≤ 2 / h := by
  rw [div_le_div_iff₀ (by positivity) hh]
  nlinarith [mul_le_mul_of_nonneg_right hd hh.le]

/-- Total and supremum norms of a common-site coefficient keep
the small-to-large cell mass factor. -/
theorem localized_weight {A B u p : ℝ} (ha : 0 ≤ A) (hu : 0 < u)
    (hA : A ≤ p) (hB : B ≤ p / u^4) :
    A * B ≤ (p / u^2)^2 := by
  calc
    _ ≤ A * (p / u^4) := mul_le_mul_of_nonneg_left hB ha
    _ ≤ p * (p / u^4) := mul_le_mul_of_nonneg_right hA
      (div_nonneg (ha.trans hA) (by positivity))
    _ = _ := by field_simp; ring

/-- The two-label induction has room for one join at each step. -/
theorem joined_bound {q A B m L x z : ℝ} (hq : 0 ≤ q) (ha : 0 ≤ A) (hb : 0 ≤ B)
    (hm : 1 ≤ m) (hl : 1 ≤ L)
    (hx : x ≤ (q^3 * A * B / m^8) / (2 * L^14))
    (hz : z ≤ q / (2 * L^8) * (q * A / m^14) * (q * B * m^6)) :
    x + z ≤ q^3 * A * B / (m*L)^8 := by
  have pm : 0 < m := by linarith
  have pl : 0 < L := by linarith
  have e : L^8 ≤ L^14 := pow_le_pow_right₀ hl (by decide)
  refine (add_le_add (hx.trans
    (div_le_div_of_nonneg_left (by positivity) (by positivity : 0 < 2 * L^8)
      (mul_le_mul_of_nonneg_left e (by norm_num)))) hz).trans_eq ?_
  field_simp
  ring

/-- The large cell has at most r aligned smaller children and each
small cell maps to exactly one large cell. -/
theorem aligned_fibers [DecidableEq κ] {s : Finset ι} {t : Finset κ} {p : ι → κ}
    (h : ∀ i ∈ s, p i ∈ t) (r : ℕ) (hr : ∀ j ∈ t, #{i ∈ s | p i = j} ≤ r)
    (u : ι → ℝ) (v : κ → ℝ) :
    (∑ i ∈ s, u i * v (p i))^2 ≤
      (∑ i ∈ s, u i ^ 2) * ((r : ℝ) * ∑ j ∈ t, v j ^ 2) := by
  refine (sum_mul_sq_le_sq_mul_sq s u (fun i => v (p i))).trans ?_
  apply mul_le_mul_of_nonneg_left _ (sum_nonneg fun _ _ => sq_nonneg _)
  rw [← sum_fiberwise_of_maps_to' h (fun j => v j ^ 2),mul_sum]
  apply sum_le_sum
  intro j hj
  rw [sum_const,nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hr j hj) (sq_nonneg _)

/-- Combining the mass (1/r)^2 with the square root of the
multiplicity gives at most 5^(-k) when r = 3^k. -/
theorem aligned_decay {a u v : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) (k : ℕ)
    (h : a^2 ≤ u^2 * ((3:ℝ)^k * v^2)) :
    a / ((3:ℝ)^k)^2 ≤ (1/5:ℝ)^k * (u*v) := by
  apply le_of_sq_le_sq _ (by positivity)
  rw [div_pow]
  refine (div_le_div_of_nonneg_right h (by positivity)).trans ?_
  have e : ((1:ℝ)/27)^k ≤ ((1:ℝ)/25)^k :=
    pow_le_pow_left₀ (by norm_num) (by norm_num) _
  calc
    _ = ((1:ℝ)/27)^k * (u*v)^2 := by
      rw [show (27:ℝ) = 3^3 by norm_num,div_pow,one_pow,pow_right_comm (3:ℝ) 3 k]
      field_simp
      ring
    _ ≤ ((1:ℝ)/25)^k * (u*v)^2 := mul_le_mul_of_nonneg_right e (sq_nonneg _)
    _ = _ := by
      rw [mul_pow (a := (1/5:ℝ)^k),pow_right_comm (1/5:ℝ) k 2]
      norm_num

def widthKernel (i j : ℕ) : ℝ := (1/5:ℝ)^(i-j+(j-i))

theorem width_symm (i j : ℕ) : widthKernel i j = widthKernel j i := by
  rw [widthKernel,widthKernel,add_comm]

theorem geometric (n : ℕ) : ∑ i ∈ range n, (1/5:ℝ)^i < 5/4 := by
  have h := geom_sum_mul (1/5:ℝ) n
  linarith [show (0:ℝ) < (1/5:ℝ)^n by positivity]

theorem width_row (n i : ℕ) (hi : i ∈ range n) :
    ∑ j ∈ range n, widthKernel i j < 3/2 := by
  have le := (mem_range.mp hi).le
  have lower : ∑ j ∈ range i, widthKernel i j =
      (1/5:ℝ) * ∑ j ∈ range i, (1/5:ℝ)^j := by
    rw [← sum_range_reflect (widthKernel i),mul_sum]
    refine sum_congr rfl fun j hj => ?_
    have hj' := mem_range.mp hj
    rw [widthKernel,show i-(i-1-j)+(i-1-j-i) = j+1 by omega,pow_succ,mul_comm]
  have upper : ∑ j ∈ range (n-i), widthKernel i (i+j) =
      ∑ j ∈ range (n-i), (1/5:ℝ)^j := by
    refine sum_congr rfl fun j _ => ?_
    rw [widthKernel,show i-(i+j)+(i+j-i) = j by omega]
  rw [show n = i+(n-i) by omega,sum_range_add,lower,upper]
  linarith [geometric i,geometric (n-i)]

theorem row_budget (n : ℕ) (u : ℕ → ℝ) (hu : ∑ i ∈ range n, u i ^ 2 ≤ 1) :
    ∑ i ∈ range n, ∑ j ∈ range n, widthKernel i j * u i ^ 2 ≤ 3/2 := by
  calc
    _ ≤ ∑ i ∈ range n, 3/2 * u i ^ 2 := by
      apply sum_le_sum
      intro i hi
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (width_row n i hi).le (sq_nonneg _)
    _ ≤ _ := by rw [← mul_sum]; linarith

/-- A uniform bound for any finite collection of widths. One may
zero-pad both lists, without any conversion to a sum budget. -/
theorem square_budget (n : ℕ) (u v : ℕ → ℝ)
    (hu : ∑ i ∈ range n, u i ^ 2 ≤ 1) (hv : ∑ i ∈ range n, v i ^ 2 ≤ 1) :
    ∑ i ∈ range n, ∑ j ∈ range n, widthKernel i j * (u i * v j) ≤ 3/2 := by
  have other : ∑ i ∈ range n, ∑ j ∈ range n, widthKernel i j * v j ^ 2 ≤ 3/2 := by
    rw [sum_comm]
    refine le_trans (le_of_eq ?_) (row_budget n v hv)
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by rw [width_symm]
  have e : 2 * (∑ i ∈ range n, ∑ j ∈ range n, widthKernel i j * (u i * v j)) ≤
      (∑ i ∈ range n, ∑ j ∈ range n, widthKernel i j * u i ^ 2) +
      (∑ i ∈ range n, ∑ j ∈ range n, widthKernel i j * v j ^ 2) := by
    rw [mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro i _
    rw [mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro j _
    have h : 0 ≤ widthKernel i j := by unfold widthKernel; positivity
    nlinarith only [mul_nonneg h (sq_nonneg (u i - v j))]
  linarith only [e,other,row_budget n u hu]

/-- Apply the two square budgets directly to the charges before
multiplication by their common-site mass. This permits signed charges. -/
theorem width_contact (n : ℕ) (u v : ℕ → ℝ) (A : ℕ → ℕ → ℝ)
    (hu : ∑ i ∈ range n, u i ^ 2 ≤ 1) (hv : ∑ i ∈ range n, v i ^ 2 ≤ 1)
    (h : ∀ i ∈ range n, ∀ j ∈ range n,
      A i j ^ 2 ≤ u i ^ 2 * ((3 : ℝ)^(i-j+(j-i)) * v j ^ 2)) :
    ∑ i ∈ range n, ∑ j ∈ range n,
      |A i j| / ((3 : ℝ)^(i-j+(j-i)))^2 ≤ 3/2 := by
  have hx : ∑ i ∈ range n, |u i| ^ 2 ≤ 1 := by simp only [sq_abs]; exact hu
  have hy : ∑ i ∈ range n, |v i| ^ 2 ≤ 1 := by simp only [sq_abs]; exact hv
  refine le_trans ?_ (square_budget n (fun i => |u i|) (fun j => |v j|) hx hy)
  apply sum_le_sum
  intro i hi
  apply sum_le_sum
  intro j hj
  refine aligned_decay (abs_nonneg _) (abs_nonneg _) (i-j+(j-i)) ?_
  simp only [sq_abs]
  exact h i hi j hj

theorem plateau (h : ℝ) (hh : 0 < h) : h^4 / (h^2 * h^2) = 1 := by
  field_simp
  ring

theorem incidence (q d G κ x y k : ℝ) (hq : q ≠ 0) :
    -q * x * (d * G * k + d * (G - 2 * κ / q) * (-k))
      - y * (-2 * d * κ * k) = 2 * d * κ * (y-x) * k := by
  field_simp
  ring

#print axioms ShrinkingContacts.cycle_cost
#print axioms ShrinkingContacts.tree_cost
#print axioms ShrinkingContacts.localized_weight
#print axioms ShrinkingContacts.joined_bound
#print axioms ShrinkingContacts.aligned_fibers
#print axioms ShrinkingContacts.aligned_decay
#print axioms ShrinkingContacts.widthKernel
#print axioms ShrinkingContacts.width_symm
#print axioms ShrinkingContacts.geometric
#print axioms ShrinkingContacts.width_row
#print axioms ShrinkingContacts.row_budget
#print axioms ShrinkingContacts.square_budget
#print axioms ShrinkingContacts.width_contact
#print axioms ShrinkingContacts.plateau
#print axioms ShrinkingContacts.incidence

end ShrinkingContacts

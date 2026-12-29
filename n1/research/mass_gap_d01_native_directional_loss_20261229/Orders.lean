import Alias

/-!
# Summing on intermediate spaces before averaging the orders

The number of steps is arbitrary. The scalar a is the
squared norm on the input and q i k the energy after k
steps in order i. One may vary the spaces with i and k.
-/
noncomputable section
open scoped InnerProductSpace BigOperators
namespace Overlap.Direction

variable {ι H : Type*} [Fintype ι] [NormedAddCommGroup H] [InnerProductSpace ℝ H]

def mean (w : ι → ℝ) (z : ι → H) : H := ∑ i, w i • z i

def avg (w f : ι → ℝ) : ℝ := ∑ i, w i * f i

def disagreement (w : ι → ℝ) (z : ι → H) : ℝ :=
  avg w (fun i => ‖z i - mean w z‖^2)

theorem avg_sub (w f g : ι → ℝ) :
    avg w (fun i => f i - g i) = avg w f - avg w g := by
  simp only [avg, mul_sub, Finset.sum_sub_distrib]

theorem avg_const (w : ι → ℝ) (hw : ∑ i, w i = 1) (c : ℝ) :
    avg w (fun _ => c) = c := by rw [avg, ← Finset.sum_mul, hw, one_mul]

theorem avg_scale (w : ι → ℝ) (c : ℝ) (f : ι → ℝ) :
    avg w (fun i => c * f i) = c * avg w f := by
  simp only [avg, Finset.mul_sum, mul_left_comm c]

theorem avg_mono {w f g : ι → ℝ} (hw : ∀ i, 0 ≤ w i) (h : ∀ i, f i ≤ g i) :
    avg w f ≤ avg w g :=
  Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (h i) (hw i)

theorem variance (w : ι → ℝ) (hw : ∑ i, w i = 1) (z : ι → H) :
    disagreement w z = avg w (fun i => ‖z i‖^2) - ‖mean w z‖^2 := by
  let m := mean w z
  have hi : (∑ i, w i * ⟪z i, m⟫_ℝ) = ‖m‖^2 := by
    rw [← real_inner_self_eq_norm_sq]
    conv_rhs =>
      arg 1
      change ∑ i, w i • z i
    simp only [sum_inner, real_inner_smul_left]
  have h2 : (∑ i, w i * (2 * ⟪z i, m⟫_ℝ)) = 2 * ‖m‖^2 := by
    rw [← hi, Finset.mul_sum]
    simp only [mul_left_comm (2 : ℝ)]
  change (∑ i, w i * ‖z i - m‖^2) = (∑ i, w i * ‖z i‖^2) - ‖m‖^2
  simp only [norm_sub_sq_real, mul_add, mul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib]
  rw [h2, ← Finset.sum_mul, hw]
  ring

theorem telescope (q f : ℕ → ℝ) (n : ℕ)
    (h : ∀ k < n, f k ≤ q k - q (k+1) ∧ q k - q (k+1) ≤ 4/3 * f k) :
    (∑ k ∈ Finset.range n, f k) ≤ q 0 - q n ∧
     q 0 - q n ≤ 4/3 * ∑ k ∈ Finset.range n, f k := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    obtain ⟨h1,h2⟩ := ih (fun k hk => h k (Nat.lt_succ_of_lt hk))
    obtain ⟨h3,h4⟩ := h n (Nat.lt_succ_self _)
    constructor <;> linarith

theorem path_orders (w : ι → ℝ) (hw : ∑ i, w i = 1) (hn : ∀ i, 0 ≤ w i)
    (n : ℕ) (a : ℝ) (z : ι → H) (q f : ι → ℕ → ℝ)
    (hi : ∀ i, q i 0 = a) (ho : ∀ i, q i n = ‖z i‖^2)
    (h : ∀ i k, k < n → f i k ≤ q i k - q i (k+1) ∧ q i k - q i (k+1) ≤ 4/3 * f i k) :
    let F := avg w (fun i => ∑ k ∈ Finset.range n, f i k)
    let D := disagreement w z
    let L := a - ‖mean w z‖^2
    F + D ≤ L ∧ L ≤ 4/3 * F + D ∧ 4/3 * F + D ≤ 4/3 * a := by
  let s (i : ι) := ∑ k ∈ Finset.range n, f i k
  have e (i : ι) : s i ≤ a - ‖z i‖^2 ∧ a - ‖z i‖^2 ≤ 4/3 * s i := by
    simpa only [s, hi, ho] using telescope (q i) (f i) n (h i)
  have hl := avg_mono (f := s) (g := fun i => a - ‖z i‖^2) hn (fun i => (e i).1)
  have hu := avg_mono (g := fun i => 4/3 * s i) (f := fun i => a - ‖z i‖^2) hn
    (fun i => (e i).2)
  rw [avg_sub, avg_const w hw] at hl
  rw [avg_sub, avg_const w hw, avg_scale] at hu
  have hp : 0 ≤ disagreement w z :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (hn i) (sq_nonneg _))
  have hv := variance w hw z
  change avg w s + disagreement w z ≤ _ ∧ _ ≤ 4/3 * avg w s + disagreement w z ∧
    4/3 * avg w s + disagreement w z ≤ _
  constructor
  · linarith
  constructor
  · linarith
  · linarith [sq_nonneg ‖mean w z‖]

#print axioms Overlap.Direction.mean
#print axioms Overlap.Direction.avg
#print axioms Overlap.Direction.disagreement
#print axioms Overlap.Direction.avg_sub
#print axioms Overlap.Direction.avg_const
#print axioms Overlap.Direction.avg_scale
#print axioms Overlap.Direction.avg_mono
#print axioms Overlap.Direction.variance
#print axioms Overlap.Direction.telescope
#print axioms Overlap.Direction.path_orders

end Overlap.Direction

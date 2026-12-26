import Lean

/-!
# Finite identities for the mixed-row calculation
Use natural numerators with common denominators cleared, one per quartet.
The marked coefficient counts one distinguished hit, before the two-line
multiplicity. A mark is compulsory at a zero. No analytic hypothesis enters.
-/
namespace MixedRows

structure Factor where
  v : Nat
  r : Nat

/-- Coefficient in ∏ (v + z r), z the mass squared. -/
def vac : List Factor → Nat → Nat
  | [], 0 => 1
  | [], _+1 => 0
  | x :: xs, 0 => x.v * vac xs 0
  | x :: xs, j+1 => x.v * vac xs (j+1) + x.r * vac xs j

/-- Sum of r_i [z^j] ∏_{l ≠ i} (v_l + z r_l).
The first term marks the head. The others mark a tail factor. -/
def marked : List Factor → Nat → Nat
  | [], _ => 0
  | x :: xs, 0 => x.r * vac xs 0 + x.v * marked xs 0
  | x :: xs, j+1 => x.r * vac xs (j+1) + x.v * marked xs (j+1) + x.r * marked xs j

theorem mark_count (xs : List Factor) (j : Nat) :
    marked xs j = (j+1) * vac xs (j+1) := by
  induction xs generalizing j with
  | nil => simp [marked, vac]
  | cons x xs ih =>
    cases j with
    | zero => simp [marked, vac, ih, Nat.add_comm]
    | succ k =>
      rw [marked, ih, ih, vac]
      rw [Nat.mul_add (k+1+1) (x.v * vac xs (k+1+1))]
      rw [Nat.succ_mul (k+1) (x.r * vac xs (k+1))]
      ac_rfl

theorem odd_trace (xs : List Factor) (j : Nat) :
    2 * marked xs j = (2*(j+1)) * vac xs (j+1) := by
  rw [mark_count, Nat.mul_assoc]

def zeroFactor : Factor := ⟨0, 1⟩

theorem forced_slot (xs : List Factor) (h j : Nat) :
    vac (List.replicate h zeroFactor ++ xs) (h+j) = vac xs j := by
  induction h with
  | zero => simp
  | succ k ih =>
    rw [Nat.succ_add, List.replicate_succ, List.cons_append, vac]
    simp [zeroFactor] at *
    exact ih

theorem no_unfilled_zero (xs : List Factor) (h j : Nat) (lt : j < h) :
    vac (List.replicate h zeroFactor ++ xs) j = 0 := by
  induction h generalizing j with
  | zero => omega
  | succ k ih =>
    rw [List.replicate_succ, List.cons_append]
    cases j with
    | zero => simp [vac, zeroFactor]
    | succ i =>
      rw [vac, ih i (by omega)]
      simp [zeroFactor]

theorem leading_mark (xs : List Factor) (h : Nat) :
    marked (List.replicate (h+1) zeroFactor ++ xs) h = (h+1) * vac xs 0 := by
  rw [mark_count, ← forced_slot xs (h+1) 0, Nat.add_zero]

/-- Of two disjoint stretches, one misses the opposite coordinate site.
For a witness in each stretch the triangle inequality through x would
give distance ≤ 2r. The inputs below are the two minima and a separation. -/
theorem spare_stretch (r d₁ d₂ sep : Nat)
    (gap : 2*r < sep) (triangle : sep ≤ d₁ + d₂) : r < d₁ ∨ r < d₂ := by
  omega

/-- On the longer monotone path, a point at most 6R steps back cannot
be within 10R of the shorter path's point in the max metric when the two
ends are more than 100R apart. Variables are taxicab lengths except endDist. -/
theorem no_second_path (R dY dZ lenY lenZ endDist dist : Nat)
    (longer : lenZ ≤ lenY) (tailY : dY ≤ 6*R)
    (reverseTriangle : lenY - dY ≤ lenZ - dZ + 4*dist)
    (tailZ : dZ ≤ lenZ)
    (triangle : endDist ≤ dY + dist + dZ) (far : 100*R < endDist) :
    10*R < dist := by
  omega

private theorem diagonalAux (x y : Nat) (h : x ≤ y) :
    2 * (x*y) ≤ x*x + y*y := by
  obtain ⟨z, hz⟩ := Nat.exists_eq_add_of_le h
  rw [hz]
  simp only [Nat.add_mul, Nat.mul_add, Nat.two_mul, Nat.mul_comm z x]
  omega

theorem diagonal (x y : Nat) : 2 * (x*y) ≤ x*x + y*y := by
  rcases Nat.le_total x y with h | h
  · exact diagonalAux x y h
  · rw [Nat.mul_comm x y, Nat.add_comm]
    exact diagonalAux y x h

/-- Rational-numerator version of the low-height inequality.
The spectator product p excludes this quartet. c/s ≤ u/v is the endpoint. -/
theorem low_pair (c s u v x y p : Nat) (low : v*c ≤ u*s) :
    2*v*(p*c*s*x*y) ≤ u*(p*s*s)*(x*x+y*y) := by
  calc
    _ = (v*c)*(p*s)*(2*(x*y)) := by ac_rfl
    _ ≤ (u*s)*(p*s)*(x*x+y*y) :=
      Nat.mul_le_mul (Nat.mul_le_mul_right (p*s) low) (diagonal x y)
    _ = _ := by ac_rfl

#print axioms diagonal
#print axioms low_pair
#print axioms mark_count
#print axioms odd_trace
#print axioms forced_slot
#print axioms no_unfilled_zero
#print axioms leading_mark
#print axioms spare_stretch
#print axioms no_second_path

/-- List the low factors first. A nonempty low hit is counted once. -/
def oneLow : List Factor → List Factor → Nat → Nat
  | [], _, _ => 0
  | _ :: _, _, 0 => 0
  | x :: xs, ys, j+1 =>
    x.v * oneLow xs ys (j+1) + x.r * vac (xs ++ ys) j

/-- The low derivative counts each selected low occurrence. -/
def countLow : List Factor → List Factor → Nat → Nat
  | [], _, _ => 0
  | _ :: _, _, 0 => 0
  | x :: xs, ys, j+1 =>
    x.v * countLow xs ys (j+1) + x.r * (vac (xs ++ ys) j + countLow xs ys j)

theorem low_subset (xs ys : List Factor) (j : Nat) :
    oneLow xs ys j ≤ vac (xs ++ ys) j := by
  induction xs generalizing j with
  | nil => simp [oneLow]
  | cons x xs ih =>
    cases j with
    | zero => simp [oneLow]
    | succ k =>
      rw [oneLow, List.cons_append, vac]
      exact Nat.add_le_add_right (Nat.mul_le_mul_left x.v (ih (k+1))) _

theorem low_trace_lower (xs ys : List Factor) (j : Nat) :
    oneLow xs ys j ≤ countLow xs ys j := by
  induction xs generalizing j with
  | nil => simp [oneLow, countLow]
  | cons x xs ih =>
    cases j with
    | zero => simp [oneLow, countLow]
    | succ k =>
      rw [oneLow, countLow]
      exact Nat.add_le_add (Nat.mul_le_mul_left x.v (ih (k+1)))
        (Nat.mul_le_mul_left x.r (Nat.le_add_right _ _))

theorem low_trace_upper (xs ys : List Factor) (j : Nat) :
    countLow xs ys j ≤ j * oneLow xs ys j := by
  induction xs generalizing j with
  | nil => simp [oneLow, countLow]
  | cons x xs ih =>
    cases j with
    | zero => simp [oneLow, countLow]
    | succ k =>
      have h : countLow xs ys k ≤ k * vac (xs ++ ys) k :=
        Nat.le_trans (ih k) (Nat.mul_le_mul_left k (low_subset xs ys k))
      rw [oneLow, countLow, Nat.mul_add (k+1)]
      apply Nat.add_le_add
      · rw [Nat.mul_left_comm (k+1) x.v]
        exact Nat.mul_le_mul_left _ (ih (k+1))
      · rw [Nat.mul_left_comm (k+1) x.r, Nat.succ_mul]
        exact Nat.mul_le_mul_left _ (by omega)

#print axioms low_subset
#print axioms low_trace_lower
#print axioms low_trace_upper
end MixedRows

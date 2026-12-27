import Lean

/-!
Finite calculations for simultaneous signed shifts. We use integer weights after
clearing common row denominators in the successor majorant. These lemmas make
no claim about contour estimates, convergence or the interacting probability.
-/

namespace RelativeShift

abbrev Row := List (Nat × Nat)

/-- An arbitrary restriction on complete successor strings. Each choice
    consists of its label (including stop) and a nonnegative weight. -/
def restricted : List Row → (List Nat → Bool) → Nat
  | [], keep => if keep [] then 1 else 0
  | row :: tail, keep =>
    (row.map fun p => p.2 * restricted tail (fun v => keep (p.1 :: v))).sum

def bound : List Row → Nat
  | [] => 1
  | row :: tail => (row.map Prod.snd).sum * bound tail

theorem row_le (r : Row) (g : Nat → Nat) (C : Nat)
    (h : ∀ i, g i ≤ C) :
    (r.map fun p => p.2 * g p.1).sum ≤ (r.map Prod.snd).sum * C := by
  induction r with
  | nil => simp
  | cons a r ih =>
    simp only [List.map_cons, List.sum_cons, Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left _ (h a.1)) ih

theorem successor_bound (choices : List Row) (keep : List Nat → Bool) :
    restricted choices keep ≤ bound choices := by
  induction choices generalizing keep with
  | nil => simp [restricted, bound]
           split <;> simp
  | cons row tail ih =>
    rw [restricted, bound]
    exact row_le row (fun i => restricted tail fun v => keep (i :: v))
      (bound tail) (fun _ => ih _)

theorem unrestricted (choices : List Row) :
    restricted choices (fun _ => true) = bound choices := by
  induction choices with
  | nil => rfl
  | cons row tail ih =>
    rw [restricted, bound]
    simp only [ih]
    generalize bound tail = C
    clear ih
    induction row with
    | nil => simp
    | cons a r h =>
      simp only [List.map_cons, List.sum_cons, Nat.add_mul, h]

/-- A scalar real component of the low and matching errors, with one
    common denominator. The second column keeps the transition weights. -/
def total : List (Int × Int) → Int
  | [] => 0
  | (a,b) :: l => a+b+total l

theorem split_budget (xs : List (Int × Int)) (k : Int)
    (h : ∀ p ∈ xs, p.1 ≤ k ∧ p.2 ≤ k) :
    total xs ≤ xs.length * (k+k) := by
  induction xs with
  | nil => simp [total]
  | cons p l ih =>
    obtain ⟨a, b⟩ := p
    have hf := h (a,b) (by simp)
    have ht := ih (fun v hv => h v (List.mem_cons_of_mem _ hv))
    simp only [total, List.length_cons, Int.natCast_add, Int.natCast_one,
      Int.add_mul, Int.one_mul]
    simp only at hf
    omega

theorem some_large (xs : List (Int × Int)) (k : Int)
    (h : xs.length * (k+k) < total xs) :
    ∃ p ∈ xs, k < p.1 ∨ k < p.2 := by
  apply Classical.byContradiction
  intro hn
  exact Int.not_le.mpr h (split_budget xs k (by
    intro p hp
    constructor
    · exact Int.not_lt.mp fun bad => hn ⟨p,hp,Or.inl bad⟩
    · exact Int.not_lt.mp fun bad => hn ⟨p,hp,Or.inr bad⟩))

/-- Conditional on the two quadratic estimates in §6, after clearing
    denominators. u is squared length, x the lower-window part, d the
    squared overlap norm. -/
theorem local_projection (u x d : Nat) (h : 289*u ≤ 637*d)
    (h' : 64*d + 63*x ≤ 64*u) : 5*x ≤ 3*u := by
  omega

/-- Hilbert-Schmidt accounting after the projection diagonal estimate.
    All quantities have a common multiplier. g is the off-site gap in
    reciprocal integer units. -/
theorem projection_leakage (r diag off leak g : Nat)
    (h : diag + off = r) (hd : 5*diag ≤ 3*r)
    (he : off ≤ 2*(g*leak)) : r ≤ 5*(g*leak) := by
  omega

#print axioms row_le
#print axioms successor_bound
#print axioms unrestricted
#print axioms split_budget
#print axioms some_large
#print axioms local_projection
#print axioms projection_leakage

end RelativeShift

import Lean

/-!
Integer versions of the finite accounting in (11), (13), (15), after clearing
positive denominators. The spectral and conditional analytic estimates are inputs.
-/
namespace Coherence

/-- The two row squares, the two sums of box squares, and the parallel trace
    after absorbing fixed dimension factors into the two row bounds. -/
structure Entry where
  f : Nat
  z : Nat
  fBox : Nat
  zBox : Nat
  cost : Nat

def dominated (e : Entry) := e.cost ≤ e.f ∧ e.cost ≤ e.z

def charge (p q : Nat) (e : Entry) :=
  if q * e.f ≤ p * e.fBox ∨ q * e.z ≤ p * e.zBox then e.cost else 0

theorem one_price (p q : Nat) (e : Entry) (h : dominated e) :
    q * charge p q e ≤ p * (e.fBox + e.zBox) := by
  rw [charge, Nat.mul_add]
  split
  · next hs =>
      rcases hs with hf | hz
      · exact Nat.le_trans (Nat.mul_le_mul_left q h.1)
          (Nat.le_trans hf (Nat.le_add_right _ _))
      · exact Nat.le_trans (Nat.mul_le_mul_left q h.2)
          (Nat.le_trans hz (Nat.le_add_left _ _))
  · simp

/-- The chosen small side may differ at every height. -/
theorem all_prices (p q : Nat) (es : List Entry)
    (h : ∀ e ∈ es, dominated e) :
    q * (es.map (charge p q)).sum ≤ p * (es.map (fun e => e.fBox + e.zBox)).sum := by
  induction es with
  | nil => simp
  | cons e es ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    have h1 := one_price p q e (h e (by simp))
    rw [Nat.mul_add] at h1
    exact Nat.add_le_add h1 (ih (fun a ha => h a (List.mem_cons_of_mem _ ha)))

/-- A chosen representative in the greedy scan controls every excluded point. -/
theorem displaced (wi gi pi gj pj gap t : Int)
    (hw : -(gap) ≤ wi - gi ∧ wi - gi ≤ gap)
    (hg : -t ≤ gi - gj ∧ gi - gj ≤ t)
    (hp : -t ≤ pi - pj ∧ pi - pj ≤ t)
    (fit : gj = pj) :
    -(gap + 2*t) ≤ wi - pi ∧ wi - pi ≤ gap + 2*t := by
  omega

/-- Bound a symmetric interval by its two one-sided counts and zero. -/
theorem reflected (m left right origin n : Nat)
    (hl : left ≤ m) (hr : right ≤ m) (hz : origin ≤ 1)
    (count : n ≤ left + right + origin) : n ≤ 2*m + 1 := by
  omega

/-- T and the two positive margins in the box length can be chosen
    independently of the cutoff. Here D is A times sigma, rounded down. -/
theorem exponents (b T A D : Nat)
    (ha : 4*(T+b+5) < A) (hd : 4*(T+b+5) ≤ D) :
    let s := b+3
    let P := T+2
    let B := T+b+3
    b+2+4 ≤ 2*s ∧ b+2*T+4 ≤ 2*B ∧ 2*T+4 ≤ 2*P ∧
    2*T+b+2+4 ≤ D ∧ 2*(b+1+P)+b+8 ≤ 2*A := by
  dsimp
  omega

/-- Finite integration of the good cost and the exceptional price,
    with a common denominator for all draw weights. -/
structure Draw where
  mass : Nat
  trace : Nat
  goodCost : Nat
  bad : Bool

def rare (x : Draw) := if x.bad then x.mass else 0

theorem integrate (xs : List Draw) (W : Nat)
    (h : ∀ x ∈ xs, x.trace ≤ x.goodCost + (if x.bad then W else 0)) :
    (xs.map fun x => x.mass * x.trace).sum ≤
      (xs.map fun x => x.mass * x.goodCost).sum + W * (xs.map rare).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have h1 := Nat.mul_le_mul_left x.mass (h x (by simp))
    have h2 := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    rw [Nat.mul_add] at h1
    simp only [List.map_cons, List.sum_cons, Nat.mul_add, rare]
    cases hb : x.bad <;> simp only [hb, Bool.false_eq_true, if_false, if_true,
      Nat.mul_zero, Nat.mul_comm W x.mass] at * <;> omega

/-- Perturbation of a single qualifying center at the two thresholds
    in (19). The inequalities are applied on both ends of the same draw. -/
theorem threshold (u v bar err : Nat)
    (h : u ≤ bar + err) (h' : bar ≤ u + err) (hv : v ≤ err) :
    (16*err < u → v + 8*err < bar) ∧
    (8*err < bar → v + 4*err < u) := by
  omega

theorem polynomial_margins (b T A D : Nat)
    (ha : 4*(T+b+5) < A) (hd : 4*(T+b+5) ≤ D) :
    let B := T+b+3
    let J := B+2*T+4
    2*b+J+2+4 ≤ D ∧ 2*b+J+1+4 ≤ A ∧ b < J := by
  dsimp
  omega

#print axioms one_price
#print axioms all_prices
#print axioms displaced
#print axioms reflected
#print axioms exponents
#print axioms integrate
#print axioms threshold
#print axioms polynomial_margins

end Coherence

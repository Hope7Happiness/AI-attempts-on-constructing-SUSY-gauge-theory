import PfaffianScaling

/-!
# The Pfaffian with one chiral mass is a pure power

`P` counts the fields of positive chirality in a list of `2 n` fields. The pairing is `m A` between
two positive fields, `M` between opposite chiralities, and zero between two negative fields.
Then the Pfaffian is `m^(P-n)` times its value at `m = 1`, and it vanishes for `P < n`.
See `ChiralMassPolynomial.md`.
-/

namespace ChiralMassPolynomial
open PfaffianAlternation PfaffianBlocking PfaffianScaling

variable {W U V : Type}

/-- A field: an integer coefficient, its chirality, and a label. -/
abbrev Field (W : Type) := Int × (Bool × W)

/-- The pairing with the chiral mass `m`. `A` pairs positive fields, `M x y` pairs a positive `x`
with a negative `y`. -/
def pairing (A M : W → W → Int) (m : Int) (x y : Field W) : Int :=
  x.1 * y.1 *
    match x.2.1, y.2.1 with
    | true, true => m * A x.2.2 y.2.2
    | true, false => M x.2.2 y.2.2
    | false, true => - M y.2.2 x.2.2
    | false, false => 0

def rescale (c : Int) (x : Field W) : Field W := (c * x.1, x.2)

/-- The number of positive fields in a list. -/
def positives : List (Field W) → Nat
  | [] => 0
  | x :: l => (if x.2.1 then 1 else 0) + positives l

/-- Weight `c` for positive fields and one for negative fields. -/
def weight (c : Int) (x : Field W) : Int := if x.2.1 then c else 1

theorem pairing_skew (A M : W → W → Int) (hA : ∀ x y, A x y = - A y x) (m : Int) (x y : Field W) :
    pairing A M m x y = - pairing A M m y x := by
  obtain ⟨c, χ, u⟩ := x
  obtain ⟨d, ψ, w⟩ := y
  cases χ <;> cases ψ <;> simp only [pairing, Int.mul_zero, Int.neg_zero]
  · rw [Int.mul_comm c d, Int.mul_neg]
  · rw [Int.mul_comm c d, Int.mul_neg, Int.neg_neg]
  · rw [hA u w, Int.mul_comm c d, Int.mul_neg, Int.mul_neg]

theorem pairing_scale (A M : W → W → Int) (m c : Int) (x y : Field W) :
    pairing A M m (rescale c x) y = c * pairing A M m x y := by
  simp only [pairing, rescale, Int.mul_assoc]

theorem weight_product (c : Int) (l : List (Field W)) :
    weightProduct (l.map fun x => (weight c x, x)) = c ^ positives l := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    obtain ⟨d, χ, w⟩ := x
    simp only [List.map_cons, weightProduct, positives, ih]
    cases χ
    · simp [weight]
    · simp only [weight, if_true, Nat.add_comm 1, Int.pow_succ]
      exact Int.mul_comm _ _

/-- Scaling the positive fields by `m` in the pairing at `m = 1` gives `m` times the pairing. -/
theorem pairing_absorbs (A M : W → W → Int) (m : Int) (x y : Field W) :
    pairing A M 1 (rescale (weight m x) x) (rescale (weight m y) y) = m * pairing A M m x y := by
  obtain ⟨c, χ, u⟩ := x
  obtain ⟨d, ψ, w⟩ := y
  cases χ <;> cases ψ <;>
    simp only [pairing, rescale, weight, if_true, if_false, Int.mul_zero, Int.one_mul,
      Bool.false_eq_true]
  · ac_rfl
  · ac_rfl
  · simp only [Int.mul_assoc, Int.mul_left_comm]

theorem pf_map (b : V → V → Int) (f : U → V) (n : Nat) (l : List U) :
    pfList b n (l.map f) = pfList (fun x y => b (f x) (f y)) n l := by
  have remove (x : U) (g : List V → Int) (l : List U) :
      removeSigned b (f x) g (l.map f) =
        removeSigned (fun x y => b (f x) (f y)) x (fun w => g (w.map f)) l := by
    induction l generalizing g with
    | nil => rfl
    | cons z l ih => simp only [List.map_cons, removeSigned, ih]
  induction n generalizing l with
  | zero => cases l <;> rfl
  | succ n ih =>
    cases l with
    | nil => rfl
    | cons x l =>
      simp only [List.map_cons, pfList, remove]
      congr 1
      exact funext ih

/-- **The mass law.** For `2 n` fields with `P` positive ones, `m^n Pf_m = m^P Pf_1`. -/
theorem mass_law (A M : W → W → Int) (hA : ∀ x y, A x y = - A y x) (m : Int)
    (n : Nat) (l : List (Field W)) (hl : l.length = 2 * n) :
    m ^ n * pfList (pairing A M m) n l = m ^ positives l * pfList (pairing A M 1) n l := by
  have h1 := scale_list (pairing A M 1) rescale (fun c x y => pairing_scale A M 1 c x y)
    (pairing_skew A M hA 1) n [] (l.map fun x => (weight m x, x))
  simp only [List.nil_append, List.map_map, weight_product] at h1
  have e1 : (Prod.snd ∘ fun x : Field W => (weight m x, x)) = id := rfl
  rw [e1, List.map_id] at h1
  have e2 : (fun x : Int × Field W => match x with | (c, x) => rescale c x) ∘
      (fun x => (weight m x, x)) = fun x : Field W => rescale (weight m x) x := rfl
  rw [e2, pf_map] at h1
  have e3 : (fun x y : Field W => pairing A M 1 (rescale (weight m x) x) (rescale (weight m y) y)) =
      fun x y => m * pairing A M m x y := funext fun x => funext fun y => pairing_absorbs A M m x y
  rw [e3, scale_pairing _ m n l hl] at h1
  exact h1

private theorem pow_split (m : Int) (n k : Nat) : m ^ (n + k) = m ^ n * m ^ k := by
  induction k with
  | zero => rw [Nat.add_zero, Int.pow_zero, Int.mul_one]
  | succ k ih => rw [← Nat.add_assoc, Int.pow_succ, Int.pow_succ, ih, Int.mul_assoc]

private theorem pow_nonzero (m : Int) (hm : m ≠ 0) (n : Nat) : m ^ n ≠ 0 := by
  induction n with
  | zero => rw [Int.pow_zero]; decide
  | succ n ih => rw [Int.pow_succ]; exact Int.mul_ne_zero ih hm

/-- With at least as many positive as negative fields the Pfaffian is `m^(P - n)` times its value
at mass one. -/
theorem pure_power (A M : W → W → Int) (hA : ∀ x y, A x y = - A y x) (m : Int) (hm : m ≠ 0)
    (n k : Nat) (l : List (Field W)) (hl : l.length = 2 * n) (hp : positives l = n + k) :
    pfList (pairing A M m) n l = m ^ k * pfList (pairing A M 1) n l := by
  have h := mass_law A M hA m n l hl
  rw [hp, pow_split, Int.mul_assoc] at h
  exact Int.eq_of_mul_eq_mul_left (pow_nonzero m hm n) h

/-- With fewer positive than negative fields the Pfaffian vanishes at every mass. -/
theorem vanishes_for_wrong_sign (A M : W → W → Int) (hA : ∀ x y, A x y = - A y x)
    (n : Nat) (l : List (Field W)) (hl : l.length = 2 * n) (hp : positives l < n) :
    pfList (pairing A M 1) n l = 0 := by
  obtain ⟨k, hk⟩ := Nat.le.dest hp
  generalize hx : pfList (pairing A M 1) n l = x
  -- take the mass `|x| + 1`, which then divides `x`
  have hm : (Int.ofNat (x.natAbs + 1)) ≠ 0 := by
    intro h
    have h' : (x.natAbs + 1 : Nat) = 0 := Int.ofNat.inj h
    omega
  have h := mass_law A M hA (Int.ofNat (x.natAbs + 1)) n l hl
  have e : n = positives l + (k + 1) := by omega
  rw [hx] at h
  rw [e, pow_split, Int.mul_assoc, ← e] at h
  have h' := Int.eq_of_mul_eq_mul_left (pow_nonzero _ hm (positives l)) h
  rw [Int.pow_succ, Int.mul_comm (_ ^ k), Int.mul_assoc] at h'
  have hdvd : Int.ofNat (x.natAbs + 1) ∣ x := ⟨_, h'.symm⟩
  have hd : x.natAbs + 1 ∣ x.natAbs := by
    have := Int.natAbs_dvd_natAbs.mpr hdvd
    exact this
  rcases Nat.eq_zero_or_pos x.natAbs with h0 | h0
  · exact Int.natAbs_eq_zero.mp h0
  · exact absurd (Nat.le_of_dvd h0 hd) (Nat.not_succ_le_self _)

#print axioms pairing_skew
#print axioms pairing_scale
#print axioms weight_product
#print axioms pairing_absorbs
#print axioms pf_map
#print axioms mass_law
#print axioms pure_power
#print axioms vanishes_for_wrong_sign

end ChiralMassPolynomial

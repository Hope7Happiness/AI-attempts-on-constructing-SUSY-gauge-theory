import Std

/-! Division-free spectral-sum identities for finite integer data.
    Rational nodes and weights may also be cleared to a common denominator.
    The signed Wilson measure is not a hypothesis of positivity here. -/
namespace D05.SlabBounds

def total {A : Type} (f : A → Int) : List A → Int
  | [] => 0
  | a :: tail => f a + total f tail

structure GramAtom where
  w : Nat
  x : Int
  y : Int

private def xx (a : GramAtom) := (a.w : Int) * a.x * a.x
private def xy (a : GramAtom) := (a.w : Int) * a.x * a.y
private def yy (a : GramAtom) := (a.w : Int) * a.y * a.y

def squareTerm (a b : GramAtom) : Int :=
  let wedge := a.x*b.y - b.x*a.y
  ((a.w : Int)*b.w)*(wedge*wedge)

def pairSquares : List GramAtom → Int
  | [] => 0
  | a :: tail => total (squareTerm a) tail + pairSquares tail

local macro "int_poly" : tactic => `(tactic|
  (simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
              Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]; omega))

private theorem one_pair (a b : GramAtom) :
    squareTerm a b = xx a * yy b + yy a * xx b - xy a * xy b - xy a * xy b := by
  unfold squareTerm xx xy yy; int_poly

private theorem one_row (a : GramAtom) (l : List GramAtom) :
    total (squareTerm a) l =
    xx a * total yy l + yy a * total xx l - xy a * total xy l - xy a * total xy l := by
  induction l with
  | nil => simp [total]
  | cons b l ih => simp only [total, one_pair, ih]; int_poly

/-- The exact weighted two-column Gram determinant is the sum over all
    unordered pairs. Its summands vanish when the two row vectors are collinear. -/
theorem lagrange_identity (l : List GramAtom) :
    total xx l * total yy l - total xy l * total xy l = pairSquares l := by
  induction l with
  | nil => decide
  | cons a l ih =>
    simp only [total, pairSquares, one_row, ← ih]
    have hd : xx a * yy a = xy a * xy a := by unfold xx xy yy; ac_rfl
    simp only [Int.add_mul, Int.mul_add, hd, Int.mul_comm (total xx l) (yy a),
      Int.mul_comm (total xy l) (xy a)]
    omega

private theorem square_nonnegative (z : Int) : 0 ≤ z*z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

private theorem square_row_nonnegative (a : GramAtom) (l : List GramAtom) :
    0 ≤ total (squareTerm a) l := by
  induction l with
  | nil => exact Int.le_refl 0
  | cons b l ih =>
    exact Int.add_nonneg (Int.mul_nonneg (Int.mul_nonneg (Int.ofNat_zero_le _) (Int.ofNat_zero_le _))
      (square_nonnegative _)) ih

theorem cauchy_weighted (l : List GramAtom) :
    total xy l * total xy l ≤ total xx l * total yy l := by
  have hp : 0 ≤ pairSquares l := by
    induction l with
    | nil => decide
    | cons a l ih => exact Int.add_nonneg (square_row_nonnegative a l) ih
  have he := lagrange_identity l
  omega

structure Mode where
  weight : Nat
  s : Nat
  t : Nat

def slab (modes : List Mode) (n r : Nat) : Int :=
  total (fun a => (a.weight : Int) * (a.s:Int)^n * (a.t:Int)^r) modes

private theorem power_add (x : Int) (n r : Nat) : x^(n+r) = x^n*x^r := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [Nat.add_succ, Int.pow_succ, ih, Int.pow_succ, Int.mul_assoc]

private def atGap (n r h : Nat) (a : Mode) : GramAtom :=
  ⟨a.weight*a.s^n*a.t^r, (a.t:Int)^h, (a.s:Int)^h⟩

private theorem total_map {A B : Type} (f : B → Int) (g : A → B) (l : List A) :
    total f (l.map g) = total (fun a => f (g a)) l := by
  induction l with
  | nil => rfl
  | cons a l ih => simp [total, ih]

private theorem total_agree {A : Type} {f g : A → Int} (h : ∀ a, f a = g a) (l : List A) :
    total f l = total g l := by rw [funext h]

/-- A slab uses two nonnegative eigenvalues per mode; the two exponents
    move oppositely with the same step h at fixed total separation. -/
theorem slab_log_convex (modes : List Mode) (n r h : Nat) :
    slab modes (n+h) (r+h) * slab modes (n+h) (r+h)
      ≤ slab modes n (r+h+h) * slab modes (n+h+h) r := by
  have hxy : total xy (modes.map (atGap n r h)) = slab modes (n+h) (r+h) := by
    rw [total_map]; apply total_agree; intro a
    simp only [xy, atGap, Int.natCast_mul, Int.natCast_pow, power_add]
    ac_rfl
  have hxx : total xx (modes.map (atGap n r h)) = slab modes n (r+h+h) := by
    rw [total_map]; apply total_agree; intro a
    simp only [xx, atGap, Int.natCast_mul, Int.natCast_pow, power_add]
    ac_rfl
  have hyy : total yy (modes.map (atGap n r h)) = slab modes (n+h+h) r := by
    rw [total_map]; apply total_agree; intro a
    simp only [yy, atGap, Int.natCast_mul, Int.natCast_pow, power_add]
    ac_rfl
  simpa only [hxy,hxx,hyy] using cauchy_weighted (modes.map (atGap n r h))

/-- A lower ratio p/q at one positive slab propagates to its neighbour.
    This statement clears all denominators before comparing. -/
theorem propagate_ratio (a b c p q : Int) (ha : 0 < a) (hb : 0 ≤ b) (hq : 0 ≤ q)
    (local_bound : p*a ≤ q*b) (convexity : b*b ≤ a*c) : p*b ≤ q*c := by
  have h1 := Int.mul_le_mul_of_nonneg_right local_bound hb
  have h2 := Int.mul_le_mul_of_nonneg_left convexity hq
  apply Int.le_of_mul_le_mul_right (a := a) _ ha
  calc
    p*b*a = p*a*b := by ac_rfl
    _ ≤ q*b*b := h1
    _ = q*(b*b) := by ac_rfl
    _ ≤ q*(a*c) := h2
    _ = q*c*a := by ac_rfl

/-- On any finite progression a single ratio and local convexity propagate
    the lower bound all the way to the kth slab. -/
theorem progression_floor (b : Nat → Int) (N : Nat) (p q : Int)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (pos : ∀ i ≤ N, 0 < b i)
    (conv : ∀ i, i+2 ≤ N → b (i+1)*b (i+1) ≤ b i*b (i+2))
    (start : p*b 0 ≤ q*b 1) (k : Nat) (hk : k ≤ N) : p^k * b 0 ≤ q^k * b k := by
  have ratio : ∀ i, i+1 ≤ N → p*b i ≤ q*b (i+1) := by
    intro i
    induction i with
    | zero => intro h; exact start
    | succ i ih =>
      intro hi
      exact propagate_ratio (b i) (b (i+1)) (b (i+2)) p q (pos i (by omega))
        (Int.le_of_lt (pos (i+1) (by omega))) hq (ih (by omega)) (conv i hi)
  induction k with
  | zero => simp
  | succ k ih =>
    have h1 := Int.mul_le_mul_of_nonneg_left (ih (by omega)) hp
    have h2 := Int.mul_le_mul_of_nonneg_left (ratio k hk) (show 0 ≤ q^k from Int.pow_nonneg hq)
    rw [Int.pow_succ, Int.pow_succ]
    calc
      p^k*p*b 0 = p*(p^k*b 0) := by ac_rfl
      _ ≤ p*(q^k*b k) := h1
      _ = q^k*(p*b k) := by ac_rfl
      _ ≤ q^k*(q*b (k+1)) := h2
      _ = q^k*q*b (k+1) := by ac_rfl

#print axioms progression_floor
#print axioms lagrange_identity
#print axioms cauchy_weighted
#print axioms slab_log_convex
#print axioms propagate_ratio
end D05.SlabBounds

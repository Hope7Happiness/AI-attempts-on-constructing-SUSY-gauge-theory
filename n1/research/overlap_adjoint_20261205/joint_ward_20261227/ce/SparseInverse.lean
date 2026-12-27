import Std

/-!
Integer left-inverse certificates, one target coordinate at a time.
A row is a list of (column, coefficient) pairs. Strictly increasing indices
and omission of zeros suffice for canonical sparse arithmetic. Soundness
itself needs neither invariant. A missing matrix row can be defined as [].
-/

namespace SparseInverse

abbrev Row := List (Nat × Int)

def dot (r : Row) (x : Nat → Int) : Int :=
  r.foldr (fun p t => p.2 * x p.1 + t) 0

def Killed (A : Nat → Row) (x : Nat → Int) : Prop :=
  ∀ j : Nat, dot (A j) x = 0

private def emit (i : Nat) (a : Int) (r : Row) : Row :=
  if a = 0 then r else (i, a) :: r

def scale (c : Int) (r : Row) : Row :=
  r.foldr (fun p t => emit p.1 (c * p.2) t) []

/-- Scan the right row until its index reaches the left head. The continuation
merges the remaining left row. All recursion here is structural. -/
private def sweep (i : Nat) (a : Int) (next : Row → Row) : Row → Row
  | [] => (i, a) :: next []
  | (j, b) :: ys =>
    if i < j then (i, a) :: next ((j, b) :: ys)
    else if j < i then (j, b) :: sweep i a next ys
    else emit i (a + b) (next ys)

def merge (r s : Row) : Row :=
  r.foldr (fun p next => sweep p.1 p.2 next) id s

private theorem dot_cons (i : Nat) (a : Int) (r : Row) (x : Nat → Int) :
    dot ((i, a) :: r) x = a * x i + dot r x := rfl

private theorem dot_emit (i : Nat) (a : Int) (r : Row) (x : Nat → Int) :
    dot (emit i a r) x = a * x i + dot r x := by
  unfold emit
  split
  · subst a
    rw [Int.zero_mul, Int.zero_add]
  · rfl

theorem dot_scale (c : Int) (r : Row) (x : Nat → Int) :
    dot (scale c r) x = c * dot r x := by
  induction r with
  | nil => exact (Int.mul_zero c).symm
  | cons p ps ih =>
    rcases p with ⟨i, a⟩
    change dot (emit i (c * a) (scale c ps)) x = c * (a * x i + dot ps x)
    rw [dot_emit, ih, Int.mul_add, Int.mul_assoc]

private theorem dot_sweep (i : Nat) (a : Int) (next : Row → Row)
    (x : Nat → Int) (v : Int) (h : ∀ s, dot (next s) x = v + dot s x) (s : Row) :
    dot (sweep i a next s) x = (a * x i + v) + dot s x := by
  induction s with
  | nil => rw [sweep, dot_cons, h, Int.add_assoc]
  | cons p ys ih =>
    rcases p with ⟨j, b⟩
    rw [sweep]
    split
    · rw [dot_cons, h, Int.add_assoc]
    · rename_i hij
      split
      · rw [dot_cons, ih, dot_cons, Int.add_left_comm]
      · rename_i hji
        have he : i = j := Nat.le_antisymm (Nat.le_of_not_lt hji) (Nat.le_of_not_lt hij)
        subst j
        rw [dot_emit, h, dot_cons, Int.add_mul, Int.add_assoc, Int.add_assoc,
            Int.add_left_comm (b * x i) v]

theorem dot_merge (r s : Row) (x : Nat → Int) :
    dot (merge r s) x = dot r x + dot s x := by
  induction r generalizing s with
  | nil => exact (Int.zero_add (dot s x)).symm
  | cons p ps ih =>
    rcases p with ⟨i, a⟩
    exact dot_sweep i a (merge ps) x (dot ps x) ih s

/-- Pair adjacent partial products before merging the next level. -/
private def pairs : List Row → List Row
  | [] => []
  | [r] => [r]
  | r :: s :: rest => merge r s :: pairs rest

private def sumRows : Nat → List Row → Row
  | 0, rs => rs.foldr merge []
  | n + 1, rs => match rs with
    | [] => []
    | [r] => r
    | r :: s :: rest => sumRows n (merge r s :: pairs rest)

/-- Nine pairing levels suffice for 512 weights. The fallback folds all
remaining rows, so longer witnesses are still checked in full. -/
def product (A : Nat → Row) (w : Row) : Row :=
  sumRows 9 (w.map (fun p => scale p.2 (A p.1)))

private def total (rs : List Row) (x : Nat → Int) : Int :=
  rs.foldr (fun r t => dot r x + t) 0

private theorem total_pairs (rs : List Row) (x : Nat → Int) :
    total (pairs rs) x = total rs x := by
  induction rs using pairs.induct with
  | case1 => rfl
  | case2 => rfl
  | case3 r s rest ih =>
    change dot (merge r s) x + total (pairs rest) x =
      dot r x + (dot s x + total rest x)
    rw [dot_merge, ih, Int.add_assoc]

private theorem dot_sumRows (n : Nat) (rs : List Row) (x : Nat → Int) :
    dot (sumRows n rs) x = total rs x := by
  induction n generalizing rs with
  | zero =>
    induction rs with
    | nil => rfl
    | cons r rs ih =>
      change dot (merge r (sumRows 0 rs)) x = dot r x + total rs x
      rw [dot_merge, ih]
  | succ n ih =>
    match rs with
    | [] => rfl
    | [r] => exact (Int.add_zero (dot r x)).symm
    | r :: s :: rest =>
      change dot (sumRows n (pairs (r :: s :: rest))) x = _
      rw [ih, total_pairs]

theorem dot_product (A : Nat → Row) (w : Row) (x : Nat → Int) :
    dot (product A w) x = dot w (fun j => dot (A j) x) := by
  rw [product, dot_sumRows]
  induction w with
  | nil => rfl
  | cons p ps ih =>
    rcases p with ⟨j, c⟩
    change dot (scale c (A j)) x +
      total (ps.map (fun p => scale p.2 (A p.1))) x =
      c * dot (A j) x + dot ps (fun k => dot (A k) x)
    rw [dot_scale, ih]

/-- Exact singleton check with a nonzero denominator. -/
def check (A : Nat → Row) (w : Row) (i : Nat) (d : Int) : Bool :=
  match product A w with
  | [(k, c)] => decide (k = i ∧ c = d ∧ d ≠ 0)
  | _ => false

theorem checked (A : Nat → Row) (w : Row) (i : Nat) (d : Int)
    (h : check A w i d = true) : product A w = [(i, d)] ∧ d ≠ 0 := by
  cases e : product A w with
  | nil => rw [check, e] at h; contradiction
  | cons p ps =>
    rcases p with ⟨k, c⟩
    cases ps with
    | nil =>
      rw [check, e] at h
      change decide (k = i ∧ c = d ∧ d ≠ 0) = true at h
      obtain ⟨hk, hc, hd⟩ := of_decide_eq_true h
      exact ⟨by rw [hk, hc], hd⟩
    | cons => rw [check, e] at h; contradiction

theorem check_iff (A : Nat → Row) (w : Row) (i : Nat) (d : Int) :
    check A w i d = true ↔ product A w = [(i, d)] ∧ d ≠ 0 := by
  refine ⟨checked A w i d, ?_⟩
  rintro ⟨hp, hd⟩
  rw [check, hp]
  change decide (i = i ∧ d = d ∧ d ≠ 0) = true
  exact decide_eq_true ⟨rfl, rfl, hd⟩

theorem action (A : Nat → Row) (w : Row) (i : Nat) (d : Int)
    (h : check A w i d = true) (x : Nat → Int) :
    dot w (fun j => dot (A j) x) = d * x i := by
  rw [← dot_product, (checked A w i d h).1, dot_cons]
  exact Int.add_zero _

private theorem dot_zero (w : Row) (y : Nat → Int) (hy : ∀ j, y j = 0) :
    dot w y = 0 := by
  induction w with
  | nil => rfl
  | cons p ps ih =>
    rcases p with ⟨j, c⟩
    rw [dot_cons, hy, Int.mul_zero, Int.zero_add, ih]

theorem sound (A : Nat → Row) (w : Row) (i : Nat) (d : Int)
    (h : check A w i d = true) : ∀ x : Nat → Int, Killed A x → x i = 0 := by
  intro x hx
  have hz : d * x i = 0 :=
    (action A w i d h x).symm.trans (dot_zero w (fun j => dot (A j) x) hx)
  exact (Int.mul_eq_zero.mp hz).resolve_left (checked A w i d h).2

/-- Optional aggregation of coordinate theorems over a half-open interval.
The common endpoint in join prevents accidental gaps between blocks. -/
def Covers (A : Nat → Row) (lo hi : Nat) : Prop :=
  ∀ x : Nat → Int, Killed A x → ∀ i : Nat, lo ≤ i → i < hi → x i = 0

theorem Covers.empty (A : Nat → Row) (i : Nat) : Covers A i i := by
  intro _ _ _ hle hlt
  exact False.elim (Nat.not_le_of_lt hlt hle)

theorem Covers.one {A : Nat → Row} {i : Nat}
    (h : ∀ x : Nat → Int, Killed A x → x i = 0) : Covers A i (i + 1) := by
  intro x hx j hlo hhi
  have e : j = i := Nat.le_antisymm (Nat.le_of_lt_succ hhi) hlo
  exact e.symm ▸ h x hx

theorem Covers.join {A : Nat → Row} {lo mid hi : Nat}
    (left : Covers A lo mid) (right : Covers A mid hi) : Covers A lo hi := by
  intro x hx i hlo hhi
  exact (Nat.lt_or_ge i mid).elim
    (fun h => left x hx i hlo h) (fun h => right x hx i h hhi)

theorem Covers.prefix {A : Nat → Row} {n : Nat} (h : Covers A 0 n) :
    ∀ x : Nat → Int, Killed A x → ∀ i : Nat, i < n → x i = 0 :=
  fun x hx i hi => h x hx i (Nat.zero_le i) hi

#print axioms dot_scale
#print axioms dot_merge
#print axioms dot_product
#print axioms checked
#print axioms check_iff
#print axioms action
#print axioms sound
#print axioms Covers.empty
#print axioms Covers.one
#print axioms Covers.join
#print axioms Covers.prefix

end SparseInverse

/- Small kernel-reduction tests, including an uncancelled suffix with a
   correct leading term. The examples have their own namespace. -/
namespace SparseInverse.Example

def r0 : Row := [(0, 2), (1, 1)]
def r1 : Row := [(0, 1), (1, 2)]
def A (j : Nat) : Row := if j < 1 then r0 else if j < 2 then r1 else []
def w0 : Row := [(0, 2), (1, -1)]
def w1 : Row := [(0, -1), (1, 2)]

theorem col0 : ∀ x : Nat → Int, Killed A x → x 0 = 0 :=
  sound A w0 0 3 (by rfl)

theorem col1 : ∀ x : Nat → Int, Killed A x → x 1 = 0 :=
  sound A w1 1 3 (by rfl)

theorem both : Covers A 0 2 := Covers.join (Covers.one col0) (Covers.one col1)

theorem allCols : ∀ x : Nat → Int, Killed A x → ∀ i : Nat, i < 2 → x i = 0 :=
  both.prefix

example : check A [(0, -2), (1, 1)] 0 (-3) = true := by rfl
example : check A w0 1 3 = false := by rfl
example : check A w0 0 4 = false := by rfl
example : check A [(0, 2), (1, 1)] 0 3 = false := by rfl
example : check A [(0, 1)] 0 2 = false := by rfl
example : check A [] 0 0 = false := by rfl
example : check A [(3, 1)] 0 1 = false := by rfl
example (B : Nat → Row) (w : Row) (i : Nat) : check B w i 0 = false := by
  cases h : check B w i 0 with
  | false => rfl
  | true => exact False.elim ((checked B w i 0 h).2 rfl)

private def chain (j : Nat) : Row :=
  if j < 4 then [(j, 1), (j + 1, -1)] else if j = 4 then [(4, 1)] else []

example : check chain [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1)] 0 1 = true := by rfl
example : check chain [(0, 1), (1, 1), (2, 1), (3, 1)] 0 1 = false := by rfl

#print axioms col0
#print axioms col1
#print axioms both
#print axioms allCols

end SparseInverse.Example

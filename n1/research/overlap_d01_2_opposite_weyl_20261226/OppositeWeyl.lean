import Lean

/-!
Finite, denominator-cleared part of the two-row bound. For one quaternionic
quartet a common positive denominator scales (c², 1-c², c sqrt(1-c²))
to (v,w,r). The weights are nonnegative after taking absolute values.
Only proportionality matters. The gauge integral is outside this file.
-/
namespace OppositeWeyl

structure Block where
  v : Nat
  w : Nat
  r : Nat
  phase : r * r = v * w
  weight : Nat
  low : Bool

def vacuum : List Block → Nat
  | [] => 1
  | b :: xs => b.v * vacuum xs

/-- Mark exactly one quartet. On every other quartet keep the original vacuum. -/
def mark (f : Block → Nat) : List Block → Nat
  | [] => 0
  | b :: xs => f b * vacuum xs + b.v * mark f xs

def lowPair (b : Block) := if b.low then b.weight * b.r else 0
def lowSquare (b : Block) := if b.low then b.weight * (b.v + b.w) else 0

theorem product_split (xs ys : List Block) :
    vacuum (xs ++ ys) = vacuum xs * vacuum ys := by
  induction xs with
  | nil => simp [vacuum]
  | cons b xs ih => simp only [List.cons_append, vacuum, ih, Nat.mul_assoc]

theorem mark_split (f : Block → Nat) (xs ys : List Block) :
    mark f (xs ++ ys) = mark f xs * vacuum ys + vacuum xs * mark f ys := by
  induction xs with
  | nil => simp [mark, vacuum]
  | cons b xs ih =>
    simp only [List.cons_append, mark, vacuum, ih, product_split, Nat.mul_add,
      Nat.add_mul, Nat.mul_assoc, Nat.add_assoc]

/-- The fully used mark survives a four-coordinate kernel. The two-row mark dies. -/
theorem kernel_rule (xs ys : List Block) (b : Block) (h : b.v = 0) :
    mark Block.w (xs ++ b :: ys) = vacuum xs * (b.w * vacuum ys) ∧
    mark lowPair (xs ++ b :: ys) = 0 := by
  have hr : b.r = 0 := by
    have hp := b.phase
    rw [h, Nat.zero_mul] at hp
    exact (Nat.mul_eq_zero.mp hp).elim id id
  rw [mark_split, mark_split lowPair]
  simp [mark, vacuum, lowPair, hr, h]

private theorem square_le {x y : Nat} (h : x*x ≤ y*y) : x ≤ y := by
  by_cases h' : x ≤ y
  · exact h'
  have h1 : y+1 ≤ x := by omega
  have h2 := Nat.mul_le_mul h1 h1
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one] at h2
  omega

theorem one_block (A B : Nat) (b : Block)
    (h : b.low = true → (B*B)*b.v ≤ (A*A)*(b.v+b.w)) :
    B * lowPair b ≤ A * lowSquare b := by
  by_cases hl : b.low = true
  · have h1 := Nat.mul_le_mul_right b.w (h hl)
    have h2 := Nat.mul_le_mul_left (A*A*(b.v+b.w)) (Nat.le_add_left b.w b.v)
    have h3 : B*b.r ≤ A*(b.v+b.w) := by
      apply square_le
      rw [Nat.mul_mul_mul_comm B b.r B b.r, b.phase,
        Nat.mul_mul_mul_comm A (b.v+b.w) A (b.v+b.w), ← Nat.mul_assoc,
        ← Nat.mul_assoc (A*A)]
      exact Nat.le_trans h1 h2
    simp only [lowPair, lowSquare, hl, if_true]
    rw [Nat.mul_left_comm B, Nat.mul_left_comm A]
    exact Nat.mul_le_mul_left _ h3
  · simp [lowPair, lowSquare, hl]

/-- Arbitrary list length, degeneracies, mixtures of selected and unselected heights.
    A/B is the dimensionless singular-height cutoff, with no division at v=0. -/
theorem sharp_bound (A B : Nat) (xs : List Block)
    (h : ∀ b ∈ xs, b.low = true → (B*B)*b.v ≤ (A*A)*(b.v+b.w)) :
    B * mark lowPair xs ≤ A * mark lowSquare xs := by
  induction xs with
  | nil => simp [mark]
  | cons b xs ih =>
    have hb := one_block A B b (h b List.mem_cons_self)
    have ht := ih (fun c hc => h c (List.mem_cons_of_mem b hc))
    simp only [mark, Nat.mul_add B, Nat.mul_add A]
    rw [← Nat.mul_assoc B, ← Nat.mul_assoc A, Nat.mul_left_comm B b.v, Nat.mul_left_comm A b.v]
    exact Nat.add_le_add (Nat.mul_le_mul_right _ hb) (Nat.mul_le_mul_left _ ht)

/-- Finite quadrature, with unsquared vacuum normalization on both sides. -/
theorem weighted_bound (A B : Nat) (samples : List (Nat × List Block))
    (h : ∀ s ∈ samples, ∀ b ∈ s.2, b.low = true → (B*B)*b.v ≤ (A*A)*(b.v+b.w)) :
    B * (samples.map fun s => s.1 * mark lowPair s.2).sum ≤
    A * (samples.map fun s => s.1 * mark lowSquare s.2).sum := by
  induction samples with
  | nil => simp
  | cons s ss ih =>
    have hp := sharp_bound A B s.2 (h s List.mem_cons_self)
    have ht := ih (fun t h' => h t (List.mem_cons_of_mem s h'))
    simp only [List.map_cons, List.sum_cons, Nat.mul_add B, Nat.mul_add A]
    rw [Nat.mul_left_comm B s.1, Nat.mul_left_comm A s.1]
    exact Nat.add_le_add (Nat.mul_le_mul_left _ hp) ht

private theorem twice_le_square (x y : Nat) : x*y + x*y ≤ x*x + y*y := by
  rcases Nat.le_total x y with h|h
  · obtain ⟨z, rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm z x]
    omega
  · obtain ⟨z, rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm z y]
    omega

private theorem gram_add {x y a b c d : Nat} (h : x*x ≤ a*b) (k : y*y ≤ c*d) :
    (x+y)*(x+y) ≤ (a+c)*(b+d) := by
  have m : x*y*(x*y) ≤ a*d*(c*b) := by
    rw [Nat.mul_mul_mul_comm x y x y, Nat.mul_mul_mul_comm a d c b,
        Nat.mul_comm d b, Nat.mul_mul_mul_comm a c b d]
    exact Nat.mul_le_mul h k
  have t : x*y+x*y ≤ a*d+c*b := by
    apply square_le
    have hm := twice_le_square (a*d) (c*b)
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm (c*b) (a*d)]
    omega
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm y x]
  omega

theorem finite_cauchy {ι : Type} (I : List ι) (t f g : ι → Nat)
    (h : ∀ i ∈ I, t i * t i ≤ f i * g i) :
    (I.map t).sum * (I.map t).sum ≤ (I.map f).sum * (I.map g).sum := by
  induction I with
  | nil => simp
  | cons i is ih =>
    simp only [List.map_cons, List.sum_cons]
    exact gram_add (h i List.mem_cons_self) (ih fun j hj => h j (List.mem_cons_of_mem i hj))

/-- A quadrature point and a quartet. The common factor includes the other
    vacuum blocks. The amplitudes are row lengths in the chosen block. -/
structure Entry where
  b : Block
  common : Nat
  left : Nat
  right : Nat

def pairCost (B : Nat) (e : Entry) :=
  B * (e.common * (e.left * e.right * lowPair e.b))

def rowCost (A : Nat) (p : Entry → Nat) (e : Entry) :=
  A * (e.common * (p e * p e * lowSquare e.b))

/-- Both row squares and the product use the same sample, weight and cutoff.
    Degenerate heights may be grouped by the triangle inequality. -/
theorem two_rows (A B : Nat) (samples : List Entry)
    (h : ∀ e ∈ samples, e.b.low = true → B*B*e.b.v ≤ A*A*(e.b.v+e.b.w)) :
    (samples.map (pairCost B)).sum * (samples.map (pairCost B)).sum ≤
    (samples.map (rowCost A Entry.left)).sum * (samples.map (rowCost A Entry.right)).sum := by
  apply finite_cauchy
  intro e he
  have k := Nat.mul_le_mul_left (e.common * (e.left * e.right)) (one_block A B e.b (h e he))
  have h1 : pairCost B e ≤ A * (e.common * (e.left * e.right * lowSquare e.b)) := by
    unfold pairCost
    simpa only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using k
  apply Nat.le_trans (Nat.mul_le_mul h1 h1)
  unfold rowCost
  exact Nat.le_of_eq (by ac_rfl)

#print axioms two_rows
#print axioms finite_cauchy
#print axioms product_split
#print axioms mark_split
#print axioms kernel_rule
#print axioms one_block
#print axioms sharp_bound
#print axioms weighted_bound

end OppositeWeyl

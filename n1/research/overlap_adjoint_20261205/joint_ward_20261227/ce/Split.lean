import CharZero

/-!
A direct middle exactness test. Numerals and integer products reduce in the kernel.
No rank computation, sign assumption, finiteness of the carrier or choice of bases
over the target field is used by the soundness proof.
-/
namespace SparseInverse
namespace Split
universe u

abbrev Mat := Nat → Row

def inside (r : Row) (n : Nat) : Bool := r.all fun p => decide (p.1 < n)

def batch (test : Nat → Bool) (lo : Nat) : Nat → Bool
  | 0 => true
  | n + 1 => batch test lo n && test (lo + n)

def On (test : Nat → Bool) (lo hi : Nat) : Prop :=
  ∀ i : Nat, lo ≤ i → i < hi → test i = true

theorem On.batch_ok {test : Nat → Bool} {lo n : Nat} (h : batch test lo n = true) :
    On test lo (lo + n) := by
  induction n with
  | zero =>
    intro i hl hu
    exact False.elim (Nat.not_le_of_lt hu hl)
  | succ n ih =>
    have hh := Bool.and_eq_true _ _ |>.mp h
    intro i hl hu
    rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hu) with he | he
    · exact he.symm ▸ hh.2
    · exact ih hh.1 i hl he

theorem On.join {t : Nat → Bool} {l m n : Nat} (a : On t l m) (b : On t m n) :
    On t l n := by
  intro i hl hu
  exact (Nat.lt_or_ge i m).elim (fun h => a i hl h) (fun h => b i h hu)

def shift (n : Nat) (s : Row) : Row := s.map fun p => (p.1 + n, p.2)
def stack (a : Nat) (H G : Mat) (k : Nat) : Row :=
  if k < a then H k else G (k - a)

/-- Entries outside the declared sizes of the two differentials are rejected. -/
def cycleTest (m : Nat) (A G : Mat) (k : Nat) : Bool :=
  inside (G k) m && decide (product A (G k) = [])

def splitTest (a b : Nat) (A G H S : Mat) (d : Int) (i : Nat) : Bool :=
  inside (A i) a && inside (S i) b &&
    check (stack a H G) (A i ++ shift a (S i)) i d

structure Witness (a m b : Nat) (A G H S : Mat) (d : Int) : Prop where
  nonzero : d ≠ 0
  square : On (cycleTest m A G) 0 b
  split : On (splitTest a b A G H S d) 0 m
  domainH : On (fun k => inside (H k) m) 0 a

variable {V : Type u} (M : ZModule V)

theorem dot_congr (r : Row) (n : Nat) (h : inside r n = true)
    (x y : Nat → V) (he : ∀ i, i < n → x i = y i) : M.dot r x = M.dot r y := by
  induction r with
  | nil => rfl
  | cons p ps ih =>
    have hh : decide (p.1 < n) = true ∧ inside ps n = true :=
      (Bool.and_eq_true _ _).mp h
    change M.add (M.smul p.2 (x p.1)) (M.dot ps x) =
           M.add (M.smul p.2 (y p.1)) (M.dot ps y)
    rw [he p.1 (of_decide_eq_true hh.1), ih hh.2]

theorem dot_append (r s : Row) (x : Nat → V) :
    M.dot (r ++ s) x = M.add (M.dot r x) (M.dot s x) := by
  induction r with
  | nil => exact (M.zero_add _).symm
  | cons p ps ih =>
    change M.add (M.smul p.2 (x p.1)) (M.dot (ps ++ s) x) =
           M.add (M.add (M.smul p.2 (x p.1)) (M.dot ps x)) (M.dot s x)
    rw [ih, M.add_assoc]

theorem dot_shift (s : Row) (a : Nat) (H G : Mat) (x : Nat → V) :
    M.dot (shift a s) (fun j => M.dot (stack a H G j) x) =
    M.dot s (fun j => M.dot (G j) x) := by
  induction s with
  | nil => rfl
  | cons p ps ih =>
    change M.add (M.smul p.2 (M.dot (stack a H G (p.1 + a)) x))
                  (M.dot (shift a ps) (fun j => M.dot (stack a H G j) x)) =
           M.add (M.smul p.2 (M.dot (G p.1) x)) (M.dot ps (fun j => M.dot (G j) x))
    have he : stack a H G (p.1 + a) = G p.1 := by
      rw [stack, if_neg (Nat.not_lt_of_ge (Nat.le_add_left a p.1)), Nat.add_sub_cancel]
    rw [he, ih]

theorem dot_smul (r : Row) (d : Int) (x : Nat → V) :
    M.smul d (M.dot r x) = M.dot r (fun i => M.smul d (x i)) := by
  induction r with
  | nil => exact M.smul_zero d
  | cons p ps ih =>
    change M.smul d (M.add (M.smul p.2 (x p.1)) (M.dot ps x)) =
           M.add (M.smul p.2 (M.smul d (x p.1))) (M.dot ps (fun i => M.smul d (x i)))
    rw [M.smul_add, ih, ← M.mul_smul, ← M.mul_smul, Int.mul_comm d]

theorem dot_cancel (A : Mat) (r : Row) (he : product A r = []) (y : Nat → V) :
    M.dot r (fun i => M.dot (A i) y) = M.zero := by
  have h : ∀ k : Nat, dot r (fun i => dot (A i) (fun j => if j = k then 1 else 0)) =
      (0 : Int) * (if (0 : Nat) = k then 1 else 0) := by
    intro k
    rw [← dot_product, he, Int.zero_mul]
    rfl
  exact (M.of_columns A r 0 0 h y).trans (M.zero_smul _)

def Kernel (G : Mat) (b : Nat) (x : Nat → V) : Prop :=
  ∀ k, k < b → M.dot (G k) x = M.zero

def Boundary (A : Mat) (m : Nat) (x : Nat → V) : Prop :=
  ∃ y : Nat → V, ∀ i, i < m → M.dot (A i) y = x i

def ExactAt (m b : Nat) (A G : Mat) : Prop :=
  ∀ x : Nat → V, Kernel M G b x ↔ Boundary M A m x

def UnitAt (d : Int) : Prop :=
  ∃ u : V → V, (∀ y, u (M.smul d y) = y) ∧ (∀ y, M.smul d (u y) = y)

def RationalAction : Prop := ∀ d, d ≠ 0 → UnitAt M d

theorem emptyExact (A G : Mat) : ExactAt M 0 0 A G := by
  intro x
  exact ⟨fun _ => ⟨(fun _ => M.zero), fun _ hn => False.elim (Nat.not_lt_zero _ hn)⟩,
    fun _ _ hn => False.elim (Nat.not_lt_zero _ hn)⟩

namespace Witness
variable {a m b : Nat} {A G H S : Mat} {d : Int} (h : Witness a m b A G H S d)
include h

theorem squareZero (x : Nat → V) (hx : Boundary M A m x) : Kernel M G b x := by
  obtain ⟨y, hy⟩ := hx
  intro k hk
  have h0 := h.square k (Nat.zero_le _) hk
  have r : inside (G k) m = true ∧ decide (product A (G k) = []) = true :=
    (Bool.and_eq_true _ _).mp h0
  exact (dot_congr M (G k) m r.1 _ x hy).symm.trans
    (dot_cancel M A (G k) (of_decide_eq_true r.2) y)

theorem identityRow (x : Nat → V) (i : Nat) (hi : i < m) :
    M.add (M.dot (A i) (fun j => M.dot (H j) x))
          (M.dot (S i) (fun j => M.dot (G j) x)) = M.smul d (x i) := by
  have h0 := h.split i (Nat.zero_le _) hi
  have p : (inside (A i) a && inside (S i) b) = true ∧
      check (stack a H G) (A i ++ shift a (S i)) i d = true :=
    (Bool.and_eq_true _ _).mp h0
  have f := M.action _ _ _ _ p.2 x
  rw [dot_append, dot_shift] at f
  have eq : ∀ j, j < a → M.dot (stack a H G j) x = M.dot (H j) x := by
    intro j hj
    rw [stack, if_pos hj]
  rw [dot_congr M (A i) a ((Bool.and_eq_true _ _).mp p.1).1 _ _ eq] at f
  exact f

theorem scaled (x : Nat → V) (hx : Kernel M G b x) (i : Nat) (hi : i < m) :
    M.dot (A i) (fun j => M.dot (H j) x) = M.smul d (x i) := by
  have r : inside (S i) b = true :=
    ((Bool.and_eq_true _ _).mp ((Bool.and_eq_true _ _).mp
        (h.split i (Nat.zero_le _) hi)).1).2
  have hz : M.dot (S i) (fun j => M.dot (G j) x) = M.zero :=
    (dot_congr M (S i) b r _ (fun _ => M.zero) hx).trans (M.dot_zero _ _ (fun _ => rfl))
  have f := h.identityRow M x i hi
  rw [hz, M.add_zero] at f
  exact f

theorem exactOfUnit (hu : UnitAt M d) : ExactAt M m b A G := by
  obtain ⟨u, hl, hr⟩ := hu
  intro x
  refine ⟨?_, h.squareZero M x⟩
  intro hx
  let y := fun j => u (M.dot (H j) x)
  refine ⟨y, ?_⟩
  intro i hi
  have ha : inside (A i) a = true :=
    ((Bool.and_eq_true _ _).mp ((Bool.and_eq_true _ _).mp
        (h.split i (Nat.zero_le _) hi)).1).1
  have eq : ∀ j, j < a → M.smul d (y j) = M.dot (H j) x := fun _ _ => hr _
  have e : M.smul d (M.dot (A i) y) = M.smul d (x i) := by
    rw [dot_smul, dot_congr M (A i) a ha _ _ eq, h.scaled M x hx i hi]
  exact (hl _).symm.trans ((congrArg u e).trans (hl _))

theorem rational (hu : RationalAction M) : ExactAt M m b A G :=
  h.exactOfUnit M (hu d h.nonzero)

end Witness
#print axioms On.batch_ok
#print axioms On.join
#print axioms emptyExact
#print axioms Witness.identityRow
#print axioms Witness.squareZero
#print axioms Witness.scaled
#print axioms Witness.exactOfUnit
#print axioms Witness.rational
end Split
end SparseInverse

import SparseInverse

/-!
Change coefficients in a checked integer row identity. Only the public API
of SparseInverse is used.
-/

namespace SparseInverse

universe u v

/-- An additive commutative monoid with a unital integer action. Additive
inverses follow by acting with -1. No cancellation hypothesis yet. -/
structure ZModule (V : Type u) where
  zero : V
  add : V → V → V
  smul : Int → V → V
  zero_add : ∀ x, add zero x = x
  add_comm : ∀ x y, add x y = add y x
  add_assoc : ∀ x y z, add (add x y) z = add x (add y z)
  zero_smul : ∀ x, smul 0 x = zero
  one_smul : ∀ x, smul 1 x = x
  smul_zero : ∀ a, smul a zero = zero
  add_smul : ∀ a b x, smul (a + b) x = add (smul a x) (smul b x)
  smul_add : ∀ a x y, smul a (add x y) = add (smul a x) (smul a y)
  mul_smul : ∀ a b x, smul (a * b) x = smul a (smul b x)

namespace ZModule

variable {V : Type u} (M : ZModule V)

/-- Only the specific d used in a certificate must act without a kernel. -/
def Regular (d : Int) : Prop := ∀ x, M.smul d x = M.zero → x = M.zero

def TorsionFree : Prop := ∀ d : Int, d ≠ 0 → M.Regular d

def dot (r : Row) (x : Nat → V) : V :=
  r.foldr (fun p t => M.add (M.smul p.2 (x p.1)) t) M.zero

def Killed (A : Nat → Row) (x : Nat → V) : Prop :=
  ∀ j, M.dot (A j) x = M.zero

theorem add_zero (x : V) : M.add x M.zero = x :=
  (M.add_comm x M.zero).trans (M.zero_add x)

theorem add_neg (x : V) : M.add x (M.smul (-1) x) = M.zero := by
  calc
    _ = M.add (M.smul 1 x) (M.smul (-1) x) := by rw [M.one_smul]
    _ = M.smul (1 + (-1)) x := (M.add_smul _ _ _).symm
    _ = M.zero := M.zero_smul x

private theorem interchange (a b c d : V) :
    M.add (M.add a b) (M.add c d) = M.add (M.add a c) (M.add b d) := by
  rw [M.add_assoc, ← M.add_assoc b c, M.add_comm b c,
      M.add_assoc c b, ← M.add_assoc]

theorem dot_zero (r : Row) (x : Nat → V) (h : ∀ i, x i = M.zero) :
    M.dot r x = M.zero := by
  induction r with
  | nil => rfl
  | cons p ps ih =>
    change M.add (M.smul p.2 (x p.1)) (M.dot ps x) = M.zero
    rw [h, M.smul_zero, M.zero_add, ih]

/-- A single rank-one increment passes through any sparse row. -/
private theorem dot_step (r : Row) (x y : Nat → V) (f : Nat → Int) (v : V)
    (h : ∀ j, y j = M.add (x j) (M.smul (f j) v)) :
    M.dot r y = M.add (M.dot r x) (M.smul (SparseInverse.dot r f) v) := by
  induction r with
  | nil => exact ((M.zero_smul v).symm.trans
      (M.zero_add (M.smul 0 v)).symm)
  | cons p ps ih =>
    change M.add (M.smul p.2 (y p.1)) (M.dot ps y) =
      M.add (M.add (M.smul p.2 (x p.1)) (M.dot ps x))
        (M.smul (p.2 * f p.1 + SparseInverse.dot ps f) v)
    rw [h, ih, M.smul_add, M.add_smul, M.mul_smul, M.interchange]

private def truncVec (x : Nat → V) (n j : Nat) : V :=
  if j < n then x j else M.zero

private def delta (n j : Nat) : Int := if j = n then 1 else 0

private theorem trunc_step (x : Nat → V) (n j : Nat) :
    M.truncVec x (n+1) j = M.add (M.truncVec x n j) (M.smul (delta n j) (x n)) := by
  by_cases e : j = n
  · subst j
    simp only [truncVec, delta, Nat.lt_succ_self, if_true,
      Nat.lt_irrefl, if_false, M.one_smul, M.zero_add]
  · have h : j < n + 1 ↔ j < n :=
      ⟨fun hj => Nat.lt_of_le_of_ne (Nat.le_of_lt_succ hj) e, Nat.lt_succ_of_lt⟩
    simp only [truncVec, delta, h, e, if_false, M.zero_smul, M.add_zero]

/-- Every sparse row depends on finitely many coordinates. No global
bound on A and no support restriction on x are needed. -/
private theorem dot_stable (r : Row) (x : Nat → V) (y : Nat → Nat → V)
    (h : ∀ j, ∃ k, ∀ n, k ≤ n → y n j = x j) :
    ∃ k, ∀ n, k ≤ n → M.dot r (y n) = M.dot r x := by
  induction r with
  | nil => exact ⟨0, fun _ _ => rfl⟩
  | cons p ps ih =>
    obtain ⟨k, hk⟩ := h p.1
    obtain ⟨l, hl⟩ := ih
    refine ⟨max k l, ?_⟩
    intro n hn
    change M.add (M.smul p.2 (y n p.1)) (M.dot ps (y n)) =
      M.add (M.smul p.2 (x p.1)) (M.dot ps x)
    rw [hk n (Nat.le_trans (Nat.le_max_left _ _) hn),
        hl n (Nat.le_trans (Nat.le_max_right _ _) hn)]

/-- An integer identity tested on all standard columns extends to any
unital integer module. This is stronger than change of coefficients for
a Boolean certificate and does not require torsion-freeness. -/
theorem of_columns (A : Nat → Row) (w : Row) (i : Nat) (d : Int)
    (h : ∀ k : Nat, SparseInverse.dot w
        (fun j => SparseInverse.dot (A j) (fun t => if t = k then 1 else 0)) =
      d * (if i = k then 1 else 0))
    (x : Nat → V) :
    M.dot w (fun j => M.dot (A j) x) = M.smul d (x i) := by
  have ht : ∀ n, M.dot w (fun j => M.dot (A j) (M.truncVec x n)) =
      M.smul d (M.truncVec x n i) := by
    intro n
    induction n with
    | zero =>
      have hz : ∀ j, M.truncVec x 0 j = M.zero := fun _ => rfl
      rw [M.dot_zero w _ (fun j => M.dot_zero (A j) _ hz), hz, M.smul_zero]
    | succ n ih =>
      have he : SparseInverse.dot w (fun j => SparseInverse.dot (A j) (delta n)) =
          d * delta n i := h n
      rw [M.dot_step w _ _ (fun j => SparseInverse.dot (A j) (delta n)) (x n)
        (fun j => M.dot_step (A j) (M.truncVec x n) (M.truncVec x (n + 1))
          (delta n) (x n) (M.trunc_step x n)), ih, he,
        M.trunc_step x n i, M.smul_add, M.mul_smul]
  have hx : ∀ j, ∃ k, ∀ n, k ≤ n → M.truncVec x n j = x j :=
    fun j => ⟨j + 1, fun _ hj => if_pos hj⟩
  obtain ⟨k, hk⟩ := M.dot_stable w (fun j => M.dot (A j) x)
    (fun n j => M.dot (A j) (M.truncVec x n))
    (fun j => M.dot_stable (A j) x (M.truncVec x) hx)
  obtain ⟨l, hl⟩ := hx i
  have he := ht (max k l)
  rw [hk _ (Nat.le_max_left k l), hl _ (Nat.le_max_right k l)] at he
  exact he

theorem action (A : Nat → Row) (w : Row) (i : Nat) (d : Int)
    (h : check A w i d = true) (x : Nat → V) :
    M.dot w (fun j => M.dot (A j) x) = M.smul d (x i) :=
  M.of_columns A w i d (fun k => SparseInverse.action A w i d h (delta k)) x

theorem sound_at (A : Nat → Row) (w : Row) (i : Nat) (d : Int)
    (h : check A w i d = true) (hr : M.Regular d)
    (x : Nat → V) (hx : M.Killed A x) : x i = M.zero :=
  hr (x i) ((M.action A w i d h x).symm.trans
    (M.dot_zero w (fun j => M.dot (A j) x) hx))

theorem sound (ht : M.TorsionFree) (A : Nat → Row) (w : Row) (i : Nat) (d : Int)
    (h : check A w i d = true) (x : Nat → V) (hx : M.Killed A x) :
    x i = M.zero :=
  M.sound_at A w i d h (ht d (checked A w i d h).2) x hx

end ZModule

/-- Retain the already checked witnesses instead of forgetting them after
specialization to Int. Different columns may use different denominators. -/
def Certified (A : Nat → Row) (lo hi : Nat) : Prop :=
  ∀ i : Nat, lo ≤ i → i < hi → ∃ w d, check A w i d = true

namespace Certified

variable {A : Nat → Row} {lo mid hi n : Nat} {V : Type u}

theorem empty (A : Nat → Row) (i : Nat) : Certified A i i := by
  intro _ hle hlt
  exact False.elim (Nat.not_le_of_lt hlt hle)

theorem one {i : Nat} {w : Row} {d : Int}
    (h : check A w i d = true) : Certified A i (i+1) := by
  intro j hlo hhi
  have e : j = i := Nat.le_antisymm (Nat.le_of_lt_succ hhi) hlo
  subst j
  exact ⟨w, d, h⟩

theorem join (left : Certified A lo mid) (right : Certified A mid hi) :
    Certified A lo hi := by
  intro i hlo hhi
  exact (Nat.lt_or_ge i mid).elim
    (fun h => left i hlo h) (fun h => right i h hhi)

theorem covers (h : Certified A lo hi) : Covers A lo hi := by
  intro x hx i hlo hhi
  obtain ⟨w, d, hc⟩ := h i hlo hhi
  exact SparseInverse.sound A w i d hc x hx

theorem interval (h : Certified A lo hi) (M : ZModule V) (ht : M.TorsionFree) :
    ∀ x : Nat → V, M.Killed A x → ∀ i, lo ≤ i → i < hi → x i = M.zero := by
  intro x hx i hlo hhi
  obtain ⟨w, d, hc⟩ := h i hlo hhi
  exact M.sound ht A w i d hc x hx

theorem «prefix» (h : Certified A 0 n) (M : ZModule V) (ht : M.TorsionFree) :
    ∀ x : Nat → V, M.Killed A x → ∀ i, i < n → x i = M.zero :=
  fun x hx i hi => h.interval M ht x hx i (Nat.zero_le i) hi

end Certified

#print axioms ZModule.add_neg
#print axioms ZModule.of_columns
#print axioms ZModule.action
#print axioms ZModule.sound_at
#print axioms ZModule.sound
#print axioms Certified.empty
#print axioms Certified.one
#print axioms Certified.join
#print axioms Certified.covers
#print axioms Certified.interval
#print axioms Certified.prefix

end SparseInverse


/-!
Restriction of scalars. Explicit assumptions in place of a hierarchy of
algebraic type classes. The scalar field and the vector carrier may live
in different universes.
-/
namespace SparseInverse
universe u v

/-- The fragment of the scalar laws used below. There is no assumption
of commutativity of multiplication, order or completeness. -/
structure Scalars (K : Type u) where
  zero : K
  one : K
  add : K → K → K
  mul : K → K → K
  cast : Int → K
  zero_add : ∀ x, add zero x = x
  add_comm : ∀ x y, add x y = add y x
  add_assoc : ∀ x y z, add (add x y) z = add x (add y z)
  zero_mul : ∀ x, mul zero x = zero
  one_mul : ∀ x, mul one x = x
  mul_zero : ∀ a, mul a zero = zero
  add_mul : ∀ a b x, mul (add a b) x = add (mul a x) (mul b x)
  mul_add : ∀ a x y, mul a (add x y) = add (mul a x) (mul a y)
  mul_assoc : ∀ a b x, mul (mul a b) x = mul a (mul b x)
  cast_zero : cast 0 = zero
  cast_one : cast 1 = one
  cast_add : ∀ a b, cast (a + b) = add (cast a) (cast b)
  cast_mul : ∀ a b, cast (a * b) = mul (cast a) (cast b)

namespace Scalars
variable {K : Type u} {V : Type v} (F : Scalars K)

def CharZero : Prop := ∀ d : Int, d ≠ 0 → F.cast d ≠ F.zero

def LeftDivision : Prop :=
  ∀ a : K, a ≠ F.zero → ∃ b, F.mul b a = F.one

structure Space (V : Type v) where
  zero : V
  add : V → V → V
  act : K → V → V
  zero_add : ∀ x, add zero x = x
  add_comm : ∀ x y, add x y = add y x
  add_assoc : ∀ x y z, add (add x y) z = add x (add y z)
  zero_act : ∀ x, act F.zero x = zero
  one_act : ∀ x, act F.one x = x
  act_zero : ∀ a, act a zero = zero
  add_act : ∀ a b x, act (F.add a b) x = add (act a x) (act b x)
  act_add : ∀ a x y, act a (add x y) = add (act a x) (act a y)
  mul_act : ∀ a b x, act (F.mul a b) x = act a (act b x)

/-- The scalar carrier is itself a left space. -/
def selfSpace : F.Space K where
  zero := F.zero
  add := F.add
  act := F.mul
  zero_add := F.zero_add
  add_comm := F.add_comm
  add_assoc := F.add_assoc
  zero_act := F.zero_mul
  one_act := F.one_mul
  act_zero := F.mul_zero
  add_act := F.add_mul
  act_add := F.mul_add
  mul_act := F.mul_assoc

namespace Space
variable {F : Scalars K} (S : F.Space V)

def restrict : ZModule V where
  zero := S.zero
  add := S.add
  smul := fun d x => S.act (F.cast d) x
  zero_add := S.zero_add
  add_comm := S.add_comm
  add_assoc := S.add_assoc
  zero_smul := by intro x; rw [F.cast_zero, S.zero_act]
  one_smul := by intro x; rw [F.cast_one, S.one_act]
  smul_zero := fun a => S.act_zero (F.cast a)
  add_smul := by intro a b x; rw [F.cast_add, S.add_act]
  smul_add := fun a => S.act_add (F.cast a)
  mul_smul := by intro a b x; rw [F.cast_mul, S.mul_act]

theorem regular {d : Int} (inv : ∃ b, F.mul b (F.cast d) = F.one) :
    S.restrict.Regular d := by
  obtain ⟨b, hb⟩ := inv
  intro x hx
  change S.act (F.cast d) x = S.zero at hx
  change x = S.zero
  calc
    x = S.act F.one x := (S.one_act x).symm
    _ = S.act (F.mul b (F.cast d)) x := by rw [hb]
    _ = S.zero := by rw [S.mul_act, hx, S.act_zero]

theorem torsionFree (ch : F.CharZero) (div : F.LeftDivision) :
    S.restrict.TorsionFree :=
  fun d hd => S.regular (div (F.cast d) (ch d hd))

end Space

/-- The integer action on the scalar carrier is the usual cast-and-multiply. -/
abbrev asZModule : ZModule K := F.selfSpace.restrict

theorem scalar_action (A : Nat → Row) (w : Row) (i : Nat) (d : Int)
    (h : check A w i d = true) (x : Nat → K) :
    F.asZModule.dot w (fun j => F.asZModule.dot (A j) x) =
      F.mul (F.cast d) (x i) :=
  F.asZModule.action A w i d h x

/-- Characteristic zero and absence of zero divisors suffice on the
scalar carrier, even if division is not available. -/
theorem torsionFree_of_domain (ch : F.CharZero)
    (nz : ∀ a b, F.mul a b = F.zero → a = F.zero ∨ b = F.zero) :
    F.asZModule.TorsionFree :=
  fun d hd x hx => (nz (F.cast d) x hx).resolve_left (ch d hd)

end Scalars

namespace Certified
variable {A : Nat → Row} {n : Nat} {K : Type u} {V : Type v}

theorem vector (h : Certified A 0 n) {F : Scalars K} (S : F.Space V)
    (ch : F.CharZero) (div : F.LeftDivision) :
    ∀ x : Nat → V, S.restrict.Killed A x → ∀ i, i < n → x i = S.zero :=
  h.prefix S.restrict (S.torsionFree ch div)

theorem field (h : Certified A 0 n) (F : Scalars K)
    (ch : F.CharZero) (div : F.LeftDivision) :
    ∀ x : Nat → K, F.asZModule.Killed A x → ∀ i, i < n → x i = F.zero :=
  h.vector F.selfSpace ch div

end Certified

#print axioms Scalars.Space.regular
#print axioms Scalars.Space.torsionFree
#print axioms Scalars.torsionFree_of_domain
#print axioms Scalars.scalar_action
#print axioms Certified.vector
#print axioms Certified.field

end SparseInverse

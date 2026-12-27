import Mathlib.Data.Complex.Basic
import Split

/-!
Actual fields and finite index types. The unbounded row representation denotes
finite rectangular maps because the checked rows are supported in their domains.
-/
namespace SparseInverse.Split
universe u
noncomputable section

def overField (K : Type u) [Field K] : ZModule K where
  zero := 0
  add := (· + ·)
  smul := fun d x => (d : K) * x
  zero_add := zero_add
  add_comm := add_comm
  add_assoc := add_assoc
  zero_smul := by intro x; rw [Int.cast_zero, zero_mul]
  one_smul := by intro x; rw [Int.cast_one, one_mul]
  smul_zero := by intro d; exact mul_zero _
  add_smul := by intro a b x; rw [Int.cast_add, add_mul]
  smul_add := by intro d x y; exact mul_add _ _ _
  mul_smul := by intro a b x; rw [Int.cast_mul, mul_assoc]

theorem charZero_action (K : Type u) [Field K] [CharZero K] :
    RationalAction (overField K) := by
  intro d hd
  have h : (d : K) ≠ 0 := Int.cast_ne_zero.mpr hd
  refine ⟨fun y => (d : K)⁻¹ * y, ?_, ?_⟩
  · intro y
    exact inv_mul_cancel_left₀ h y
  · intro y
    exact mul_inv_cancel_left₀ h y


variable {a m b : Nat} {A G H S : Mat} {d : Int}

def pad {n : Nat} {K : Type u} [Zero K] (x : Fin n → K) (i : Nat) : K :=
  if h : i < n then x ⟨i, h⟩ else 0

def matVec {n : Nat} (p : Nat) {K : Type u} [Field K] (A : Mat) (x : Fin n → K)
    (i : Fin p) : K := (overField K).dot (A i.val) (pad x)

def FiniteExact (K : Type u) [Field K] (a m b : Nat) (A G : Mat) : Prop :=
  ∀ x : Fin m → K, (∀ k : Fin b, matVec b G x k = 0) ↔
    ∃ y : Fin a → K, ∀ i : Fin m, matVec m A y i = x i

theorem Witness.finite (h : Witness a m b A G H S d)
    (K : Type u) [Field K] [CharZero K] : FiniteExact K a m b A G := by
  intro x
  have exactAt := h.rational (overField K) (charZero_action K) (pad x)
  have e : ∀ i : Fin m, pad x i.val = x i := fun i => dif_pos i.isLt
  constructor
  · intro hx
    obtain ⟨y, hy⟩ := exactAt.mp (fun k hk => hx ⟨k, hk⟩)
    let z : Fin a → K := fun j => y j.val
    refine ⟨z, ?_⟩
    intro i
    have ha : inside (A i.val) a = true :=
      ((Bool.and_eq_true _ _).mp ((Bool.and_eq_true _ _).mp
        (h.split i.val (Nat.zero_le _) i.isLt)).1).1
    have eq : ∀ j, j < a → pad z j = y j := fun _ hj => dif_pos hj
    exact (dot_congr (overField K) (A i.val) a ha _ _ eq).trans ((hy i.val i.isLt).trans (e i))
  · rintro ⟨y, hy⟩ k
    apply (exactAt.mpr _ k.val k.isLt)
    exact ⟨pad y, fun i hi => (hy ⟨i, hi⟩).trans (e ⟨i,hi⟩).symm⟩

end
#print axioms charZero_action
#print axioms Witness.finite
end SparseInverse.Split

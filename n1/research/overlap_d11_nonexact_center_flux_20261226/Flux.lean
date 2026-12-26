import Std

/-!
Finite arithmetic for Issue 907. Six periods in order 12,13,14,23,24,34.
The rank and ordered-singular-value estimates are inputs to this file.
The product comparison is cross-multiplied, so no division by a zero occurs.
-/
namespace CenterFlux

def bit (a : Bool) : Int := if a then 1 else 0
def liftSign (flip a : Bool) : Int := if flip then -bit a else bit a
def pf (a b c d e f : Int) : Int := a*f - b*e + c*d

/-- The two changed entries lift the same periods, with integral Pfaffian 0 or 1. -/
theorem integralLift (a b c d e f : Bool) :
    let x := a && f
    let y := b && e
    let b' := liftSign (!x) b
    let c' := liftSign (xor x y) c
    b' % 2 = bit b ∧ c' % 2 = bit c ∧
    pf (bit a) b' c' (bit d) (bit e) (bit f) = bit (xor (xor x y) (c && d)) := by
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

/-- An input on the chiral difference controls the first possible mass power.
Here p and n count PAIRS in the two chiral kernels. -/
theorem massOrder (p n h : Nat) (k : Int) (hh : h ≤ 1)
    (ind : 2 * (p : Int) - 2 * (n : Int) = 4 * k + 2 * (h : Int)) :
    ∃ r : Nat, p + n = h + 2*r := by
  refine ⟨(p+n-h)/2, ?_⟩
  omega

/-- The flat two-seam colors all retain AP in the spectator directions.
The first two columns give negative adjoint holonomy bits. -/
def adjBits : Fin 3 → Bool × Bool
  | 0 => (false, true)
  | 1 => (true, false)
  | _ => (true, true)

def spinBits (c : Fin 3) : List Bool :=
  [!(adjBits c).1, !(adjBits c).2, true, true]

theorem spinSheets :
    (List.map spinBits [0,1,2]) =
      [[true,false,true,true], [false,true,true,true], [false,false,true,true]] := by
  decide

/-- Scalar Schur estimate after clearing one common rational denominator.
a is an ordered singular value of the full matrix, b is the corresponding
one of the middle block. M is the upper end of the low block.
The factor min b M allows high values in the sorted list. -/
theorem clipOne (u M a b : Nat)
    (hu : 16*u ≤ 9*M) (h : 9*b ≤ 16*a) :
    max u a * min b M ≤ a * M := by
  rcases Nat.le_total u a with hj|hj
  · rw [Nat.max_eq_right hj]
    exact Nat.mul_le_mul_left a (Nat.min_le_right b M)
  · rw [Nat.max_eq_left hj]
    apply Nat.le_trans (Nat.mul_le_mul_left u (Nat.min_le_left b M))
    apply Nat.le_of_mul_le_mul_left _ (by decide : 0 < 16)
    calc
      16 * (u*b) = (16*u)*b := (Nat.mul_assoc ..).symm
      _ ≤ (9*M)*b := Nat.mul_le_mul_right b hu
      _ = (9*b)*M := by rw [Nat.mul_assoc, Nat.mul_comm M, ← Nat.mul_assoc]
      _ ≤ (16*a)*M := Nat.mul_le_mul_right M h
      _ = 16*(a*M) := Nat.mul_assoc ..

def prod (f : Nat × Nat → Nat) : List (Nat × Nat) → Nat
  | [] => 1
  | pair :: tail => f pair * prod f tail

/-- Product after the first 2h forced slots have been skipped. No strict
positivity hypothesis on the remaining low block, even at extra zeros. -/
theorem clipProduct (u M : Nat) (hu : 16*u ≤ 9*M) (xs : List (Nat × Nat))
    (h : ∀ x ∈ xs, 9*x.2 ≤ 16*x.1) :
    prod (fun x => max u x.1) xs * prod (fun x => min x.2 M) xs ≤
      prod Prod.fst xs * M^xs.length := by
  induction xs with
  | nil => simp [prod]
  | cons x xs ih =>
    have h1 := clipOne u M x.1 x.2 hu (h x (by simp))
    have h2 := ih (fun y hy => h y (by simp [hy]))
    simp only [prod, List.length_cons, Nat.pow_succ]
    have hm := Nat.mul_le_mul h1 h2
    simpa only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using hm

end CenterFlux

#print axioms CenterFlux.integralLift
#print axioms CenterFlux.massOrder
#print axioms CenterFlux.spinSheets
#print axioms CenterFlux.clipOne
#print axioms CenterFlux.clipProduct

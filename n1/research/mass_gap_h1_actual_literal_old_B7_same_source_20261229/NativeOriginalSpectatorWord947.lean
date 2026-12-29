import Mathlib.LinearAlgebra.Finsupp.LinearCombination
import Mathlib.Data.Complex.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

noncomputable section
open scoped BigOperators
namespace XuGap.NativeOriginalSpectatorWord947

/-- Tests carry the original fixed compact exterior support. The geometric
registration depends on tests, not on the central field labels. -/
structure Atom (V T : Type*) [AddCommGroup V] [Module ℂ V]
    (sign : Module.End ℂ V) where
  parity : Bool
  label : V
  test : T
  sign_eq : sign label = if parity then -label else label

variable {V T : Type*} [AddCommGroup V] [Module ℂ V]
variable {sign : Module.End ℂ V}
variable (admitted : ∀ n : ℕ, (Fin n → T) → Prop)
variable (radius : ∀ n : ℕ, (Fin n → T) → ℝ)

/-- A generator is an actual finite exterior word, with its original
compact test catalogue and its separated-support certificate. -/
structure Word where
  length : ℕ
  atoms : Fin length → Atom V T sign
  safe : admitted length (fun j => (atoms j).test)

def parityNumber (a : Atom V T sign) : ℕ := if a.parity then 1 else 0

def parityCount (w : Word admitted (sign:=sign)) : ℕ :=
  ∑ j : Fin w.length, parityNumber (w.atoms j)

def prefixCount (w : Word admitted (sign:=sign)) (j : Fin w.length) : ℕ :=
  ∑ k : Fin w.length, if k < j then parityNumber (w.atoms k) else 0

def wordRadius (w : Word admitted (sign:=sign)) : ℝ :=
  radius w.length (fun j => (w.atoms j).test)

variable (q : Module.End ℂ V)
variable (hOdd : ∀ v, sign (q v) = -q (sign v))

def variationAtom (a : Atom V T sign) : Atom V T sign where
  parity := !a.parity
  label := q a.label
  test := a.test
  sign_eq := by
    rw [hOdd, a.sign_eq]
    cases a.parity <;> simp

def variationWord (w : Word admitted (sign:=sign)) (j : Fin w.length) :
    Word admitted (sign:=sign) where
  length := w.length
  atoms := fun k => if k=j then variationAtom q hOdd (w.atoms k) else w.atoms k
  safe := by
    have h : (fun k : Fin w.length =>
      (if k=j then variationAtom q hOdd (w.atoms k) else w.atoms k).test) =
        (fun k => (w.atoms k).test) := by
      funext k
      by_cases e : k=j <;> simp [e,variationAtom]
    rw [h]
    exact w.safe

theorem variationWord_radius (w : Word admitted (sign:=sign)) (j : Fin w.length) :
    wordRadius admitted radius (variationWord admitted q hOdd w j) =
      wordRadius admitted radius w := by
  unfold wordRadius variationWord
  congr 1
  funext k
  by_cases e : k=j <;> simp [e,variationAtom]

/-- Original spectator-FIRST graded Ward: the j-th variation has the
prefix sign, multiplied by the common spectator-to-central sign
minus (-1)^{|W|}. No reordered product, rescaled test, or radius change. -/
def moveSeed (w : Word admitted (sign:=sign)) :
    (Word admitted (sign:=sign)) →₀ ℂ :=
  ∑ j : Fin w.length, Finsupp.single (variationWord admitted q hOdd w j)
    (-(-1 : ℂ) ^ (parityCount admitted w+prefixCount admitted w j))

/-- All generators which actually survive the finite sum have exactly the
same geometric radius. Cancellation between equal varied words is harmless. -/
theorem moveSeed_radius (w k : Word admitted (sign:=sign))
    (hk : k ∈ (moveSeed admitted q hOdd w).support) :
    wordRadius admitted radius k = wordRadius admitted radius w := by
  classical
  by_contra h
  apply Finsupp.mem_support_iff.mp hk
  unfold moveSeed
  simp only [Finsupp.coe_finset_sum,Finset.sum_apply]
  apply Finset.sum_eq_zero
  intro j hj
  have hne : variationWord admitted q hOdd w j ≠ k := by
    intro he
    apply h
    rw [← he]
    exact variationWord_radius admitted radius q hOdd w j
  simp [Finsupp.single_apply,hne,Ne.symm hne]

#print axioms XuGap.NativeOriginalSpectatorWord947.variationWord_radius
#print axioms XuGap.NativeOriginalSpectatorWord947.moveSeed
#print axioms XuGap.NativeOriginalSpectatorWord947.moveSeed_radius
end XuGap.NativeOriginalSpectatorWord947

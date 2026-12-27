import Lean

/- Finite identities for the #908 two-quartet calculation, over integers
   with denominators cleared. No assertion about the gauge integral. -/
namespace Signed

/-- Pairing with the four triple products after the common 2 is removed. -/
def silent (p a b c d : Int) : Prop :=
  -b+d=0 ∧ b-c=0 ∧ -a-p*d=0 ∧ -a+p*c=0

theorem opening (p a b c d : Int) (hp : p=1 ∨ p=3 ∨ p=5)
    (h : silent p a b c d) : a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  unfold silent at h
  rcases hp with e | e | e <;> subst p <;> omega

/-- The three real symmetric colors and the skew color. -/
theorem color (a b c d : Int)
    (h : a=0 ∧ d=0 ∧ a+b+c+d=0 ∧ b-c=0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by omega

/-- The two independent changes of sign on one angular orbit. -/
def diff (pp pm mp mm : Int) := pp - pm - mp + mm

theorem two_flips (pp pm mp mm x y : Int) :
    x*y*pp + x*(-y)*pm + (-x)*y*mp + (-x)*(-y)*mm =
      x*y*diff pp pm mp mm := by
  simp only [diff, Int.mul_add, Int.mul_sub, Int.mul_neg, Int.neg_mul, Int.neg_neg]
  omega

theorem marginal (a b c d : Int) : diff (a+c) (a+d) (b+c) (b+d) = 0 := by
  unfold diff
  omega

theorem mixed_price (pp pm mp mm x y B : Int)
    (hx : 0 ≤ x) (hy : 0 ≤ y)
    (lo : -(4*x*y*B) ≤ diff pp pm mp mm)
    (hi : diff pp pm mp mm ≤ 4*x*y*B) :
    -(x*y*(4*x*y*B)) ≤ x*y*diff pp pm mp mm ∧
    x*y*diff pp pm mp mm ≤ x*y*(4*x*y*B) := by
  have h := Int.mul_nonneg hx hy
  constructor
  · rw [← Int.mul_neg]
    exact Int.mul_le_mul_of_nonneg_left lo h
  · exact Int.mul_le_mul_of_nonneg_left hi h

/-- Signed cancellation and the destructive interference coefficient. -/
theorem destructive (A H : Int) (h : A+H=0) :
    A*H+H*A = -(A*A + A*A) := by
  have hh : H = -A := by omega
  rw [hh, Int.neg_mul, Int.mul_neg]
  omega

/-- A rational pole split with separated denominator ratio r. -/
theorem split (x y r z : Int) :
    x*(r*z)*y + x*z*(-r*y) = 0 := by
  rw [Int.neg_mul, Int.mul_neg]
  have eq : x*(r*z)*y = x*z*(r*y) := by ac_rfl
  omega

/-- Integer exponents after volume, determinant, propagators and flips. -/
theorem exponents (a b : Nat) :
    4*a+12*b+2*b+a = 5*a+14*b ∧ 4*a+12*b+(a+b) = 5*a+13*b ∧
    4*a+12*b+(a+b)+(a+b) = 6*a+14*b ∧
    4*a+12*b+2*b+a+a = 6*a+14*b := by omega

#print axioms opening
#print axioms color
#print axioms two_flips
#print axioms marginal
#print axioms mixed_price
#print axioms destructive
#print axioms split
#print axioms exponents
end Signed

import Std

namespace D05.PeriodicGreen

/-- Numerator of the two cyclic images at rational decay factor a/b,
    after clearing b raised to the length of the time circle. -/
def imagePair (a b : Int) (t u : Nat) : Int := a^t * b^u + b^t * a^u

/-- Exact screened one-dimensional lattice Green recurrence at every
    non-source site, with 2+s=(a²+b²)/(ab). -/
theorem interior (a b : Int) (t u : Nat) :
    (a^2+b^2) * imagePair a b (t+1) (u+1) =
      a*b*(imagePair a b (t+2) u + imagePair a b t (u+2)) := by
  simp only [imagePair, Int.pow_succ, Int.pow_zero, Int.one_mul, Int.add_mul, Int.mul_add]
  ac_rfl

/-- At the wrap, the two neighboring images coincide and leave exactly
    the determinant factor furnishing the normalization of the cyclic inverse. -/
theorem source (a b : Int) (n : Nat) :
    (a^2+b^2) * (a^(n+1)+b^(n+1)) =
      (a^2-b^2)*(a^(n+1)-b^(n+1)) + 2*(a*b)*(a*b^n+b*a^n) := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.add_mul, Int.mul_add,
             Int.sub_mul, Int.mul_sub]
  have h₁ : 2*(a*b)*(a*b^n) = 2*(a*a*(b^n*b)) := by ac_rfl
  have h₂ : 2*(a*b)*(b*a^n) = 2*(b*b*(a^n*a)) := by ac_rfl
  rw [h₁, h₂]
  omega

#print axioms interior
#print axioms source

end D05.PeriodicGreen

import Lean

/-!
Issue 908. Finite identities only. Integer identities apply to rational data
after clearing common denominators. The test function in the difference
formula is supported on one lift away from the spin seams. The analytic
estimates, inverse function theorem and integration are in quartet.md.
-/
namespace Quartet

set_option maxHeartbeats 800000 in
/-- Real coordinates of (q x + h y, bar h x - bar q y).
Here q=a+i b, h=c+i d, x=r+i s, y=t+i u. -/
theorem scaled_isometry (a b c d r s t u : Int) :
    (a*r-b*s+c*t-d*u)*(a*r-b*s+c*t-d*u)
    + (a*s+b*r+c*u+d*t)*(a*s+b*r+c*u+d*t)
    + (c*r+d*s-a*t-b*u)*(c*r+d*s-a*t-b*u)
    + (c*s-d*r-a*u+b*t)*(c*s-d*r-a*u+b*t)
    = (a*a+b*b+c*c+d*d)*(r*r+s*s+t*t+u*u) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

def N (x y : Int) := x*x + y*y

private theorem parallelogram (a b c d : Int) :
    N (a-c) (b-d) + N (a+c) (b+d) = 2*(N a b + N c d) := by
  rw [show ∀ k : Int, 2*k = k + k from fun _ => by omega]
  simp only [N, Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

private theorem complex_norm (a b c d : Int) :
    N (a*c-b*d) (a*d+b*c) = N a b * N c d := by
  simp only [N, Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

/-- Sum of squared matrix elements on the four coordinate directions for
M†. The two irrelevant i phases disappear upon taking the norms. -/
theorem four_axes (a b c d r s t u : Int) :
    N (a*r-b*s-(c*t-d*u)) (a*s+b*r-(c*u+d*t)) +
    N (a*r-b*s+(c*t-d*u)) (a*s+b*r+(c*u+d*t)) +
    (N (a*t-b*u-(c*r-d*s)) (a*u+b*t-(c*s+d*r)) +
     N (a*t-b*u+(c*r-d*s)) (a*u+b*t+(c*s+d*r))) =
    2*((N a b + N c d)*(N r s + N t u)) := by
  rw [parallelogram, parallelogram, complex_norm, complex_norm, complex_norm,
    complex_norm, ← Int.mul_add, Int.add_mul]
  congr 1
  simp only [Int.mul_add]
  omega

theorem detect_axis (a b c d e : Int) (hs : a + b + (c + d) = 2*e) :
    2*a ≥ e ∨ 2*b ≥ e ∨ 2*c ≥ e ∨ 2*d ≥ e := by
  omega

/-- A periodic permutation of a finite lattice, with backward shift j.
In the application the link error is b and the test times spinor is v. -/
theorem curl_pair {α : Type} (xs : List α) (i j : α → α)
    (back : ∀ x, j (i x) = x) (perm : (xs.map i).Perm xs) (b v : α → Int) :
    (xs.map fun x => (b (i x) - b x) * v x).sum =
    (xs.map fun x => b x * (v (j x) - v x)).sum := by
  have ps (l m : List Int) (p : l.Perm m) : l.sum = m.sum := by
    induction p with
    | nil => rfl
    | cons x _ ih => simp only [List.sum_cons, ih]
    | swap x y l => simp only [List.sum_cons]; omega
    | trans _ _ ih ig => exact ih.trans ig
  have hp := ps _ _ (perm.map (fun x => b x * v (j x)))
  simp only [List.map_map, Function.comp_def, back] at hp
  have diff (f g : α → Int) (l : List α) :
      (l.map fun x => f x - g x).sum = (l.map f).sum - (l.map g).sum := by
    induction l with
    | nil => simp
    | cons x l ih => simp only [List.map_cons, List.sum_cons, ih]; omega
  simp only [Int.sub_mul, Int.mul_sub, diff, hp]

/-- Antipodes cancel their common density. The residual has the size of
a difference of weights, even if the common weight is large. -/
theorem pair_antipodes (w₁ w₂ x : Int) :
    w₁*x + w₂*(-x) = (w₁-w₂)*x := by
  rw [Int.sub_mul, Int.mul_neg, Int.sub_eq_add_neg]

/-- The mass of a dyadic shell scales like 2^(-6 k), comprising
4 real coordinates and 2 powers of the Majorana vacuum.
Report the numerator over the common denominator 2^(6 k). -/
theorem critical_shell (k p : Nat) :
    (2:Nat)^(4*k) * 2^(2*k) ≤ (2:Nat)^(p*k) ↔ 6*k ≤ p*k := by
  rw [← Nat.pow_add, show 4*k + 2*k = 6*k by omega]
  exact Nat.pow_le_pow_iff_right (by decide : 1 < (2:Nat))

#print axioms scaled_isometry
#print axioms four_axes
#print axioms detect_axis
#print axioms curl_pair
#print axioms pair_antipodes
#print axioms critical_shell
end Quartet

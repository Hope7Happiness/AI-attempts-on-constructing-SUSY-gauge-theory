import Std

/- Pure parametrix algebra for any pairing additive in each argument under
   subtraction, including real or complex sesquilinear pairings. -/
namespace D05.MassParametrix

theorem two_sided {V K : Type} [Sub V] [Sub K]
    (B : V → V → K) (D Dt G : V → V)
    (leftSub : ∀ x y z, B (x-y) z = B x z - B y z)
    (rightSub : ∀ x y z, B x (y-z) = B x y - B x z)
    (Gsub : ∀ x y, G (x-y) = G x - G y)
    (adj : ∀ x y, B (Dt x) y = B x (D y))
    (DG : ∀ x, D (G x) = x) (GD : ∀ x, G (D x) = x)
    (x y u v : V) :
    B (x-Dt u) (G (y-D v)) =
      (B x (G y) - B x v) - (B u y - B u (D v)) := by
  rw [Gsub, leftSub, rightSub, rightSub, GD, adj, adj, DG]

theorem separated {V K : Type} [Sub V] [Sub K] [Zero K]
    (B : V → V → K) (D Dt G : V → V)
    (leftSub : ∀ x y z, B (x-y) z = B x z - B y z)
    (rightSub : ∀ x y z, B x (y-z) = B x y - B x z)
    (Gsub : ∀ x y, G (x-y) = G x - G y)
    (adj : ∀ x y, B (Dt x) y = B x (D y))
    (DG : ∀ x, D (G x) = x) (GD : ∀ x, G (D x) = x)
    (subZero : ∀ k : K, k - 0 = k)
    (x y u v : V)
    (loc₁ : B x v = 0) (loc₂ : B u y = 0) (loc₃ : B u (D v) = 0) :
    B (x-Dt u) (G (y-D v)) = B x (G y) := by
  simpa only [loc₁, loc₂, loc₃, subZero] using
    two_sided B D Dt G leftSub rightSub Gsub adj DG GD x y u v

/-- Numerator of a denominator-cleared inverse filter: base d, subtraction t.
    At integer d=M² and t=s² the polynomial is the unnormalized scalar
    geometric sum, with every term written homogeneously. -/
def homogeneousSum (d x : Int) : Nat → Int
  | 0 => 0
  | n+1 => d^n + x * homogeneousSum d x n

theorem homogeneous_telescope (d x : Int) (n : Nat) :
    (d-x)*homogeneousSum d x n = d^n-x^n := by
  induction n with
  | zero => simp [homogeneousSum]
  | succ n ih =>
    simp only [homogeneousSum, Int.mul_add, Int.pow_succ]
    have cross : (d-x)*(x*homogeneousSum d x n) = x*((d-x)*homogeneousSum d x n) := by
      ac_rfl
    rw [cross, ih, Int.sub_mul, Int.mul_sub, Int.mul_comm (d^n) d,
      Int.mul_comm (x^n) x]
    omega

#print axioms two_sided
#print axioms separated
#print axioms homogeneous_telescope
end D05.MassParametrix

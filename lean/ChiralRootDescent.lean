/-!
# Descent for the chiral ring relation: first descendant, displacement, simple root

Source: Kai Xu, arXiv:2612.20720v2, equations (4.3), (5.1)-(5.3), (5.8), (B.3).
See `ChiralRootDescent.md`. `S` is the even chiral field, `a` the odd one-form with `q a = ∂S`,
`q` one nilpotent supercharge. Products are products at distinct points.
-/

namespace ChiralRootDescent

/-- An associative ring with unit, a parity map `par`, and an action `q` with the graded product rule. -/
class Descent (A : Type) extends Add A, Mul A, Neg A where
  zero : A
  one : A
  par : A → A
  q : A → A
  add_assoc : ∀ x y z : A, x + y + z = x + (y + z)
  add_comm : ∀ x y : A, x + y = y + x
  add_zero : ∀ x : A, x + zero = x
  add_neg : ∀ x : A, x + -x = zero
  mul_assoc : ∀ x y z : A, x * y * z = x * (y * z)
  mul_one : ∀ x : A, x * one = x
  one_mul : ∀ x : A, one * x = x
  mul_add : ∀ x y z : A, x * (y + z) = x * y + x * z
  add_mul : ∀ x y z : A, (x + y) * z = x * z + y * z
  par_mul : ∀ x y : A, par (x * y) = par x * par y
  par_one : par one = one
  q_add : ∀ x y : A, q (x + y) = q x + q y
  q_one : q one = zero
  q_mul : ∀ x y : A, q (x * y) = q x * y + par x * q y

open Descent

variable {A : Type} [Descent A]

instance : Std.Associative (α := A) (· + ·) := ⟨add_assoc⟩
instance : Std.Commutative (α := A) (· + ·) := ⟨add_comm⟩

private theorem zero_add (x : A) : zero + x = x := by rw [add_comm, add_zero]

private theorem add_right_cancel {x y z : A} (h : x + z = y + z) : x = y := by
  have h' := congrArg (· + -z) h
  simpa only [add_assoc, add_neg, add_zero] using h'

private theorem mul_zero (x : A) : x * zero = zero := by
  have h : x * zero + x * zero = zero + x * zero := by rw [← mul_add, add_zero, zero_add]
  exact add_right_cancel h

private theorem zero_mul (x : A) : zero * x = zero := by
  have h : zero * x + zero * x = zero + zero * x := by rw [← add_mul, add_zero, zero_add]
  exact add_right_cancel h

private theorem neg_mul (x y : A) : -x * y = -(x * y) := by
  have h : -x * y + x * y = -(x * y) + x * y := by
    rw [← add_mul, add_comm (-x) x, add_neg, zero_mul, add_comm (-(x * y)), add_neg]
  exact add_right_cancel h

/-- A derivation of the ring: a translation of all points in one direction. -/
structure Translation (A : Type) [Descent A] where
  d : A → A
  add : ∀ x y, d (x + y) = d x + d y
  mul : ∀ x y, d (x * y) = d x * y + x * d y
  one : d Descent.one = zero

/-- The product of the even fields over the sites. A site carries `(S, a)`. -/
def phi : List (A × A) → A
  | [] => one
  | (s, _) :: l => s * phi l

/-- The first descendant: the sum over the sites with one `S` replaced by `a`. -/
def descendant : List (A × A) → A
  | [] => zero
  | (s, a) :: l => a * phi l + s * descendant l

/-- The local identities `q S = 0`, `S` even, `q a = ∂S`. -/
def Chiral (T : Translation A) (l : List (A × A)) : Prop :=
  ∀ u, u ∈ l → q u.1 = zero ∧ par u.1 = u.1 ∧ q u.2 = T.d u.1

theorem phi_closed (T : Translation A) (l : List (A × A)) (h : Chiral T l) :
    q (phi l) = zero ∧ par (phi l) = phi l := by
  induction l with
  | nil => exact ⟨q_one, par_one⟩
  | cons u l ih =>
    obtain ⟨s, a⟩ := u
    have hu := h (s, a) (List.mem_cons_self ..)
    have hl := ih fun v hv => h v (List.mem_cons_of_mem _ hv)
    refine ⟨?_, ?_⟩
    · simp only [phi, q_mul, hu.1, hl.1, zero_mul, mul_zero, add_zero]
    · simp only [phi, par_mul, hu.2.1, hl.2]

/-- Source (5.3): `q U = ∂Φ` for any number of sites. -/
theorem descendant_exact (T : Translation A) (l : List (A × A)) (h : Chiral T l) :
    q (descendant l) = T.d (phi l) := by
  induction l with
  | nil =>
    simp only [descendant, phi, T.one]
    have e : q (zero : A) + q zero = zero + q zero := by rw [← q_add, add_zero, zero_add]
    exact add_right_cancel e
  | cons u l ih =>
    obtain ⟨s, a⟩ := u
    have hu := h (s, a) (List.mem_cons_self ..)
    have h' : Chiral T l := fun v hv => h v (List.mem_cons_of_mem _ hv)
    have hp := phi_closed T l h'
    simp only [descendant, phi, q_add, q_mul, T.mul, hu.1, hu.2.1, hu.2.2, hp.1, ih h',
      mul_zero, zero_mul, add_zero, zero_add]

/-- Source (5.2) for two colors: with `S = v + σ` the descendant is `v (a_x + a_y)` plus terms
with two fluctuating fields. -/
theorem two_color_split (v sx sy ax ay : A) (hv : ax * v = v * ax) :
    descendant [(v + sx, ax), (v + sy, ay)] =
      v * (ax + ay) + (ax * sy + sx * ay) := by
  simp only [descendant, phi, mul_one, mul_zero, add_zero, mul_add, add_mul, hv]
  ac_rfl

private theorem q_neg (x : A) : q (-x) = -q x := by
  have e : q (zero : A) = zero := by
    have h : q (zero : A) + q zero = zero + q zero := by rw [← q_add, add_zero, zero_add]
    exact add_right_cancel h
  have h : q (-x) + q x = -q x + q x := by
    rw [← q_add, add_comm (-x) x, add_neg, e, add_comm (-q x), add_neg]
  exact add_right_cancel h

private theorem neg_add (x y : A) : -(x + y) = -x + -y := by
  have h : -(x + y) + (x + y) = -x + -y + (x + y) := by
    have e : -x + -y + (x + y) = (x + -x) + (y + -y) := by ac_rfl
    rw [add_comm (-(x + y)), add_neg, e, add_neg, add_neg, add_zero]
  exact add_right_cancel h

private theorem neg_neg (x : A) : -(-x) = x := by
  have h : -(-x) + -x = x + -x := by rw [add_comm, add_neg, add_neg]
  exact add_right_cancel h

/-- Source (B.3) for two colors: the change of the first descendant under a displacement `δ` of
the two points is a total translation plus a `q`-exact term. `T` translates both points along `μ`.
`ex`, `ey` are the components of `a` along the displacements of the two points, so `q ex = δ S_x`,
and `bx`, `by'` are the primitives of the curl of `a`. No commutation between the points is used. -/
theorem two_color_displacement (T δ : Translation A) (sx sy ax ay ex ey bx by' : A)
    (qsx : q sx = zero) (qsy : q sy = zero) (psx : par sx = sx)
    (qax : q ax = T.d sx) (qay : q ay = T.d sy) (qex : q ex = δ.d sx) (qey : q ey = δ.d sy)
    (pax : par ax = -ax) (pex : par ex = -ex)
    (curlx : δ.d ax = T.d ex + q bx) (curly : δ.d ay = T.d ey + q by') :
    δ.d (descendant [(sx, ax), (sy, ay)]) =
      T.d (descendant [(sx, ex), (sy, ey)]) +
        q (bx * sy + sx * by' + (ex * ay + -(ax * ey))) := by
  simp only [descendant, phi, mul_one, mul_zero, add_zero]
  simp only [q_neg, q_add, q_mul, T.add, T.mul, δ.add, δ.mul, qsx, qsy, psx, qax, qay, qex, qey,
    pax, pex, curlx, curly, mul_zero, zero_mul, add_zero, zero_add, mul_add, add_mul, neg_mul,
    neg_add, neg_neg]
  generalize T.d ex * sy = u1
  generalize q bx * sy = u2
  generalize ax * δ.d sy = u3
  generalize δ.d sx * ay = u4
  generalize sx * T.d ey = u5
  generalize sx * q by' = u6
  generalize ex * T.d sy = u7
  generalize T.d sx * ey = u8
  have e : u1 + u7 + (u8 + u5) + (u2 + u6 + (u4 + -u7 + (-u8 + u3))) =
      u1 + u2 + u3 + (u4 + (u5 + u6)) + ((u7 + -u7) + (u8 + -u8)) := by ac_rfl
  rw [e, add_neg, add_neg, add_zero, add_zero]

/-- The two-color main identity. If `Φ - ξ = q Y` with `ξ` central and constant, `S = v + σ` and
`v v = ξ`, the even field `σ` enters linearly with the coefficient `v + v`:
`v (σ_x + σ_y) + σ_x σ_y` is `q`-exact. -/
theorem two_color_root (v sx sy xi Y : A) (hv : sx * v = v * sx) (root : v * v = xi)
    (exact' : phi [(v + sx, zero), (v + sy, zero)] = xi + q Y) :
    v * (sx + sy) + sx * sy = q Y := by
  simp only [phi, mul_one, mul_add, add_mul, hv, root] at exact'
  have e : v * (sx + sy) + sx * sy + xi = q Y + xi := by
    rw [add_comm (q Y) xi, ← exact', mul_add]
    ac_rfl
  exact add_right_cancel e

#print axioms phi_closed
#print axioms descendant_exact
#print axioms two_color_split
#print axioms two_color_displacement
#print axioms two_color_root

end ChiralRootDescent

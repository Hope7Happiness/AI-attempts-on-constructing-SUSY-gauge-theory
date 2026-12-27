/-!
# The shell around the chiral field: a closed shell gives a variation

Source: Kai Xu, arXiv:2612.20720v2, Appendix A.4, equations (A.7)-(A.9). See `ShellDescent.md`.
`B` is a field with `q B = 0`, `S` the chiral field with `p S = q a`. The shell integral of the
descendants of `B` around `S` is a variation up to an integral of higher order.
-/

namespace ShellDescent

/-- An additive commutative group. -/
class Grp (T : Type) extends Add T, Neg T where
  zero : T
  add_assoc : ∀ x y z : T, x + y + z = x + (y + z)
  add_comm : ∀ x y : T, x + y = y + x
  add_zero : ∀ x : T, x + zero = x
  add_neg : ∀ x : T, x + -x = zero

open Grp

section Group

variable {T : Type} [Grp T]

instance : Std.Associative (α := T) (· + ·) := ⟨add_assoc⟩
instance : Std.Commutative (α := T) (· + ·) := ⟨add_comm⟩

private theorem zero_add (x : T) : zero + x = x := by rw [add_comm, add_zero]

private theorem cancel {x y z : T} (h : x + z = y + z) : x = y := by
  have h' := congrArg (· + -z) h
  simpa only [add_assoc, add_neg, add_zero] using h'

private theorem eq_neg {x y : T} (h : x + y = zero) : x = -y := by
  apply cancel (z := y)
  rw [h, add_comm, add_neg]

private theorem neg_add (x y : T) : -(x + y) = -x + -y := by
  symm
  apply eq_neg
  have e : -x + -y + (x + y) = (x + -x) + (y + -y) := by ac_rfl
  rw [e, add_neg, add_neg, add_zero]

private theorem neg_neg (x : T) : -(-x) = x := (eq_neg (add_neg x)).symm

private theorem neg_zero : -(zero : T) = zero := (eq_neg (add_zero zero)).symm

/-- `mult n x` is the sum of `n` copies of `x`. -/
def mult : Nat → T → T
  | 0, _ => zero
  | n + 1, x => mult n x + x

private theorem mult_add (n : Nat) (x y : T) : mult n (x + y) = mult n x + mult n y := by
  induction n with
  | zero => simp only [mult, add_zero]
  | succ n ih => simp only [mult, ih]; ac_rfl

private theorem mult_neg (n : Nat) (x : T) : mult n (-x) = -mult n x := by
  induction n with
  | zero => simp only [mult, neg_zero]
  | succ n ih => simp only [mult, ih, neg_add]

/-- A map that respects sums. -/
def Additive {T' : Type} [Grp T'] (f : T → T') : Prop := ∀ x y, f (x + y) = f x + f y

private theorem Additive.zero {T' : Type} [Grp T'] {f : T → T'} (h : Additive f) :
    f Grp.zero = Grp.zero := by
  apply cancel (z := f Grp.zero)
  rw [← h, add_zero, zero_add]

private theorem Additive.neg {T' : Type} [Grp T'] {f : T → T'} (h : Additive f) (x : T) :
    f (-x) = -f x := by
  apply eq_neg
  rw [← h, add_comm, add_neg, h.zero]

end Group

/-- The rules for the integrals `int χ m θ g X Y`, which stand for
`∫dz ∫∫dx dy χ(x-z) (x-y)^m θ(y-z) g(y) X(x) Y(y)`. Here `(x-y)` is one linear coordinate, `p` is the
derivative dual to it, and `d₁, d₂` are two derivatives that annihilate it. The functions `χ`, `θ`, `g`
have the types `S`, `Θ`, `G`, and the fields have the type `F`. `Q` is the variation of an integral. -/
structure Calculus (T F S Θ G : Type) [Grp T] [Grp F] where
  int : S → Nat → Θ → G → F → F → T
  d₁ : S → S
  d₂ : S → S
  p : S → S
  pΘ : Θ → Θ
  pG : G → G
  D₁ : F → F
  D₂ : F → F
  P : F → F
  q : F → F
  Q : T → T
  Odd : F → Prop
  Even : F → Prop
  left_add : ∀ χ m θ g Y, Additive fun X => int χ m θ g X Y
  right_add : ∀ χ m θ g X, Additive fun Y => int χ m θ g X Y
  Q_add : Additive Q
  comm_d : ∀ χ, d₁ (d₂ χ) = d₂ (d₁ χ)
  comm₁ : ∀ χ, d₁ (p χ) = p (d₁ χ)
  comm₂ : ∀ χ, d₂ (p χ) = p (d₂ χ)
  /-- Integration by parts in `x`. -/
  parts₁ : ∀ χ m θ g X Y, int (d₁ χ) m θ g X Y + int χ m θ g (D₁ X) Y = zero
  parts₂ : ∀ χ m θ g X Y, int (d₂ χ) m θ g X Y + int χ m θ g (D₂ X) Y = zero
  /-- Integration by parts in `y`: the derivative of `-(x-y)^(m+1)` is `(m+1) (x-y)^m`. -/
  partsY : ∀ χ m θ g X Y, mult (m + 1) (int χ m θ g X Y) =
    int χ (m + 1) (pΘ θ) g X Y + int χ (m + 1) θ (pG g) X Y + int χ (m + 1) θ g X (P Y)
  /-- Integration by parts in the center `z`. -/
  partsZ : ∀ χ m θ g X Y, int (p χ) m θ g X Y + int χ m (pΘ θ) g X Y = zero
  /-- The graded product rule. -/
  rule_odd : ∀ χ m θ g X Y, Odd X →
    Q (int χ m θ g X Y) = int χ m θ g (q X) Y + -int χ m θ g X (q Y)
  rule_even : ∀ χ m θ g X Y, Even X →
    Q (int χ m θ g X Y) = int χ m θ g (q X) Y + int χ m θ g X (q Y)

/-- The fields: `X₁ = Q₁B`, `X₂ = Q₂B`, `X₁₂ = Q₁Q₂B` for a field with `q B = 0`, and `S`, `a`. The
constant in `{q, Q_γ} = c d_γ` is absorbed in `D₁`, `D₂`. -/
structure Fields {T F S Θ G : Type} [Grp T] [Grp F] (K : Calculus T F S Θ G) where
  B : F
  X₁ : F
  X₂ : F
  X₁₂ : F
  S : F
  a : F
  odd₁ : K.Odd X₁
  odd₂ : K.Odd X₂
  even₁₂ : K.Even X₁₂
  q₁ : K.q X₁ = K.D₁ B
  q₂ : K.q X₂ = K.D₂ B
  q₁₂ : K.q X₁₂ = K.D₁ X₂ + -K.D₂ X₁
  closed : K.q S = zero
  descent : K.q a = K.P S

variable {T F S Θ G : Type} [Grp T] [Grp F] {K : Calculus T F S Θ G}

/-- The shell integral `A_m(g)`. -/
def shell (f : Fields K) (χ : S) (θ : Θ) (m : Nat) (g : G) : T :=
  K.int (K.d₁ χ) m θ g f.X₂ f.S + -K.int (K.d₂ χ) m θ g f.X₁ f.S

/-- The primitive `U_m(g)`. -/
def primitive (f : Fields K) (χ : S) (θ : Θ) (m : Nat) (g : G) : T :=
  -K.int (K.d₁ χ) m θ g f.X₂ f.a + K.int (K.d₂ χ) m θ g f.X₁ f.a + K.int (K.p χ) m θ g f.X₁₂ f.S

/-- Source (A.8): `(m+1) A_m(g) = A_{m+1}(p g) + Q U_{m+1}(g)`. -/
theorem shell_step (f : Fields K) (χ : S) (θ : Θ) (m : Nat) (g : G) :
    mult (m + 1) (shell f χ θ m g) =
      shell f χ θ (m + 1) (K.pG g) + K.Q (primitive f χ θ (m + 1) g) := by
  have z₁ : K.int (K.d₁ χ) (m + 1) (K.pΘ θ) g f.X₂ f.S =
      K.int (K.p χ) (m + 1) θ g (K.D₁ f.X₂) f.S := by
    have h := K.partsZ (K.d₁ χ) (m + 1) θ g f.X₂ f.S
    have h' := K.parts₁ (K.p χ) (m + 1) θ g f.X₂ f.S
    rw [K.comm₁] at h'
    rw [add_comm] at h h'
    rw [eq_neg h, eq_neg h']
  have z₂ : K.int (K.d₂ χ) (m + 1) (K.pΘ θ) g f.X₁ f.S =
      K.int (K.p χ) (m + 1) θ g (K.D₂ f.X₁) f.S := by
    have h := K.partsZ (K.d₂ χ) (m + 1) θ g f.X₁ f.S
    have h' := K.parts₂ (K.p χ) (m + 1) θ g f.X₁ f.S
    rw [K.comm₂] at h'
    rw [add_comm] at h h'
    rw [eq_neg h, eq_neg h']
  have b : K.int (K.d₁ χ) (m + 1) θ g (K.D₂ f.B) f.a =
      K.int (K.d₂ χ) (m + 1) θ g (K.D₁ f.B) f.a := by
    have h := K.parts₂ (K.d₁ χ) (m + 1) θ g f.B f.a
    have h' := K.parts₁ (K.d₂ χ) (m + 1) θ g f.B f.a
    rw [K.comm_d] at h'
    rw [add_comm] at h h'
    rw [eq_neg h, eq_neg h']
  have r₂ := K.rule_odd (K.d₁ χ) (m + 1) θ g f.X₂ f.a f.odd₂
  have r₁ := K.rule_odd (K.d₂ χ) (m + 1) θ g f.X₁ f.a f.odd₁
  have r₁₂ := K.rule_even (K.p χ) (m + 1) θ g f.X₁₂ f.S f.even₁₂
  rw [f.q₂, f.descent, b] at r₂
  rw [f.q₁, f.descent] at r₁
  have e₀ := (K.right_add (K.p χ) (m + 1) θ g f.X₁₂).zero
  have e₁ := (K.left_add (K.p χ) (m + 1) θ g f.S) (K.D₁ f.X₂) (-K.D₂ f.X₁)
  have e₂ := (K.left_add (K.p χ) (m + 1) θ g f.S).neg (K.D₂ f.X₁)
  simp only at e₀ e₁ e₂
  rw [f.q₁₂, f.closed, e₀, e₁, e₂, add_zero] at r₁₂
  simp only [shell, primitive, mult_add, mult_neg, K.partsY, K.Q_add _ _, K.Q_add.neg, r₁, r₂, r₁₂,
    z₁, z₂, neg_add, neg_neg]
  generalize K.int (K.p χ) (m + 1) θ g (K.D₁ f.X₂) f.S = u₁
  generalize K.int (K.p χ) (m + 1) θ g (K.D₂ f.X₁) f.S = u₂
  generalize K.int (K.d₁ χ) (m + 1) θ (K.pG g) f.X₂ f.S = u₃
  generalize K.int (K.d₂ χ) (m + 1) θ (K.pG g) f.X₁ f.S = u₄
  generalize K.int (K.d₁ χ) (m + 1) θ g f.X₂ (K.P f.S) = u₅
  generalize K.int (K.d₂ χ) (m + 1) θ g f.X₁ (K.P f.S) = u₆
  generalize K.int (K.d₂ χ) (m + 1) θ g (K.D₁ f.B) f.a = u₇
  have e : u₃ + -u₄ + (-u₇ + u₅ + (u₇ + -u₆) + (u₁ + -u₂)) =
      u₁ + u₃ + u₅ + (-u₂ + -u₄ + -u₆) + (u₇ + -u₇) := by ac_rfl
  rw [e, add_neg, add_zero]

/-- Source (A.9) with two steps: twice the shell integral is a variation plus the integral of order
two, on the second derivative of the test function. -/
theorem shell_telescoped (f : Fields K) (χ : S) (θ : Θ) (g : G) :
    mult 2 (shell f χ θ 0 g) = shell f χ θ 2 (K.pG (K.pG g)) +
      K.Q (mult 2 (primitive f χ θ 1 g) + primitive f χ θ 2 (K.pG g)) := by
  have h₀ := shell_step f χ θ 0 g
  have h₁ := shell_step f χ θ 1 (K.pG g)
  simp only [Nat.zero_add, Nat.reduceAdd] at h₀ h₁
  have one : ∀ x : T, mult 1 x = x := fun x => by simp only [mult, zero_add]
  have two : ∀ x : T, K.Q (mult 2 x) = mult 2 (K.Q x) := fun x => by
    simp only [mult, zero_add, K.Q_add _ _]
  rw [one] at h₀
  rw [h₀, mult_add, h₁, K.Q_add, two]
  ac_rfl

/-- The step from the variation of `B = q' χ` to the curl. `s` is the lowering operator. The vector
`E = 3 q χ - q' (s χ)` is the part of `q χ` with one unit of spin less. Its variation under `q'` is
`-3 q B`. So if `E` is a multiple of the curl of `R`, then `q B` is a multiple of `q'` of it. -/
theorem curl_from_primitive (q q' s : F → F) (hq' : Additive q') (nil : ∀ x, q' (q' x) = zero)
    (anti : ∀ x, q' (q x) = -q (q' x)) (χ : F) :
    q' (mult 3 (q χ) + -q' (s χ)) = -mult 3 (q (q' χ)) := by
  rw [hq', hq'.neg, nil, neg_zero, add_zero]
  simp only [mult, zero_add, hq' _ _, anti, neg_add]

#print axioms shell_step
#print axioms shell_telescoped
#print axioms curl_from_primitive

end ShellDescent

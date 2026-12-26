import Std

/-! Finite flux arithmetic for the independent D11 volume proof.
    Order 12,13,14,23,24,34 throughout. No input about analytic spectra. -/
set_option autoImplicit false
set_option maxRecDepth 4096
set_option maxHeartbeats 8000000

namespace D11

def z (b : Bool) : Int := if b then 1 else 0
def phase (a b c d e f : Bool) : Bool :=
  ((a && f) ^^ (b && e)) ^^ (c && d)
def x12 (a b c d e f : Bool) : Int :=
  if a && f && c && d && !(b && e) then -1 else z a
def pf (a b c d e f : Bool) : Int :=
  x12 a b c d e f * z f - z b * z e + z c * z d

/-- The only adjusted entry has the right parity. The lifted integral
    alternating matrix has Pfaffian zero or a unit, with the required bit. -/
theorem lift_periods (a b c d e f : Bool) :
    x12 a b c d e f % 2 = z a ∧
    (pf a b c d e f)^2 = z (phase a b c d e f) := by
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

def comm (p q r s : Bool) : Bool := (p && s) ^^ (q && r)

/-- Commutation signs of the two-generator quaternion holonomies
    have even parity on any four directions. -/
theorem projective_parity (a b c d e f g h : Bool) :
    phase (comm a b c d) (comm a b e f) (comm a b g h)
          (comm c d e f) (comm c d g h) (comm e f g h) = false := by
  cases a <;> cases b <;> cases c <;> cases d <;>
    cases e <;> cases f <;> cases g <;> cases h <;> decide

/-- Cancellation of the AP character by one color gives a star cut,
    i.e. the periods are u_i + u_j over the binary field. -/
theorem ap_star (u v : Bool) : comm true u true v = (u ^^ v) := by
  cases u <;> cases v <;> decide

/-- The graph-of-a-strip primitive moves one seam to another.
    The mixed derivative term is zero for a strip constant in direction 2. -/
theorem move_strip (oldFace newFace side sideNext : Bool)
    (step : (side ^^ sideNext) = (oldFace ^^ newFace)) :
    (oldFace ^^ side ^^ sideNext) = newFace := by
  revert step
  cases oldFace <;> cases newFace <;> cases side <;> cases sideNext <;> decide

/-- After permuting a nonzero period to the first slot, take
    the four quaternion labels (1,0),(0,1),(d,b),(e,c). -/
theorem pivot (b c d e f : Bool) (hp : phase true b c d e f = false) :
    comm true false false true = true ∧ comm true false d b = b ∧
    comm true false e c = c ∧ comm false true d b = d ∧
    comm false true e c = e ∧ comm d b e c = f := by
  revert hp
  cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

/-- One upper-triangular unit of flux in units of π/N².  Input y and
    y' have removed the wrap when crossing the j seam. -/
theorem cartan_face (N x y : Int) (iWrap jWrap : Bool) :
    -N * z iWrap * y + (x + 1 - N * z iWrap)
    - (-N * z iWrap * (y + 1 - N * z jWrap)) - x =
      1 - N^2 * z iWrap * z jWrap := by
  cases iWrap <;> cases jWrap <;> simp [z, Int.mul_add, Int.mul_sub, Int.neg_mul, Int.pow_succ] <;> omega

/-- Every possible AP-cancelling nonzero flux has the representative
    of a cut with its first vertex outside. Conversely the star test
    depends only on the three remaining vertices. -/
def star (a b c d e f : Bool) : Bool :=
  (d == (a ^^ b)) && (e == (a ^^ c)) && (f == (b ^^ c))
def count (test : Bool → Bool → Bool → Bool → Bool → Bool → Bool) : Nat :=
  let sum2 := fun (F : Bool → Nat) => F false + F true
  sum2 fun a => sum2 fun b => sum2 fun c => sum2 fun d =>
    sum2 fun e => sum2 fun f => (test a b c d e f).toNat

theorem census :
    count phase = 28 ∧ count star = 8 ∧
    count (fun a b c d e f => phase a b c d e f && star a b c d e f) = 0 := by
  decide

/-- Two periods 12,34 on the auxiliary cell. The repeats in 1,2
    are odd, and the repeats in 3,4 have a common parity. -/
theorem pullback (last : Bool) :
    (true && true) = true ∧
    phase (true && true) false false false false (last && last) = last := by
  cases last <;> decide

#print axioms pullback
#print axioms lift_periods
#print axioms projective_parity
#print axioms ap_star
#print axioms move_strip
#print axioms pivot
#print axioms cartan_face
#print axioms census

end D11

import Std
import Std.Internal.Rat

/-! The four-dimensional Dirac trace and the denominator-cleared scalar
    identities in the continuum vacuum-polarization mass derivative. -/
namespace D05.ScalarVacuum

abbrev Spin := Bool × Bool
abbrev Ket := Spin × Nat

private def rotate (k : Ket) (e : Nat) : Ket := (k.1, (k.2+e)%4)

/-- Fourth root phases represent the Pauli realization XI,YI,ZX,ZY. -/
private def gamma (j : Nat) (k : Ket) : Ket :=
  let (u,v) := k.1
  match j with
  | 0 => ((!u,v), k.2)
  | 1 => rotate ((!u,v), k.2) (if u then 3 else 1)
  | 2 => rotate ((u,!v), k.2) (if u then 2 else 0)
  | _ => rotate ((u,!v), k.2) ((if u then 2 else 0) + (if v then 3 else 1))

/-- Labels zero through three denote gamma_j, and label four denotes iI. -/
private def piece (j : Fin 5) (k : Ket) : Ket :=
  if j.val = 4 then rotate k 1 else gamma j.val k

private def diagEntry (s : Spin) (k : Ket) : Int × Int :=
  if k.1 ≠ s then (0,0) else
  match k.2 % 4 with
  | 0 => (1,0)
  | 1 => (0,1)
  | 2 => (-1,0)
  | _ => (0,-1)

def tracePair (i j : Fin 5) : Int × Int :=
  [(false,false),(false,true),(true,false),(true,true)].foldl (init := (0,0))
    fun (re,im) s =>
      let z := diagEntry s (piece i (gamma 2 (piece j (gamma 2 (s,0)))))
      (re+z.1,im+z.2)

/-- All 25 coefficients in tr[((gamma.v+i a) gamma_2)^2], including
    the two orders of each mixed term and its imaginary part. -/
theorem clifford_trace : ∀ i j : Fin 5,
    tracePair i j = (if i = j then (if i.val = 2 then 4 else -4) else 0, 0) := by
  decide

private def sq (z : Int) := z*z

/-- Put d=m²+|p|², v=d e1-2p1 p, a=-2mp1. The trace table above
    now reduces without division, including the factor 8 in the anisotropy. -/
theorem numerator (m p0 p1 p2 p3 : Int) :
    let d := sq m+sq p0+sq p1+sq p2+sq p3
    let a := -(2*m*p1)
    let v0 := -(2*p1*p0)
    let v1 := d-2*p1*p1
    let v2 := -(2*p1*p2)
    let v3 := -(2*p1*p3)
    sq a + sq v0 + sq v1 - sq v2 + sq v3 = sq d - 8*sq p1*sq p2 := by
  dsimp only
  unfold sq
  rw [show (2:Int) = 1+1 by decide, show (8:Int) = (1+1)+(1+1)+(1+1)+(1+1) by decide]
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
    Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_assoc,
    Int.mul_comm, Int.mul_left_comm, Int.mul_one, Int.one_mul]
  omega

/-- Reflection kills odd angular monomials. Rotation of e1 to
    (e1+e2)/sqrt(2) gives 4A=2A+6B; expansion of |u|^4 gives 4A+12B=U. -/
theorem angular_fourth (A B U : Int) (rot : 4*A = 2*A+6*B) (unit : 4*A+12*B=U) :
    24*B = U := by omega

open Std.Internal in
/-- After t=u²/(1+u²), the two positive radial integrands become
    t dt/2 and t³ dt/2 respectively. The four-dimensional angular
    factor including the spin trace is 1/(2*pi²). -/
theorem radial_constants :
    ((-4 : Rat) * (mkRat 1 2 / 2) + mkRat 8 3 * (mkRat 1 2 / 4)) / 2
        = mkRat (-1) 3 := by decide

/-- e exceeds 8/3 by its positive exponential series. These two exact
    integer comparisons then bound log(2^24+1) by 17 and leave the margin. -/
theorem mass_window :
    (2^24+1)*3^17 < (8:Nat)^17 ∧
    32*(90000*17+8000) < (3:Nat)*2^24 ∧
    (256:Nat) - 9 = 247 := by decide

#print axioms clifford_trace
#print axioms numerator
#print axioms angular_fourth
#print axioms radial_constants
#print axioms mass_window
end D05.ScalarVacuum

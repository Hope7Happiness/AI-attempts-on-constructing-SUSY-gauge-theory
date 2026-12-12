import Std
import Std.Internal.Rat

/-! Six directions integrate the unit-sphere directional polynomials of
    degree at most two: after sign symmetry the only nonzero moments
    are the constant and the three equal diagonal second moments.

    The formal part computes those moments and the full complex-symbol
    contraction in a Cartesian basis. The separate radial integral and
    convergence of lattice Fourier sums are analytic inputs. -/
namespace D05.SpectralConstant

abbrev ComplexInt := Int × Int

private def plus (a b : ComplexInt) : ComplexInt := (a.1+b.1, a.2+b.2)
private def minus (a b : ComplexInt) : ComplexInt := (a.1-b.1, a.2-b.2)
private def times (a b : ComplexInt) : ComplexInt :=
  (a.1*b.1 - a.2*b.2, a.1*b.2 + a.2*b.1)
private def sumC (z : List ComplexInt) : ComplexInt := z.foldl plus (0,0)

def dir (axis out : Nat) (neg : Bool) : Int :=
  if axis = out then (if neg then -1 else 1) else 0

private def directions := [(0,false),(0,true),(1,false),(1,true),(2,false),(2,true)]
private def averageNum (f : Nat × Bool → Int) := (directions.map f).sum

theorem first_moment : ∀ j : Fin 3, averageNum (fun (k,s) => dir k j.val s) = 0 := by
  decide

/-- Six times the second moment is 2 delta_ij; division by six gives delta_ij/3. -/
theorem second_moment : ∀ i j : Fin 3,
    averageNum (fun (k,s) => dir k i.val s * dir k j.val s) =
      (if i = j then 2 else 0) := by decide

/-- These four components are (i,u₁,u₂,u₃). Multiplication, with no
    conjugation, gives H₀₀=-1, H₀j=i u_j and H_ij=u_i u_j after
    separating the positive radial integral. -/
def symbol (k : Nat) (s : Bool) : Nat → ComplexInt
  | 0 => (0,1)
  | j+1 => (dir k j s, 0)

private def planes := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
private def term (k : Nat) (s : Bool) (i j rho tau : Nat) : ComplexInt :=
  if j = tau then times (symbol k s i) (symbol k s rho) else (0,0)

/-- Both exterior differences (four terms), for one unit spatial direction. -/
def curl (a b : Fin 6) (k : Nat) (s : Bool) : ComplexInt :=
  let (i,j) := planes[a.val]!
  let (rho,tau) := planes[b.val]!
  plus (minus (minus (term k s i j rho tau) (term k s i j tau rho))
              (term k s j i rho tau)) (term k s j i tau rho)

def angularNum (a b : Fin 6) : ComplexInt :=
  sumC (directions.map fun (k,s) => curl a b k s)

set_option maxRecDepth 10000 in
/-- For all 36 pairs independently: -2/3 electric, +2/3 magnetic
    and zero mixed/off-diagonal. Imaginary components are retained. -/
theorem angular_curl : ∀ a b : Fin 6,
    angularNum a b = (if a = b then (if a.val < 3 then -4 else 4) else 0, 0) := by
  decide

private def fact : Nat → Nat | 0 => 1 | n+1 => (n+1)*fact n

private def square (a b : Fin 6) : Nat :=
  let z := angularNum a b
  (z.1*z.1+z.2*z.2).toNat

/-- Four anchors independently on each side of every ordered plane pair.
    The orientation reversed at either anchor has the same squared amplitude. -/
def starSquareNum : Nat :=
  ((List.finRange 6).flatMap fun a => (List.finRange 6).map fun b =>
    (List.replicate 4 ((List.replicate 4 (square a b)).sum)).sum).sum

/-- Radial factor in units pi^-2 is 3!/4; angularNum still includes
    the six directions. Character and Wick factors are 4^2 and 2*3. -/
def coeffNumerator : Nat := 4^2*(2*3)*(fact 3)^2*starSquareNum
def coeffDenominator : Nat := (4*6)^2

set_option maxRecDepth 10000 in
theorem star_coefficient : coeffNumerator = 9216 * coeffDenominator := by decide

open Std.Internal in
/-- Integral over r,s>=0 and r+s<=1 of r^3 s^3, computed by expanding
    (1-r)^4/4 after integrating over s. The factor (3!)^2 in the two Laplace
    moments then gives 8! for the integrated energy measure. -/
theorem integrated_spectral_factor :
    let triangle : Rat :=
      (mkRat 1 4 - mkRat 4 5 + mkRat 6 6 - mkRat 4 7 + mkRat 1 8) / 4
    triangle = mkRat 1 1120 ∧
    triangle / mkRat (fact 3 * fact 3 : Nat) 1 = mkRat 1 (fact 8) ∧
    mkRat 9216 (fact 8) = mkRat 8 35 := by decide

#print axioms first_moment
#print axioms second_moment
#print axioms angular_curl
#print axioms star_coefficient
#print axioms integrated_spectral_factor
end D05.SpectralConstant

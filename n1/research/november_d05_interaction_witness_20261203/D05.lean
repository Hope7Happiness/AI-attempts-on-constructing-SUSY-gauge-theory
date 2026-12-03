import Std

/-! Cubic invariants, hidden colour frames, and signed two-history response.
    No project libraries are needed. -/
namespace D05

/-- Upper triangle of a symmetric spatial tensor in Cartesian coordinates. -/
structure Sym3 (A : Type) where
  xx : A
  yy : A
  zz : A
  xy : A
  xz : A
  yz : A

namespace Sym3

def zero {A : Type} [Zero A] : Sym3 A := ⟨0, 0, 0, 0, 0, 0⟩

def halfX {A : Type} [Neg A] (v : Sym3 A) : Sym3 A :=
  ⟨v.xx, v.yy, v.zz, -v.xy, -v.xz, v.yz⟩

def halfY {A : Type} [Neg A] (v : Sym3 A) : Sym3 A :=
  ⟨v.xx, v.yy, v.zz, -v.xy, v.xz, -v.yz⟩

def cycle {A : Type} (v : Sym3 A) : Sym3 A :=
  ⟨v.yy, v.zz, v.xx, v.yz, v.xy, v.xz⟩

/-- The scalar hypotheses are exactly the absence of additive 2- and
    3-torsion needed here; in particular they hold over the complex numbers. -/
theorem fixed_traceless {A : Type} [Zero A] [Neg A] [Add A]
    (two : ∀ x : A, -x = x → x = 0)
    (three : ∀ x : A, x + x + x = 0 → x = 0)
    (v : Sym3 A) (hx : halfX v = v) (hy : halfY v = v)
    (hc : cycle v = v) (ht : v.xx + v.yy + v.zz = 0) :
    v = zero := by
  have hxy := two v.xy (congrArg Sym3.xy hx)
  have hxz := two v.xz (congrArg Sym3.xz hx)
  have hyz := two v.yz (congrArg Sym3.yz hy)
  have hyx : v.yy = v.xx := congrArg Sym3.xx hc
  have hzy : v.zz = v.yy := congrArg Sym3.yy hc
  have hxx := three v.xx (by simpa only [hzy, hyx] using ht)
  cases v
  simp_all [zero]

end Sym3

/-- Three colour indices and four equally weighted diagonal SO(3) frames. -/
inductive Colour
| r | g | b
deriving DecidableEq

inductive Frame
| id | rx | ry | rz

def axisSign : Frame → Colour → Bool
| .id, _ | .rx, .r | .ry, .g | .rz, .b => true
| _, _ => false

def frameEntry (s : Frame) (i j : Colour) : Int :=
  if i = j then (if axisSign s i then 1 else -1) else 0

def four (f : Frame → Int) : Int := f .id + f .rx + f .ry + f .rz
def colours (f : Colour → Int) : Int := f .r + f .g + f .b

def propEntry (r : Int) (s : Frame) (i j : Colour) : Int := r * frameEntry s i j

/-- Sum of both cross Wick contractions in each of the nine colour slots
    of (sum_i X_i X_i)(sum_j Y_j Y_j). Internal contractions were centered. -/
def crossWick (K : Colour → Colour → Int) : Int :=
  colours fun i => colours fun j => K i j * K i j + K i j * K i j

/-- Four times every component of the averaged cross propagator vanishes. -/
theorem mean_cross_zero (r : Int) (i j : Colour) :
    four (fun s => propEntry r s i j) = 0 := by
  cases i <;> cases j <;> simp [four, propEntry, frameEntry, axisSign] <;> omega

/-- In a fixed frame, the diagonal has three slots and each admits two
    pairings. r is arbitrary, so the formula also certifies its coefficient. -/
theorem frame_cross_pairings (r : Int) (s : Frame) :
    crossWick (propEntry r s) = 6 * (r*r) := by
  cases s <;> simp [crossWick, colours, propEntry, frameEntry, axisSign, Int.neg_mul, Int.mul_neg] <;> omega

theorem mean_pairings (r : Int) :
    four (fun s => crossWick (propEntry r s)) = 4 * (6 * (r*r)) := by
  simp [four, frame_cross_pairings]
  omega

theorem pairings_of_summed_entries (r : Int) :
    crossWick (fun i j => four (fun s => propEntry r s i j)) = 0 := by
  simp [mean_cross_zero, crossWick, colours]

/-- Cofactors j0 and j1 are unnormalised Berezin insertions. p0 and p1
    can vanish separately. Clearing the common squared partition function
    gives this two-history identity even at an individual Pfaffian zero. -/
theorem two_history_cofactor (w0 w1 p0 p1 j0 j1 q0 q1 : Int) :
    (w0*p0+w1*p1)*(w0*q0*j0+w1*q1*j1)
    - (w0*p0*q0+w1*p1*q1)*(w0*j0+w1*j1)
    = w0*w1*(q1-q0)*(p0*j1-p1*j0) := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.sub_mul,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

#print axioms Sym3.fixed_traceless
#print axioms mean_cross_zero
#print axioms frame_cross_pairings
#print axioms mean_pairings
#print axioms pairings_of_summed_entries
#print axioms two_history_cofactor

end D05

import Std

/-! Four-dimensional Euclidean spin trace in an explicit complex spin basis.
    Hops use I + s gamma_mu; there is no factor 1/2 in a hop. -/
namespace D05.WilsonSpin

inductive Axis
  | t | x | y | z
  deriving DecidableEq

abbrev Spin := Bool × Bool

/-- A computational basis ket times i^phase. Phase is stored modulo four. -/
structure Ket where
  spin : Spin
  phase : Nat
  deriving DecidableEq

def shift (k : Ket) (n : Nat) : Ket := ⟨k.spin, (k.phase + n) % 4⟩
def basis (s : Spin) : Ket := ⟨s, 0⟩
def minusIf (negative : Bool) (k : Ket) : Ket := shift k (if negative then 2 else 0)

/-- In order these are X⊗I, Y⊗I, Z⊗X, Z⊗Y. -/
def gamma (mu : Axis) (k : Ket) : Ket :=
  let (u, v) := k.spin
  match mu with
  | .t => ⟨(!u, v), k.phase⟩
  | .x => shift ⟨(!u, v), k.phase⟩ (if u then 3 else 1)
  | .y => shift ⟨(u, !v), k.phase⟩ (if u then 2 else 0)
  | .z => shift ⟨(u, !v), k.phase⟩ ((if u then 2 else 0) + (if v then 3 else 1))

theorem gamma_square (mu : Axis) (u v : Bool) :
    gamma mu (gamma mu (basis (u, v))) = basis (u, v) := by
  cases mu <;> cases u <;> cases v <;> decide

theorem gamma_anticommute (mu nu : Axis) (hne : mu ≠ nu) (u v : Bool) :
    gamma mu (gamma nu (basis (u, v))) = shift (gamma nu (gamma mu (basis (u, v)))) 2 := by
  cases mu <;> cases nu <;> first | exact (hne rfl).elim | cases u <;> cases v <;> decide

abbrev Hop := Axis × Bool

/-- Expand each I + s gamma_mu on the current ket. Negativity of s is a bit. -/
def terms : List Hop → Ket → List Ket
  | [], k => [k]
  | (mu, neg) :: rest, k =>
    terms rest k ++ terms rest (minusIf neg (gamma mu k))

def amplitude (k : Ket) (row : Spin) : Int × Int :=
  if k.spin ≠ row then (0, 0) else
    match k.phase % 4 with
    | 0 => (1, 0)
    | 1 => (0, 1)
    | 2 => (-1, 0)
    | _ => (0, -1)

def addC (z w : Int × Int) : Int × Int := (z.1+w.1, z.2+w.2)

/-- Matrix entry of a left-to-right product, applying its rightmost factor first. -/
def entry (hops : List Hop) (row col : Spin) : Int × Int :=
  (terms hops.reverse (basis col)).foldl (fun z k => addC z (amplitude k row)) (0, 0)

def trace4 (hops : List Hop) : Int × Int :=
  [(false, false), (false, true), (true, false), (true, true)].foldl
    (fun z k => addC z (entry hops k k)) (0, 0)

def square (mu nu : Axis) (s d : Bool) : List Hop :=
  [(mu, s), (nu, d), (mu, !s), (nu, !d)]

set_option maxRecDepth 8000 in
/-- All 12 ordered perpendicular pairs, and both orientations on each axis. -/
theorem oriented_square_trace (mu nu : Axis) (hd : mu ≠ nu) (s d : Bool) :
    trace4 (square mu nu s d) = (-8, 0) := by
  cases mu <;> cases nu <;> first | exact (hd rfl).elim | cases s <;> cases d <;> decide

/-- Every one of the sixteen entries vanishes, for both signs in each direction. -/
theorem adjacent_backtrack_zero (mu : Axis) (s u v w x : Bool) :
    entry [(mu, s), (mu, !s)] (u, v) (w, x) = (0, 0) := by
  cases mu <;> cases s <;> cases u <;> cases v <;> cases w <;> cases x <;> decide

#print axioms gamma_square
#print axioms gamma_anticommute
#print axioms oriented_square_trace
#print axioms adjacent_backtrack_zero
end D05.WilsonSpin

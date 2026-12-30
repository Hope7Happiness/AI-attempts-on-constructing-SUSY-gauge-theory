import LatticeDag.Bounds
import LatticeDag.FieldNodes

/-!
# From many fields to one operator

The bound of one operator (`OperatorBound`) comes from the bound of many fields (`ManyFields`) by the chessboard inequality on the torus.
This step needs no renormalization group. As a statement for every `P` and `E` it is false without further premises: change the sign of the adjoint `E.o.star`.
So all premises are written into the leaf, and it can be proved for every programme.
-/

noncomputable section

open LatticeGap

namespace LatticeDag.FieldNodes

variable {P : Programme}

/-- **Choice, not a theorem.** The adjoint of a label is its reflection in time, modulo labels whose field is 0. -/
def AdjointIsReflection (E : Euclid P) (D : BoundsSplit.Notes P.tr) : Prop :=
  ∀ s V, D.θ 0 V - (E.o s).star V ∈ null (E.G s)

/-- **Leaf.** The chessboard inequality on the torus turns the bound of many fields into the bound of one operator. The proof reflects in cells of side
`1/2`, which `Grid` allows. The lattices enter only through the bounds leaves (`BoundsSplit.Leaves`): reflection positivity on the torus in the limit of the
cutoff, for the fields without mean value at mass 0, and `MassComparison` to the fields of `P.R`.
Source: Operators, Lemma 1 (17), Proposition 2 (18) and Theorem 1 (1); Limits §4. Owner: nobody. Closest merged: `OriginalU05OSContractionScalar851`,
the same iteration of Cauchy and Schwarz for one abstract contraction. -/
def Chessboard (P : Programme) (E : Euclid P) : Prop :=
  ∀ z D, BoundsSplit.Leaves P.R z D → AdjointIsReflection E D → PointFunctions P E → Translations P E → ReflectionPositivity P E → ManyFields P →
    ∀ s, OperatorBound s.S (E.o s)

/-- All leaves about the lattice limit that the reconstruction needs. -/
structure LatticeLeaves (P : Programme) (E : Euclid P) : Prop where
  points : PointFunctions P E
  trans : Translations P E
  rot : Rotations P E
  der : Derivatives P E
  refl : ReflectionPositivity P E
  many : ManyFields P
  chess : Chessboard P E

theorem LatticeLeaves.facts {E : Euclid P} (l : LatticeLeaves P E) {z D} (b : BoundsSplit.Leaves P.R z D) (a : AdjointIsReflection E D) :
    LatticeFacts P E :=
  ⟨l.points, l.trans, l.rot, l.der, l.refl, l.chess z D b a l.points l.trans l.refl l.many⟩

end LatticeDag.FieldNodes

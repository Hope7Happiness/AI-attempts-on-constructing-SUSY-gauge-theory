import CellMatrix

/-!
# The six original ordered products have a common continuum reading
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators
set_option maxHeartbeats 1200000
set_option maxRecDepth 4000

open Finset
open XuGap.ActualFiniteSU2OverlapU01 (Config Site Op Slot SU2 advance coord)
open XuGap.ActualMagneticSignedPaths (Step stepVector opposite stepVector_opposite opposite_opposite)
open XuGap.ActualNativeTorusWeight (torusShift torusShift_add torusShift_zero)
open XuGap.ActualNativeSpinColorLift
open XuGap.ActualMagneticPathTransport (displacement)
open XuGap.ActualNativeFinitePath (gridPath)
open XuGap.ActualNativeHaarWeights (Index indexLength)
open XuGap.MagneticSpin947 (Spin)
open XuGap.ActualNativeBandKernel (KOp KOp_weighted_summable KOp_weighted_uniform)
variable {n : ℕ} [NeZero n] {A : Config n} {δ D B C r : ℝ} {u v : Fields n}
open XuGap.NativePTransitions947 (Vec)
open XuGap.MagneticMixedDerivatives947 (e)
variable {m : ℕ} [NeZero m] {ε : ℝ}
open Module Submodule
variable {s : Selection} {K : ℕ} {F : Op n} {G : Op (n*m)}
open MeasureTheory Filter Topology
open XuGap.NativeGridCells947 (Position corner gridCell unitCell unitMeasure gridCell_cover
  gridCell_corner_distance gridCell_subset unitMeasure_probability)
open XuGap.NativeGridStep947 (step step_on_cell step_memLp step_norm_sq_integral)
local instance : IsProbabilityMeasure unitMeasure := unitMeasure_probability
variable {x y : CellSpace}
open scoped ComplexConjugate
open scoped ENNReal
variable {h k : C(UnitBox,ℝ)}
def continuumPair (h k : C(UnitBox,ℝ)) (x y : CellSpace) : ℂ :=
  cellCoeff h x x * cellCoeff k y y + cellCoeff k x x * cellCoeff h y y -
    ((-cellCoeff h x (cellPartner y)) * cellCoeff k (cellPartner x) y +
     (-cellCoeff k x (cellPartner y)) * cellCoeff h (cellPartner x) y) +
    (cellCoeff h x y * (-cellCoeff k (cellPartner x) (cellPartner y)) +
     cellCoeff k x y * (-cellCoeff h (cellPartner x) (cellPartner y)))

def pairError (r B δ : ℝ) := 6*((r+2*B*δ)*(2*B+(r+2*B*δ)))

theorem cell_pair_error (ph : resolves n h r) (pk : resolves n k r)
    (bh : ‖h‖ ≤ B) (bk : ‖k‖ ≤ B)
    (a : CloseColumn u x δ) (b : CloseColumn v y δ) :
    ‖slotPair (sampleBox n h) (sampleBox n k) (asSite u)
      (asSite (gridJ physicalJ u)) (asSite v) (asSite (gridJ physicalJ v)) -
      continuumPair h k x y‖ ≤ pairError r B δ := by
  unfold slotPair continuumPair pairError
  exact six_changes
    ((matrix_price ph bh a a).mul (matrix_price pk bk b b))
    ((matrix_price pk bk a a).mul (matrix_price ph bh b b))
    ((matrix_price ph bh a b.flip).neg.mul (matrix_price pk bk a.flip b))
    ((matrix_price pk bk a b.flip).neg.mul (matrix_price ph bh a.flip b))
    ((matrix_price ph bh a b).mul (matrix_price pk bk a.flip b.flip).neg)
    ((matrix_price pk bk a b).mul (matrix_price ph bh a.flip b.flip).neg)

theorem frame_pair_error (ph : resolves n h r) (pk : resolves n k r)
    (bh : ‖h‖ ≤ B) (bk : ‖k‖ ≤ B)
    (p : ‖x‖ = 1) (q : ‖y‖ = 1) (f : FrameAt F x y u v δ) :
    ‖slotPair (sampleBox n h) (sampleBox n k) (asSite u)
      (asSite (gridJ physicalJ u)) (asSite v) (asSite (gridJ physicalJ v)) -
      continuumPair h k x y‖ ≤ pairError r B (14*δ) := by
  have a := (norm_nonneg _).trans f.ud
  exact cell_pair_error ph pk bh bk ⟨f.un,p,f.ud.trans (by linarith)⟩ ⟨f.vn,q,f.vd⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cell_pair_error
#print axioms XuGap.MagneticGrid.frame_pair_error

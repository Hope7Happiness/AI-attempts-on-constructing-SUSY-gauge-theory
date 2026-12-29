import CellRead

/-!
# Uniform entry and two-entry bounds for a quaternionic frame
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
theorem partner_norm (x : CellSpace) : ‖cellPartner x‖ = ‖x‖ := by
  apply le_antisymm <;> apply Lp.norm_le_norm_of_ae_le <;>
    filter_upwards [partner_ae x] with z e <;> rw [e,fiber_norm]

structure CloseColumn (u : Fields n) (x : CellSpace) (δ : ℝ) : Prop where
  grid : ‖u‖ = 1
  unit : ‖x‖ = 1
  error : ‖cellLift n u-x‖ ≤ δ

theorem CloseColumn.flip (a : CloseColumn u x δ) :
    CloseColumn (gridJ physicalJ u) (cellPartner x) δ := by
  refine ⟨(fieldJ_norm u).trans a.grid,(partner_norm x).trans a.unit,?_⟩
  rw [←partner_lift]
  exact (partner_distance _ _).trans a.error

structure EntryPrice (z w : ℂ) (B t : ℝ) : Prop where
  error : ‖z-w‖ ≤ t
  limit : ‖w‖ ≤ B

theorem matrix_price (p : resolves n h r) (b : ‖h‖ ≤ B)
    (a : CloseColumn u x δ) (d : CloseColumn v y δ) :
    EntryPrice (coeff (sampleBox n h) (asSite u) (asSite v)) (cellCoeff h x y) B (r+2*B*δ) := by
  refine ⟨(read_cell p a.grid d.grid d.unit a.error d.error).trans
    (add_le_add le_rfl (mul_le_mul_of_nonneg_right (by linarith)
      ((norm_nonneg _).trans a.error))),?_⟩
  have t := (norm_inner_le_norm (𝕜:=ℂ) x (cellProduct h y)).trans
    (mul_le_mul_of_nonneg_left (product_norm h y) (norm_nonneg _))
  rw [a.unit,d.unit,one_mul,mul_one] at t
  exact t.trans b

theorem EntryPrice.mul {a b c d : ℂ} (p : EntryPrice a c B r) (q : EntryPrice b d B r) :
    ‖a*b-c*d‖ ≤ r*(2*B+r) := by
  have hb := norm_sub_norm_le b d
  have e : ‖b‖ ≤ B+r := by linarith only [hb,q.limit,q.error]
  have t := norm_sub_le_norm_sub_add_norm_sub (a*b) (c*b) (c*d)
  rw [←sub_mul,←mul_sub,norm_mul,norm_mul] at t
  exact t.trans ((add_le_add (mul_le_mul p.error e (norm_nonneg _) ((norm_nonneg _).trans p.error))
    (mul_le_mul p.limit q.error (norm_nonneg _) ((norm_nonneg _).trans p.limit))).trans_eq (by ring))

theorem EntryPrice.neg {a c : ℂ} (p : EntryPrice a c B r) : EntryPrice (-a) (-c) B r := by
  exact ⟨by rw [neg_sub_neg,norm_sub_rev];exact p.error, by rw [norm_neg];exact p.limit⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.partner_norm
#print axioms XuGap.MagneticGrid.CloseColumn.flip
#print axioms XuGap.MagneticGrid.matrix_price
#print axioms XuGap.MagneticGrid.EntryPrice.mul
#print axioms XuGap.MagneticGrid.EntryPrice.neg

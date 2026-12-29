import CellResolution

/-!
# Uniform comparison of every two-column matrix element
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
theorem scaled_error (p : resolves n h r) (v : Fields n) :
    ‖cellLift n (scaledField h v)-cellProduct h (cellLift n v)‖ ≤ r*‖v‖ := by
  conv_rhs => rhs;rw [←(cellLift n).norm_map v]
  apply Lp.norm_le_mul_norm_of_ae_le_mul
  filter_upwards [Lp.coeFn_sub (cellLift n (scaledField h v)) (cellProduct h (cellLift n v)),
    product_ae h (cellLift n v),cell_partition n,cell_eval v,cell_eval (scaledField h v)]
    with z t w q c d
  obtain ⟨i,a⟩ := q
  rw [t,Pi.sub_apply,w]
  change ‖cellVector (scaledField h v) z - _ • cellVector v z‖ ≤ r*‖cellVector v z‖
  rw [d i a,c i a,
    show scaledField h v i = (sampleBox n h i:ℂ) • v i from rfl,
    smul_comm ((n:ℂ)^2) (sampleBox n h i:ℂ),←sub_smul,norm_smul,
    ←Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs]
  exact mul_le_mul_of_nonneg_right (resolved_value p a) (norm_nonneg _)

def cellCoeff (h : C(UnitBox,ℝ)) (x y : CellSpace) := ⟪x,cellProduct h y⟫_ℂ

theorem read_cell (p : resolves n h r) (a : ‖u‖ = 1) (b : ‖v‖ = 1) (q : ‖y‖ = 1)
    (l : ‖cellLift n u-x‖ ≤ δ) (d : ‖cellLift n v-y‖ ≤ δ) :
    ‖coeff (sampleBox n h) (asSite u) (asSite v)-cellCoeff h x y‖ ≤
      r + 2*‖h‖*δ := by
  have c := norm_sub_le_norm_sub_add_norm_sub (cellLift n (scaledField h v))
    (cellProduct h (cellLift n v)) (cellProduct h y)
  have z := c.trans (add_le_add (scaled_error p v)
    ((product_change h _ _).trans (mul_le_mul_of_nonneg_left d (norm_nonneg _))))
  rw [b,mul_one] at z
  rw [scaled_inner,cellCoeff]
  refine (norm_sub_le_norm_sub_add_norm_sub _ ⟪cellLift n u,cellProduct h y⟫_ℂ _).trans ?_
  rw [←inner_sub_right,←inner_sub_left]
  refine (add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _)).trans ?_
  rw [(cellLift n).norm_map,a,one_mul]
  have t := product_norm h y
  rw [q,mul_one] at t
  exact (add_le_add z (mul_le_mul l t (norm_nonneg _) ((norm_nonneg _).trans l))).trans_eq (by ring)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.scaled_error
#print axioms XuGap.MagneticGrid.read_cell

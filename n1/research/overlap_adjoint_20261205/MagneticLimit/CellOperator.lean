import CellProjection

/-!
# Operator-norm comparison between the two four-dimensional subspaces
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

def modeSpace (F : Op n) := (missing F).map (cellLift n).toLinearMap

instance finite_modeSpace (F : Op n) : FiniteDimensional ℂ (modeSpace F) := by
  unfold modeSpace
  infer_instance

def modeProjection (F : Op n) : CellSpace →L[ℂ] CellSpace := planeProj (modeSpace F)

theorem mode_rank (f : ColumnControl s C F) : finrank ℂ (modeSpace F) = 4 :=
  ((missing F).equivMapOfInjective (cellLift n).toLinearMap
     (cellLift n).injective).finrank_eq.symm.trans f.four

theorem mode_reaches (f : ColumnControl s C F) (g : ColumnControl s B G) :
    reaches (modeSpace G) (modeSpace F) (compareCost s m C B*(n:ℝ)⁻¹) := by
  intro y hy
  obtain ⟨v,a,rfl⟩ := hy
  let w := (missing F).orthogonalProjection (restrictGrid n m v)
  refine ⟨cellLift n w,⟨w,w.prop,rfl⟩,?_⟩
  change ‖cellLift (n*m) v - cellLift n w‖ ≤ _ * ‖cellLift (n*m) v‖
  rw [(cellLift (n*m)).norm_map]
  exact cell_distance f g a

theorem projection_large {P Q : Submodule ℂ CellSpace} [FiniteDimensional ℂ P]
    [FiniteDimensional ℂ Q] {t : ℝ} (p : 0 ≤ t) (e : finrank ℂ P = finrank ℂ Q)
    (h : reaches P Q t) : ‖planeProj P-planeProj Q‖ ≤ 4*t := by
  rcases le_or_gt t (1/2) with b|b
  · exact (projection_distance p b e h).trans (by linarith only [p])
  refine ContinuousLinearMap.opNorm_le_bound _ (by positivity) fun x => ?_
  rw [ContinuousLinearMap.sub_apply]
  exact (norm_sub_le _ _).trans ((add_le_add (plane_contract P x) (plane_contract Q x)).trans
    (by linarith only [mul_le_mul_of_nonneg_right b.le (norm_nonneg x)]))

theorem mode_difference (f : ColumnControl s C F) (g : ColumnControl s B G) :
    ‖modeProjection G - modeProjection F‖ ≤ (4*compareCost s m C B)*(n:ℝ)⁻¹ := by
  have h := compare_pos s m f.price g.price
  exact (projection_large (by positivity) ((mode_rank g).trans (mode_rank f).symm)
    (mode_reaches f g)).trans_eq (by ring)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.mode_rank
#print axioms XuGap.MagneticGrid.mode_reaches
#print axioms XuGap.MagneticGrid.projection_large
#print axioms XuGap.MagneticGrid.mode_difference

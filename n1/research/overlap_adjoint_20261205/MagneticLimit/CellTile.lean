import CellSpace

/-!
# A coarse normalized column and its replication are the same step field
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

theorem tile_cell (x : Site n) (r : Site m) :
    gridCell (n*m) (nativeIndex (n*m) (tileGrid n m (x,r))) ⊆
    gridCell n (nativeIndex n x) := by
  intro y hy i hi
  have t := hy i hi
  change (coord (tileGrid n m (x,r)) i).val / ((n*m:ℕ):ℝ) ≤ y i ∧
    y i < (coord (tileGrid n m (x,r)) i).val / ((n*m:ℕ):ℝ) + 1/((n*m:ℕ):ℝ) at t
  change (coord x i).val / (n:ℝ) ≤ y i ∧ y i < (coord x i).val / (n:ℝ) + 1/(n:ℝ)
  rw [tile_val,←add_div,Nat.cast_mul,Nat.cast_add,Nat.cast_mul] at t
  rw [←add_div]
  have hn : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
  have hm : 0 < (m:ℝ) := by exact_mod_cast NeZero.pos m
  have a : ((coord r i).val:ℝ)+1 ≤ m := by exact_mod_cast (coord r i).isLt
  constructor
  · refine le_trans ?_ t.1
    rw [div_le_div_iff₀ hn (mul_pos hn hm)]
    linarith only [mul_nonneg (Nat.cast_nonneg (α:=ℝ) (coord r i).val) hn.le]
  · refine lt_of_lt_of_le t.2 ?_
    rw [div_le_div_iff₀ (mul_pos hn hm) hn]
    linarith only [mul_le_mul_of_nonneg_right a hn.le]

theorem cell_tiling (u : Fields n) (m : ℕ) [NeZero m] :
    cellLift (n*m) (replicateGrid n m u) = cellLift n u := by
  apply Lp.ext
  filter_upwards [cell_partition (n*m),cell_eval (replicateGrid n m u),cell_eval u] with x hx p q
  obtain ⟨y,hy⟩ := hx
  obtain ⟨⟨z,r⟩,rfl⟩ := (tileGrid n m).surjective y
  change cellVector _ _ = cellVector _ _
  rw [p _ hy,q _ (tile_cell z r hy),replicate_at,Nat.cast_mul,mul_pow,smul_smul,mul_assoc]
  have hm : (m:ℂ) ≠ 0 := by exact_mod_cast NeZero.ne m
  rw [mul_inv_cancel₀ (pow_ne_zero _ hm),mul_one]

theorem cell_distance (f : ColumnControl s C F) (g : ColumnControl s B G)
    {v : Fields (n*m)} (a : v ∈ missing G) :
    ‖cellLift (n*m) v - cellLift n ((missing F).orthogonalProjection (restrictGrid n m v))‖ ≤
      compareCost s m C B*(n:ℝ)⁻¹*‖v‖ := by
  refine (norm_sub_le_norm_sub_add_norm_sub _ (cellLift n (restrictGrid n m v)) _).trans ?_
  rw [←map_sub,(cellLift n).norm_map,←cell_tiling (restrictGrid n m v) m,
    ←map_sub,(cellLift (n*m)).norm_map]
  exact (add_le_add (replicate_distance g a) (transfer_distance f g a)).trans_eq
    (by unfold compareCost;ring)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.tile_cell
#print axioms XuGap.MagneticGrid.cell_tiling
#print axioms XuGap.MagneticGrid.cell_distance

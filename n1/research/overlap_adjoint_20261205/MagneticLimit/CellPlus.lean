import CellKernel

/-!
# Positive chirality and the pointwise bound in the common unit cube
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
open XuGap.ActualFiniteSU2OverlapU01 (gammaSpin)
open XuGap.NativeGridStep947 (step_sampling_error)
variable {f : Vec → Fiber}
open XuGap.ActualFiniteSU2OverlapU01 (gradingSpin)
variable {x : CellSpace}
theorem cell_grade (h : u ∈ missing F) :
    ∀ᵐ z ∂unitMeasure, ∀ j : Fin 3, gradingSpin.mulVec (fun i => cellVector u z j i) =
      fun i => cellVector u z j i := by
  filter_upwards [cell_partition n,cell_eval u] with z p q
  obtain ⟨k,hk⟩ := p
  intro j
  rw [q k hk,PiLp.smul_apply]
  change gradingSpin.mulVec ((n:ℂ)^2 • (fun i => u k j i)) = (n:ℂ)^2 • (fun i => u k j i)
  rw [Matrix.mulVec_smul,physicalPlus_grade u h.2]

theorem cell_point (d : ColumnControl s B F) (h : u ∈ missing F) :
    ∀ᵐ z ∂unitMeasure, ‖cellVector u z‖ ≤ pointCost (centerLoops s)*(B+1)*‖u‖ := by
  obtain ⟨k,v⟩ := control_word d h
  have p := (centerLoops_pos s).le
  have hn : (0:ℝ)<n := by exact_mod_cast NeZero.pos n
  filter_upwards [cell_partition n,cell_eval u] with z a b
  obtain ⟨j,hj⟩ := a
  rw [b j hj,norm_smul,norm_pow,Complex.norm_natCast]
  have e := (word_point d.late p (center_loops s n) k u j).trans
    (mul_le_mul_of_nonneg_left (add_le_add_right v _) (pointCost_pos p).le)
  exact (mul_le_mul_of_nonneg_left e (sq_nonneg (n:ℝ))).trans_eq (by field_simp;ring)

theorem mode_cell_point (d : ColumnControl s B F) (x : CellSpace) :
    ∀ᵐ z ∂unitMeasure, ‖modeProjection F x z‖ ≤ pointCost (centerLoops s)*(B+1)*‖x‖ ∧
      ∀ j : Fin 3, gradingSpin.mulVec (fun i => modeProjection F x z j i) =
        fun i => modeProjection F x z j i := by
  obtain ⟨u,h,e⟩ := plane_image (modeSpace F) x
  change cellLift n u = modeProjection F x at e
  have b := plane_contract (modeSpace F) x
  change ‖modeProjection F x‖ ≤ ‖x‖ at b
  rw [←e,(cellLift n).norm_map] at b
  rw [←e]
  have p := pointCost_pos (centerLoops_pos s).le
  have q := d.price
  filter_upwards [cell_grade h,cell_point d h] with z t r
  exact ⟨r.trans (mul_le_mul_of_nonneg_left b (by positivity)),t⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cell_grade
#print axioms XuGap.MagneticGrid.cell_point
#print axioms XuGap.MagneticGrid.mode_cell_point

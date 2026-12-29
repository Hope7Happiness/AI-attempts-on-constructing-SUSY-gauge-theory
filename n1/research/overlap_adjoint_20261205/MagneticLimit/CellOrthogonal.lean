import CellAction

/-!
# Exact orthogonality and the complementary estimate in physical units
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
omit [NeZero n] in
theorem original_left (q : u ∈ missing F) (v : Fields n) : ⟪u,bandDirac F v⟫_ℂ = 0 := by
  have e (w : Fields n) : ⟪u,plusProjection n w⟫_ℂ = ⟪u,w⟫_ℂ := by
    change ⟪u,((physicalPlus n).orthogonalProjection w : Fields n)⟫_ℂ = _
    rw [←(physicalPlus n).inner_orthogonalProjection_left_eq_right,
      orthogonalProjection_eq_self_iff.mpr q.2]
  have t : ⟪u,onFields F v⟫_ℂ = 0 :=
    ((occupied F).mem_orthogonal' u).mp q.1 _ (LinearMap.mem_range_self _ v)
  rw [literal_dirac,inner_add_right,e,t,inner_sub_right,e,sub_self,add_zero]

theorem scaled_orthogonal (F : Op n) (f : Vec → Fiber) :
    modeProjection F (cellLift n (scaledDirac F f)) = 0 := by
  refine congrArg Subtype.val ((orthogonalProjection_eq_zero_iff).mpr ?_ :
    (modeSpace F).orthogonalProjection (cellLift n (scaledDirac F f)) = 0)
  rw [mem_orthogonal]
  rintro _ ⟨u,hu,rfl⟩
  change ⟪cellLift n u,cellLift n (scaledDirac F f)⟫_ℂ = _
  rw [LinearIsometry.inner_map_map,scaledDirac,inner_smul_right,original_left hu,mul_zero]

theorem scaled_lower (q : ColumnControl s C F) (f : Vec → Fiber) :
    ‖cellLift n (sample n f)-modeProjection F (cellLift n (sample n f))‖ ≤
      (96/s.ε)*‖cellLift n (scaledDirac F f)‖ := by
  let v := sample n f
  let w := (missing F).orthogonalProjection v
  have e : cellLift n w ∈ modeSpace F := ⟨w,w.prop,rfl⟩
  have t : ‖cellLift n v-modeProjection F (cellLift n v)‖ ≤ ‖cellLift n v-cellLift n w‖ := by
    change ‖cellLift n v-((modeSpace F).orthogonalProjection (cellLift n v):CellSpace)‖ ≤ _
    rw [orthogonalProjection_minimal]
    exact ciInf_le (bddBelow_def.mpr ⟨0,by rintro _ ⟨z,rfl⟩;exact norm_nonneg _⟩)
      (⟨cellLift n w,e⟩:modeSpace F)
  rw [←map_sub,(cellLift n).norm_map] at t
  rw [(cellLift n).norm_map,scaledDirac,norm_smul,norm_mul,Complex.norm_natCast,Complex.norm_ofNat]
  exact t.trans ((control_distance q v).trans_eq (by dsimp only [v];ring))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.original_left
#print axioms XuGap.MagneticGrid.scaled_orthogonal
#print axioms XuGap.MagneticGrid.scaled_lower

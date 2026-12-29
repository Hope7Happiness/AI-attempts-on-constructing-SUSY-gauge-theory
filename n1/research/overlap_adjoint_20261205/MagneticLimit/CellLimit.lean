import CellChain

/-!
# The unique norm limit is independent of the initial denominator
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
theorem chain_refine (h : gridRange s n) (m : ℕ) [NeZero m] :
    Tendsto (chainProjection s (n*m)) atTop (𝓝 (chainLimit s n)) := by
  apply (chain_converges h).congr_dist
  refine squeeze_zero (fun _ => dist_nonneg) (fun j => ?_)
    (show Tendsto (fun j : ℕ => chainPrice s m * (n:ℝ)⁻¹ * (1/3:ℝ)^j)
      atTop (𝓝 0) by
      simpa only [mul_zero] using
        (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 1/3)
          (by norm_num : (1:ℝ)/3 < 1)).const_mul (chainPrice s m * (n:ℝ)⁻¹))
  have a : chainProjection s (n*m) j = referenceProjector s (n*3^j*m) :=
    projected_eq s (by ring)
  rw [a]
  exact chain_multiple h m j

theorem chain_unique (h : gridRange s n) (k : gridRange s m) :
    chainLimit s n = chainLimit s m := by
  apply tendsto_nhds_unique (chain_refine h m)
  refine (chain_refine k n).congr (fun j => ?_)
  exact projected_eq s (by ring)

def limitingProjection (s : Selection) :=
  haveI : NeZero (grid_start s).choose := ⟨(grid_start s).choose_spec.1.ne'⟩
  chainLimit s (grid_start s).choose

theorem limit_identification (h : gridRange s n) :
    chainLimit s n = limitingProjection s := by
  haveI : NeZero (grid_start s).choose := ⟨(grid_start s).choose_spec.1.ne'⟩
  exact chain_unique h (grid_start s).choose_spec.2

theorem reference_difference (h : gridRange s n) :
    ‖referenceProjector s n-limitingProjection s‖ ≤ (3/2*chainPrice s 3) * (n:ℝ)⁻¹ :=
  (limit_identification h) ▸ chain_error h

def convergencePrice (s : Selection) (C : ℝ) :=
  4*compareCost s 1 C (referencePrice s) + 3/2*chainPrice s 3

theorem mode_error (h : gridRange s n) (f : ColumnControl s C F) :
    ‖modeProjection F-limitingProjection s‖ ≤ convergencePrice s C*(n:ℝ)⁻¹ := by
  refine (norm_sub_le_norm_sub_add_norm_sub _ (referenceProjector s n) _).trans ?_
  rw [convergencePrice,add_mul]
  refine add_le_add ?_ (reference_difference h)
  rw [norm_sub_rev,projected_eq s (show n=n*1 by simp)]
  exact mode_difference f (reference_control (grid_product h 1))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.chain_refine
#print axioms XuGap.MagneticGrid.chain_unique
#print axioms XuGap.MagneticGrid.limit_identification
#print axioms XuGap.MagneticGrid.reference_difference
#print axioms XuGap.MagneticGrid.mode_error

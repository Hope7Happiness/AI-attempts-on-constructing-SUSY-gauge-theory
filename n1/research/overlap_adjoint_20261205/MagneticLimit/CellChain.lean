import CellReference

/-!
# A summable nested sequence for every admissible starting grid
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
def chainProjection (s : Selection) (n : ℕ) [NeZero n] (j : ℕ) :=
  referenceProjector s (n*3^j)

def chainPrice (s : Selection) (m : ℕ) [NeZero m] :=
  4*compareCost s m (referencePrice s) (referencePrice s)

theorem projected_eq (s : Selection) {n m : ℕ} [NeZero n] [NeZero m] (e : n = m) :
    referenceProjector s n = referenceProjector s m := by subst m; rfl

theorem chain_multiple (h : gridRange s n) (m : ℕ) [NeZero m] (j : ℕ) :
    dist (chainProjection s n j) (referenceProjector s (n*3^j*m)) ≤
      chainPrice s m * (n:ℝ)⁻¹ * (1/3:ℝ)^j := by
  rw [dist_comm,dist_eq_norm]
  have r := grid_product h (3^j)
  refine (mode_difference (reference_control r) (reference_control (grid_product r m))).trans_eq ?_
  rw [chainPrice,Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat,mul_inv,div_eq_mul_inv,one_mul,inv_pow]
  ring

theorem chain_step (h : gridRange s n) (j : ℕ) :
    dist (chainProjection s n j) (chainProjection s n (j+1)) ≤
      chainPrice s 3 * (n:ℝ)⁻¹ * (1/3:ℝ)^j := by
  have t : chainProjection s n (j+1) = referenceProjector s (n*3^j*3) :=
    projected_eq s (by rw [pow_succ,mul_assoc])
  rw [t]
  exact chain_multiple h 3 j

def chainLimit (s : Selection) (n : ℕ) [NeZero n] :=
  limUnder atTop (chainProjection s n)

theorem chain_converges (h : gridRange s n) :
    Tendsto (chainProjection s n) atTop (𝓝 (chainLimit s n)) :=
  (cauchySeq_of_le_geometric _ _ (by norm_num) (chain_step h)).tendsto_limUnder

theorem chain_error (h : gridRange s n) :
    ‖referenceProjector s n-chainLimit s n‖ ≤
      (3/2*chainPrice s 3) * (n:ℝ)⁻¹ := by
  have t := dist_le_of_le_geometric_of_tendsto₀ _ _ (by norm_num)
    (chain_step h) (chain_converges h)
  rw [dist_eq_norm,show chainProjection s n 0 = referenceProjector s n from
    projected_eq s (by simp)] at t
  exact t.trans_eq (by ring)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.projected_eq
#print axioms XuGap.MagneticGrid.chain_multiple
#print axioms XuGap.MagneticGrid.chain_step
#print axioms XuGap.MagneticGrid.chain_converges
#print axioms XuGap.MagneticGrid.chain_error

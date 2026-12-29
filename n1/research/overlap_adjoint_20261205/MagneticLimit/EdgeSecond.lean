import EdgeWord

/-!
# Second covariant differences from the same oriented square bound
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

def firstCost (D B : ℝ) := edgeCost D * (B+1)

def secondCost (D B : ℝ) := edgeCost D * (D*secondMoment + 2*B + firstCost D B)

theorem derivative_prices (p : 0 ≤ D) (q : 0 ≤ B) :
    0 ≤ firstCost D B ∧ 0 ≤ secondCost D B := by
  have := edgeCost_nonnegative p
  have := moment_nonneg
  unfold secondCost firstCost
  constructor <;> positivity

theorem step_first (hn : 8 ≤ n) (p : 0 ≤ D) (q : 0 ≤ B) (h : loops A (D*(n:ℝ)⁻¹^2))
    {m : ℕ} (e : ‖word m A (asSite v)‖ ≤ B*(n:ℝ)⁻¹^2*‖v‖) (s : Step) :
    ‖pathField A [s] v - v‖ ≤ firstCost D B*(n:ℝ)⁻¹*‖v‖ := by
  refine (covariant_step hn p h m s v).trans ?_
  have b : ‖word m A (asSite v)‖ ≤ B*(n:ℝ)⁻¹*‖v‖ :=
    e.trans (by gcongr; exact one_inverse n)
  unfold firstCost
  exact (mul_le_mul_of_nonneg_left (add_le_add b le_rfl) (edgeCost_nonnegative p)).trans_eq
    (by ring)

theorem step_second (hn : 8 ≤ n) (p : 0 ≤ D) (q : 0 ≤ B) (h : loops A (D*(n:ℝ)⁻¹^2))
    {m : ℕ} (e : ‖word m A (asSite v)‖ ≤ B*(n:ℝ)⁻¹^2*‖v‖) (s t : Step) :
    ‖pathField A [s] (pathField A [t] v-v) - (pathField A [t] v-v)‖ ≤
      secondCost D B*(n:ℝ)⁻¹^2*‖v‖ := by
  have a := (difference_word (by positivity) h m t v).trans
    (add_le_add le_rfl (mul_le_mul_of_nonneg_left e (by norm_num : (0:ℝ)≤2)))
  have b := mul_le_mul_of_nonneg_left (step_first hn p q h e t) (by positivity : 0 ≤ (n:ℝ)⁻¹)
  exact (covariant_step hn p h m s (pathField A [t] v-v)).trans
    ((mul_le_mul_of_nonneg_left (add_le_add a b) (edgeCost_nonnegative p)).trans_eq
    (by unfold secondCost;ring))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.derivative_prices
#print axioms XuGap.MagneticGrid.step_first
#print axioms XuGap.MagneticGrid.step_second

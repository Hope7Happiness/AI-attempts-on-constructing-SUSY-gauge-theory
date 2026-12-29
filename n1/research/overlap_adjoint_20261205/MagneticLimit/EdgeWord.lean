import EdgeCommute

/-!
# One signed derivative of the full winding sum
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

theorem edge_commutator (p : 0 ≤ δ) (h : loops A δ) (m : ℕ) (s : Step) (v : Fields n) :
    ‖word m A (asSite (pathField A [s] v)) - pathField A [s] (word m A (asSite v))‖ ≤
      (δ*‖v‖)*secondMoment := by
  rw [word_sum,word_sum]
  have b := (walk A [s]).toContinuousLinearMap.hasSum (lift_summable m A v).hasSum
  exact sum_weight m ((lift_summable m A (pathField A [s] v)).hasSum.sub b)
    (by positivity) (commute_offset p h m s v)

theorem word_subtract (m : ℕ) (A : Config n) (u v : Fields n) :
    word m A (asSite (u-v)) = word m A (asSite u) - word m A (asSite v) := by
  have h := word_additive m A (u-v) v
  rw [sub_add_cancel] at h
  exact eq_sub_of_add_eq h.symm

theorem difference_word (p : 0 ≤ δ) (h : loops A δ) (m : ℕ) (s : Step) (v : Fields n) :
    ‖word m A (asSite (pathField A [s] v - v))‖ ≤
      (δ*‖v‖)*secondMoment + 2*‖word m A (asSite v)‖ := by
  rw [word_subtract]
  refine (norm_sub_le_norm_sub_add_norm_sub _ (pathField A [s] (word m A (asSite v))) _).trans
    (add_le_add (edge_commutator p h m s v) ((norm_sub_le _ _).trans ?_))
  rw [path_isometry,two_mul]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.edge_commutator
#print axioms XuGap.MagneticGrid.word_subtract
#print axioms XuGap.MagneticGrid.difference_word

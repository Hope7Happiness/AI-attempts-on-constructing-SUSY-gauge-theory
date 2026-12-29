import PairCriterion

/-!
# Cost of commuting one covariant step through a lifted offset
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators
set_option maxHeartbeats 340000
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

theorem native_spin (A : Config n) (x : FlatSite n) (s : Step) (K : SpinOp) (w : Fiber) :
    nativeStep A x s (spinLift K w) = spinLift K (nativeStep A x s w) :=
  congrArg (fun T : FiberMap => T w) (spin_color_commute K _).eq.symm

theorem single_spoke (A : Config n) (x : FlatSite n) (s : Step) :
    spoke A x [s] = nativeStep A x s := by
  rw [spoke,gridPath,gridPath,mul_one]

theorem left_row (m : ℕ) (s : Step) (A : Config n) (v : Fields n)
    (z : Index) (x : FlatSite n) :
    readField n (offset m A (pathField A [s] v) z) x =
    spinLift (KOp m z) (spoke A x (readPath z ++ [turnStep s])
      (readField n v (torusShift n x (z + stepVector (turnStep s))))) := by
  rw [read_offset,read_step,torusShift_add,spoke_append,read_end,single_spoke,
    ContinuousLinearMap.mul_apply,spoke]

theorem right_row (m : ℕ) (s : Step) (A : Config n) (v : Fields n)
    (z : Index) (x : FlatSite n) :
    readField n (pathField A [s] (offset m A v z)) x =
    spinLift (KOp m z) (spoke A x (turnStep s :: readPath z)
      (readField n v (torusShift n x (z + stepVector (turnStep s))))) := by
  rw [read_step,read_offset,torusShift_add,add_comm (stepVector (turnStep s)) z,native_spin,
    spoke,gridPath,ContinuousLinearMap.mul_apply]

theorem commute_row (p : 0 ≤ δ) (h : loops A δ) (m : ℕ) (s : Step)
    (v : Fields n) (z : Index) (x : FlatSite n) :
    ‖readField n (offset m A (pathField A [s] v) z) x -
      readField n (pathField A [s] (offset m A v z)) x‖ ≤
      ‖KOp m z‖*(indexLength z*δ)*‖readField n v (torusShift n x (z+stepVector (turnStep s)))‖ := by
  have b := spoke_slide p h x (readPath z) (turnStep s)
  rw [read_length] at b
  rw [left_row,right_row]
  exact lift_chord _ _ (KOp m z) _ b

theorem commute_offset (p : 0 ≤ δ) (h : loops A δ) (m : ℕ) (s : Step) (v : Fields n) (z : Index) :
    ‖offset m A (pathField A [s] v) z - pathField A [s] (offset m A v z)‖ ≤
      (δ*‖v‖)*absoluteWeight m z := by
  have t := index_nonneg z
  rw [←(readField n).norm_map,map_sub]
  refine (shifted_bound (z+stepVector (turnStep s)) v _
    (by positivity : 0 ≤ ‖KOp m z‖*(indexLength z*δ)) (commute_row p h m s v z)).trans ?_
  have b : indexLength z * ‖KOp m z‖ ≤ absoluteWeight m z :=
    (mul_le_mul_of_nonneg_right (by nlinarith : indexLength z ≤ (1+indexLength z)^2)
      (norm_nonneg _)).trans (weight_dominates m z)
  exact (show ‖KOp m z‖*(indexLength z*δ)*‖v‖ =
    (δ*‖v‖)*(indexLength z*‖KOp m z‖) by ring).trans_le
      (mul_le_mul_of_nonneg_left b (by positivity))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.native_spin
#print axioms XuGap.MagneticGrid.single_spoke
#print axioms XuGap.MagneticGrid.left_row
#print axioms XuGap.MagneticGrid.right_row
#print axioms XuGap.MagneticGrid.commute_row
#print axioms XuGap.MagneticGrid.commute_offset

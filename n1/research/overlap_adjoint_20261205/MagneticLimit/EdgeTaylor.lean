import EdgeLinear

/-!
# The physical Dirac derivative with a square-summable Taylor error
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

def linearRemainder (A : Config n) (v : Fields n) (W : Fin 4 → Fields n) (r : ℝ) : Prop :=
  ∀ z : Index, ‖pathField A (shortest (winding z)) v - affineField v W z‖ ≤
    r*(1+indexLength z)^2

variable {W : Fin 4 → Fields n}

theorem linear_price (p : 0 ≤ r) (h : linearRemainder A v W r) (m : ℕ) (z : Index) :
    ‖offset m A v z - affineOffset m v W z‖ ≤ r*absoluteWeight m z := by
  let w := pathField A (shortest (winding z)) v - affineField v W z
  have e : ‖offset m A v z - affineOffset m v W z‖ ≤ ‖KOp m z‖ * ‖w‖ := by
    apply perm_bound w _ (Equiv.refl _) (norm_nonneg _)
    intro x
    change ‖multiplier m z _ - multiplier m z _‖ ≤ ‖KOp m z‖ * ‖w x‖
    rw [multiplier_sub]
    exact multiplier_norm m z (w x)
  refine e.trans ((mul_le_mul_of_nonneg_left (h z) (norm_nonneg _)).trans ?_)
  rw [mul_comm (‖KOp m z‖),mul_assoc]
  exact mul_le_mul_of_nonneg_left (weight_dominates m z) p

theorem linear_word (p : 0 ≤ r) (h : linearRemainder A v W r) (m : ℕ) :
    ‖word m A (asSite v) - affineDirac W‖ ≤ r*secondMoment := by
  have d : Summable (fun z => offset m A v z - affineOffset m v W z) :=
    (Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (linear_price p h m)
      ((show Summable (absoluteWeight m) from KOp_weighted_summable m 2).mul_left r)).of_norm
  have b := (lift_summable m A v).hasSum.sub d.hasSum
  simp only [sub_sub_cancel] at b
  have a : (∑' z, offset m A v z) - ∑' z, (offset m A v z - affineOffset m v W z) =
      affineDirac W := by
    apply PiLp.ext
    intro x
    apply PiLp.ext
    intro j
    let f := PiLp.proj (𝕜:=ℂ) 2 (fun _ : Site n => Fiber) x
    let g := PiLp.proj (𝕜:=ℂ) 2 (fun _ : Fin 3 => Spin) j
    exact ((g.comp f).hasSum b).unique (affine_read m v W x j)
  rw [word_sum,←a,sub_sub_cancel]
  exact sum_weight m d.hasSum p (linear_price p h m)

def linkDerivative (A : Config n) (v : Fields n) := fun i => meanDelta (linkSteps A i) v

theorem link_remainder (p : 0 ≤ r) (h : secondAt (linkSteps A) v r) :
    linearRemainder A v (linkDerivative A v) r := by
  intro z
  have d := walk_cost h p (shortest (winding z))
  rw [link_ride,tangent,steps_sum,shortest_end,shortest_length,reflected_length] at d
  exact d.trans (mul_le_mul_of_nonneg_left (by linarith [index_nonneg z]) p)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.linear_price
#print axioms XuGap.MagneticGrid.linear_word
#print axioms XuGap.MagneticGrid.link_remainder

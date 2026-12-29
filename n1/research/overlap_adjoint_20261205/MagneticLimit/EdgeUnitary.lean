import EdgeSecond

/-!
# Covariant translations on the original site, color and spin spaces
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

theorem path_cancel (A : Config n) (s : Step) (v : Fields n) :
    pathField A [s] (pathField A [opposite s] v) = v := by
  apply (readField n).injective
  apply PiLp.ext
  intro x
  rw [read_step,read_step,turn_opposite,shift_back,
    ←ContinuousLinearMap.mul_apply,native_cancel,ContinuousLinearMap.one_apply]

def linkSteps (A : Config n) : Directions (Fields n) := fun i =>
  { toFun := pathField A [(i,true)]
    invFun := pathField A [(i,false)]
    left_inv := fun v => path_cancel A (i,false) v
    right_inv := fun v => path_cancel A (i,true) v
    map_add' := fun v w => (walk A [(i,true)]).map_add v w
    map_smul' := fun c v => (walk A [(i,true)]).map_smul c v
    norm_map' := path_isometry A [(i,true)] }

theorem link_step (A : Config n) (s : Step) (v : Fields n) :
    moveOne (linkSteps A) s v = pathField A [s] v := by
  rcases s with ⟨i,b⟩
  cases b <;> rfl

theorem link_ride (A : Config n) (l : List Step) (v : Fields n) :
    ride (linkSteps A) l v = pathField A l v := by
  induction l with
  | nil => rfl
  | cons s l ih => rw [ride_cons,ih,link_step]; rfl

theorem link_second (hn : 8 ≤ n) (p : 0 ≤ D) (q : 0 ≤ B) (h : loops A (D*(n:ℝ)⁻¹^2))
    {m : ℕ} (e : ‖word m A (asSite v)‖ ≤ B*(n:ℝ)⁻¹^2*‖v‖) :
    secondAt (linkSteps A) v (secondCost D B*(n:ℝ)⁻¹^2*‖v‖) :=
  fun i j => step_second hn p q h e (i,true) (j,true)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.path_cancel
#print axioms XuGap.MagneticGrid.link_step
#print axioms XuGap.MagneticGrid.link_ride
#print axioms XuGap.MagneticGrid.link_second

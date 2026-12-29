import TileCost

/-!
# Ordered products on the original torus and both orientations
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

def axisProduct (A : Config n) (x : Site n) (i : Fin 4) : ℕ → SU2
  | 0 => 1
  | j+1 => axisProduct A x i j * A (axisSite x i j,i)

def tileLink (n m : ℕ) [NeZero n] [NeZero m] (A : Config (n*m)) : Config n :=
  fun p => axisProduct A (baseSite m p.1) p.2 m

theorem join_paths (A : Config n) (v : Fields n) (l r : List Step) :
    pathField A (l++r) v = pathField A l (pathField A r v) := by
  induction l with
  | nil => rfl
  | cons s l ih =>
    rw [List.cons_append,←link_ride,ride_cons,link_step,link_ride,ih]
    rfl

theorem repeated_cancel (A : Config n) (s : Step) (j : ℕ) (v : Fields n) :
    pathField A (List.replicate j s) (pathField A (List.replicate j (opposite s)) v) = v := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [List.replicate_succ',List.replicate_succ,join_paths]
    change pathField A (List.replicate j s) (pathField A [s] (pathField A [opposite s]
      (pathField A (List.replicate j (opposite s)) v))) = v
    rw [path_cancel,ih]

theorem positive_product (A : Config n) (v : Fields n) (x : Site n) (i : Fin 4) (j : ℕ) :
    pathField A (List.replicate j (i,true)) v x =
      fiberAct (axisProduct A x i j) (v (axisSite x i j)) := by
  induction j generalizing v with
  | zero => exact (fiber_one _).symm
  | succ j ih =>
    rw [List.replicate_succ',join_paths,ih,axisProduct,axisSite,fiber_mul]
    rfl

theorem restrict_step (A : Config (n*m)) (v : Fields (n*m)) (s : Step) :
    pathField (tileLink n m A) [s] (restrictGrid n m v) =
      restrictGrid n m (pathField A (List.replicate m s) v) := by
  have a (i : Fin 4) (w : Fields (n*m)) :
      pathField (tileLink n m A) [(i,true)] (restrictGrid n m w) =
        restrictGrid n m (pathField A (List.replicate m (i,true)) w) := by
    apply PiLp.ext
    intro x
    rw [restrict_at,positive_product,axis_end]
    change fiberAct (axisProduct A (baseSite m x) i m)
      ((m:ℂ)^2 • w (baseSite m (advance x i))) = _
    rw [map_smul]
  rcases s with ⟨i,_|_⟩
  · apply (linkSteps (tileLink n m A) i).injective
    change pathField (tileLink n m A) [(i,true)] (pathField _ [(i,false)] _) =
      pathField (tileLink n m A) [(i,true)] (restrictGrid n m _)
    rw [a]
    exact (path_cancel _ (i,true) _).trans
      (congrArg (restrictGrid n m) (repeated_cancel A (i,true) m v)).symm
  exact a i v

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.join_paths
#print axioms XuGap.MagneticGrid.repeated_cancel
#print axioms XuGap.MagneticGrid.positive_product
#print axioms XuGap.MagneticGrid.restrict_step

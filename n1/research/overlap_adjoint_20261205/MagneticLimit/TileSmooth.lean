import TileWind

/-!
# First derivative of the product of the original smooth links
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
open Set Matrix
open scoped Matrix.L2OpNorm
open XuGap.NativePTransitions947 XuGap.NativePSU2947
open XuGap.ActualFiniteSU2OverlapU01 (fundamental)

def chainEdge (ε : ℝ) (i : Fin 4) : ℕ → Vec × ℝ → Mat
  | 0,_ => 1
  | j+1,p => chainEdge ε i j p * matrixEdge ε i (p.1 + p.2 • ((j:ℝ) • e i),p.2)

theorem chain_zero (ε : ℝ) (i : Fin 4) (j : ℕ) (x : Vec) :
    chainEdge ε i j (x,0) = 1 := by
  induction j with
  | zero => rfl
  | succ j ih => rw [chainEdge,ih,matrixEdge_zero,mul_one]

theorem chain_smooth (ε : ℝ) (i : Fin 4) (j : ℕ) : ContDiff ℝ 2 (chainEdge ε i j) := by
  induction j with
  | zero => exact contDiff_const
  | succ j ih =>
    exact ih.mul ((smooth_edge ε i).comp
      (show ContDiff ℝ 2 (fun p : Vec × ℝ => (p.1 + p.2 • ((j:ℝ) • e i),p.2)) by fun_prop))

theorem chain_derivative (ε : ℝ) (i : Fin 4) (j : ℕ) (x : Vec) :
    HasDerivAt (fun t : ℝ => chainEdge ε i j (x,t)) ((j:ℝ) • velocity ε x i) 0 := by
  induction j with
  | zero =>
    rw [Nat.cast_zero,zero_smul]
    exact hasDerivAt_const _ _
  | succ j ih =>
    have w := ih.mul (moving_edge ε x ((j:ℝ) • e i) i)
    rw [chain_zero,matrixEdge_zero,one_mul,mul_one] at w
    rw [Nat.cast_succ,add_smul,one_smul]
    exact w

theorem chain_taylor (ε : ℝ) (i : Fin 4) (j : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ x ∈ Icc (0:Vec) 1, ∀ t ∈ Icc (0:ℝ) 1,
    ‖chainEdge ε i j (x,t) - 1 - t • ((j:ℝ) • velocity ε x i)‖ ≤ C*t^2 := by
  simpa only [chain_zero] using cell_taylor _ (chain_smooth ε i j) (Icc (0:Vec) 1)
    isCompact_Icc (convex_Icc _ _) _ (chain_derivative ε i j)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.chain_zero
#print axioms XuGap.MagneticGrid.chain_smooth
#print axioms XuGap.MagneticGrid.chain_derivative
#print axioms XuGap.MagneticGrid.chain_taylor

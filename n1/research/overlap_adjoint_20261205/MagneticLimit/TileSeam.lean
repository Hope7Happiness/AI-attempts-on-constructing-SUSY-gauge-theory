import TileProduct

/-!
# Subdivision preserves the winding transition exactly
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

theorem restricted_path (A : Config (n*m)) (v : Fields (n*m)) (l : List Step) :
    pathField (tileLink n m A) l (restrictGrid n m v) =
      restrictGrid n m (pathField A (repeatSteps m l) v) := by
  induction l with
  | nil => rfl
  | cons s l ih =>
    rw [repeatSteps,List.flatMap_cons,join_paths,←restrict_step,←repeatSteps,←ih]
    rfl

theorem rotation_zero (x : Vec) : rotation 0 x = 1 := by
  simp [rotation,Omega,theta,winding,diagonalU_zero]

theorem chain_prefix (ε : ℝ) (x : Site n) (i : Fin 4) (j : ℕ) (h : j ≤ m) :
    fundamental (axisProduct (seam (reference ε (n*m))) (baseSite m x) i j) =
      chainEdge ε i j (vertex x,((n*m:ℕ):ℝ)⁻¹) *
        (↑(if j=m then rotation (wind x i) (vertex (advance x i)) else 1) : Mat) := by
  induction j with
  | zero =>
    rw [if_neg (NeZero.ne m).symm,Units.val_one,mul_one]
    rfl
  | succ j ih =>
    have p : j < m := h
    have a := ih p.le
    rw [if_neg p.ne,Units.val_one,mul_one] at a
    have e := congrArg Units.val (forward_link ε (axisSite (baseSite m x) i j) i)
    rw [axis_wind x i p,axis_vertex x i p,Units.val_mul] at e
    rw [axisProduct,ActualU1GaugeAdmissionU01.fund_mul,a,chainEdge]
    change _ * (unitaryLink _ : Mat) = _
    rw [e,smul_smul,mul_comm (j:ℝ),mul_assoc]
    by_cases b : j+1=m
    · have t : advance (axisSite (baseSite m x) i j) i = baseSite m (advance x i) := by
        rw [←axisSite,show j.succ=m from b,axis_end]
      rw [if_pos b,if_pos b,t,base_vertex]
      rfl
    · rw [if_neg b,if_neg b,rotation_zero]
      rfl

theorem tile_price (ε : ℝ) (m : ℕ) [NeZero m] :
    ∃ C : ℝ, 0 < C ∧ ∀ n : ℕ, ∀ [NeZero n],
      nearby (seam (reference ε n)) (tileLink n m (seam (reference ε (n*m)))) (C*(n:ℝ)⁻¹^2) := by
  obtain ⟨C,p,t⟩ := subdivision_uniform ε m
  refine ⟨C,p,?_⟩
  intro n _ x i
  rw [norm_sub_rev,tileLink,chain_prefix ε x i m le_rfl,if_pos rfl]
  have a := congrArg Units.val (forward_link ε x i)
  rw [Units.val_mul] at a
  change ‖_ - (unitaryLink _ : Mat)‖ ≤ _
  rw [a,←sub_mul]
  refine (norm_mul_le _ _).trans ?_
  rw [rotation,special_norm _ (Omega_SU _ _),mul_one]
  exact t n i _ (vertex_range x)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.restricted_path
#print axioms XuGap.MagneticGrid.rotation_zero
#print axioms XuGap.MagneticGrid.chain_prefix
#print axioms XuGap.MagneticGrid.tile_price

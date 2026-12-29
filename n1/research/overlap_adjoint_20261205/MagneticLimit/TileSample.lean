import TileGrid

/-!
# Normalized restriction and the physical slash on a sublattice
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

def restrictGrid (n m : ℕ) [NeZero m] : Fields (n*m) →ₗ[ℂ] Fields n where
  toFun v := asSite.symm (fun x => (m:ℂ)^2 • v (baseSite m x))
  map_add' u v := by
    apply PiLp.ext
    exact fun x => smul_add ((m:ℂ)^2) (u (baseSite m x)) (v (baseSite m x))
  map_smul' c u := by
    apply PiLp.ext
    exact fun x => smul_comm ((m:ℂ)^2) c (u (baseSite m x))

omit [NeZero n] in
theorem restrict_at (v : Fields (n*m)) (x : Site n) :
    restrictGrid n m v x = (m:ℂ)^2 • v (baseSite m x) := rfl

omit [NeZero n] in
theorem restrict_bound (v : Fields (n*m)) :
    ‖restrictGrid n m v‖ ≤ (m:ℝ)^2 * ‖v‖ := by
  apply le_of_sq_le_sq _ (by positivity)
  rw [PiLp.norm_sq_eq_of_L2,mul_pow,PiLp.norm_sq_eq_of_L2]
  simp only [restrict_at,norm_smul,norm_pow,Complex.norm_natCast,mul_pow,←Finset.mul_sum]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [tile_sites]
  exact single_le_sum (f:=fun r => ∑ x, ‖v (tileGrid n m (x,r))‖^2)
    (fun _ _ => sum_nonneg fun _ _ => sq_nonneg _) (mem_univ 0)

omit [NeZero n] in
theorem restrict_affine (v : Fields (n*m)) (W : Fin 4 → Fields (n*m)) (z : Index) :
    restrictGrid n m (affineField v W z) =
    affineField (restrictGrid n m v) (fun i => restrictGrid n m (W i)) z := by
  simp only [affineField,map_add,map_sum,map_smul]

omit [NeZero n] in
theorem physical_slash_scale (j : Fin 3) (W : Fin 4 → Fiber) (c : ℂ) :
    physicalSlash j (fun i => c • W i) = c • physicalSlash j W := by
  rw [physicalSlash,physicalSlash,Finset.smul_sum]
  apply sum_congr rfl
  intro i _
  rw [PiLp.smul_apply,map_smul,Matrix.mulVec_smul,map_smul]

omit [NeZero n] in
theorem restrict_dirac (W : Fin 4 → Fields (n*m)) (c : ℂ) :
    affineDirac (fun i => restrictGrid n m (c • W i)) =
    c • restrictGrid n m (affineDirac W) := by
  apply PiLp.ext
  intro x
  apply PiLp.ext
  intro j
  change (1/2:ℂ) • physicalSlash j (fun i => restrictGrid n m (c • W i) x) =
    c • (m:ℂ)^2 • (1/2:ℂ) • physicalSlash j (fun i => W i (baseSite m x))
  simp only [restrict_at,PiLp.smul_apply,physical_slash_scale]
  module

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.restrict_at
#print axioms XuGap.MagneticGrid.restrict_bound
#print axioms XuGap.MagneticGrid.restrict_affine
#print axioms XuGap.MagneticGrid.physical_slash_scale
#print axioms XuGap.MagneticGrid.restrict_dirac

import TileSeam

/-!
# The coarse ordered word on the restriction of a low column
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

variable {W : Fin 4 → Fields (n*m)}

theorem restricted_error {A : Config (n*m)} {v : Fields (n*m)}
    (p : 0 ≤ r) (h : secondAt (linkSteps A) v r) :
    linearRemainder (tileLink n m A) (restrictGrid n m v)
      (fun i => restrictGrid n m ((m:ℂ) • linkDerivative A v i)) ((m:ℝ)^4*r) := by
  intro z
  have a := long_error p h m z
  have b := restrict_bound (pathField A (repeatSteps m (shortest (winding z))) v -
      affineField v ((m:ℂ) • linkDerivative A v) z)
  rw [map_sub,restrict_affine] at b
  rw [restricted_path]
  exact b.trans ((mul_le_mul_of_nonneg_left a (sq_nonneg _)).trans_eq (by ring))

omit [NeZero n] in
theorem restricted_derivative (W : Fin 4 → Fields (n*m)) :
    ‖affineDirac (fun i => restrictGrid n m ((m:ℂ) • W i))‖ ≤
      (m:ℝ)^3*‖affineDirac W‖ := by
  rw [restrict_dirac,norm_smul,Complex.norm_natCast]
  exact (mul_le_mul_of_nonneg_left (restrict_bound (affineDirac W)) (Nat.cast_nonneg _)).trans_eq
    (by ring)

def sampleCost (m : ℕ) (D B : ℝ) :=
  (m:ℝ)^4*secondCost D B*secondMoment +
    (m:ℝ)^3*(B+secondCost D B*secondMoment)

theorem sample_pos (m : ℕ) (p : 0 ≤ D) (q : 0 ≤ B) : 0 ≤ sampleCost m D B := by
  have a := moment_nonneg
  have b := (derivative_prices p q).2
  unfold sampleCost
  positivity

theorem tile_estimate {A : Config (n*m)} {v : Fields (n*m)}
    (hn : 8 ≤ n*m) (p : 0 ≤ D) (q : 0 ≤ B) (h : loops A (D*((n*m:ℕ):ℝ)⁻¹^2))
    {k : ℕ} (a : ‖word k A (asSite v)‖ ≤ B*((n*m:ℕ):ℝ)⁻¹^2*‖v‖) (l : ℕ) :
    ‖word l (tileLink n m A) (asSite (restrictGrid n m v))‖ ≤
    sampleCost m D B*(n:ℝ)⁻¹^2*‖v‖ := by
  have z := (derivative_prices p q).2
  have b := linear_word (by positivity)
    (restricted_error (by positivity) (link_second hn p q h a)) l
  have t := (restricted_derivative (n:=n) (linkDerivative A v)).trans
    (mul_le_mul_of_nonneg_left (word_derivative hn p q h a) (by positivity))
  rw [norm_sub_rev] at b
  have f := (norm_le_norm_add_norm_sub _ _).trans (add_le_add t b)
  refine f.trans ?_
  calc
    _ = sampleCost m D B*((n*m:ℕ):ℝ)⁻¹^2*‖v‖ := by unfold sampleCost; ring
    _ ≤ _ := by
      have := sample_pos m p q
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
        (pow_le_pow_left₀ (mesh_range (n*m)).1 (mesh_mono n m) 2) this) (norm_nonneg _)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.restricted_error
#print axioms XuGap.MagneticGrid.restricted_derivative
#print axioms XuGap.MagneticGrid.sample_pos
#print axioms XuGap.MagneticGrid.tile_estimate

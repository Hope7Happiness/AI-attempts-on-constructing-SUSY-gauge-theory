import TileDepth

/-!
# Variation and replication on the entire refined grid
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
open Module Submodule
variable {s : Selection} {K : ℕ} {F : Op n} {G : Op (n*m)}
open XuGap.NativePTransitions947 (Shift)
variable {r₀ : Site m} {i : Fin 4}

theorem tile_spread (g : ColumnControl s B G) {v : Fields (n*m)} (a : v ∈ missing G)
    (r : Site m) :
    ‖tileView n m r v - tileView n m 0 v‖ ≤
    4*insideCost s B*(n:ℝ)⁻¹*‖v‖ := by
  let d := insideCost s B*((n*m:ℕ):ℝ)⁻¹*‖v‖
  have b (k : ℕ) (y : Site m) (h : tileDepth y ≤ k) :
      ‖tileView n m y v - tileView n m 0 v‖ ≤ (tileDepth y:ℝ)*d := by
    induction k generalizing y with
    | zero =>
      by_cases t : y = 0
      · rw [t,sub_self,norm_zero,show tileDepth (0:Site m) = 0 by exact Nat.eq_zero_of_le_zero (t ▸ h),
          Nat.cast_zero,zero_mul]
      obtain ⟨x,_,_,_,e⟩ := tile_prev y t
      omega
    | succ k ih =>
      by_cases t : y = 0
      · rw [t,sub_self,norm_zero]
        have := inside_pos s g.price
        unfold d
        positivity
      obtain ⟨x,i,p,e,l⟩ := tile_prev y t
      have w := tile_delta g a p
      rw [e] at w
      exact (norm_sub_le_norm_sub_add_norm_sub _ (tileView n m x v) _).trans
        ((add_le_add w (ih x (by omega))).trans_eq (by rw [l,Nat.cast_add,Nat.cast_one];unfold d;ring))
  have := inside_pos s g.price
  refine (b _ r le_rfl).trans ((mul_le_mul_of_nonneg_right
    (Nat.cast_le (α:=ℝ) |>.mpr (tile_depth_le r)) (by unfold d;positivity)).trans_eq ?_)
  unfold d
  rw [Nat.cast_mul,Nat.cast_ofNat,←mesh_scale n m]
  ring

def replicateGrid (n m : ℕ) [NeZero m] : Fields n →ₗ[ℂ] Fields (n*m) where
  toFun u := asSite.symm fun y => ((m:ℂ)^2)⁻¹ • u ((tileGrid n m).symm y).1
  map_add' u v := by
    apply PiLp.ext
    exact fun y => smul_add ((m:ℂ)^2)⁻¹ (u ((tileGrid n m).symm y).1) (v ((tileGrid n m).symm y).1)
  map_smul' c u := by
    apply PiLp.ext
    exact fun y => smul_comm ((m:ℂ)^2)⁻¹ c (u ((tileGrid n m).symm y).1)

omit [NeZero n] in
theorem replicate_at (u : Fields n) (x : Site n) (r : Site m) :
    replicateGrid n m u (tileGrid n m (x,r)) = ((m:ℂ)^2)⁻¹ • u x := by
  change ((m:ℂ)^2)⁻¹ • u ((tileGrid n m).symm (tileGrid n m (x,r))).1 = _
  rw [Equiv.symm_apply_apply]

omit [NeZero n] in
theorem replicate_restrict (v : Fields (n*m)) (x : Site n) (r : Site m) :
    replicateGrid n m (restrictGrid n m v) (tileGrid n m (x,r)) = v (baseSite m x) := by
  have hm : (m:ℂ) ≠ 0 := by exact_mod_cast NeZero.ne m
  rw [replicate_at,restrict_at,inv_smul_smul₀ (pow_ne_zero 2 hm)]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.tile_spread
#print axioms XuGap.MagneticGrid.replicate_at
#print axioms XuGap.MagneticGrid.replicate_restrict

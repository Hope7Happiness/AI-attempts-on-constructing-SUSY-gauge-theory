import TileSpread

/-!
# Counting norm of the full replicated restriction error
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

def residueCost (s : Selection) (m : ℕ) (B : ℝ) :=
  (m:ℝ)^2*(4*insideCost s B)

theorem replicate_distance (g : ColumnControl s B G) {v : Fields (n*m)} (a : v ∈ missing G) :
    ‖v-replicateGrid n m (restrictGrid n m v)‖ ≤ residueCost s m B*(n:ℝ)⁻¹*‖v‖ := by
  have p := inside_pos s g.price
  apply le_of_sq_le_sq _ (by unfold residueCost;positivity)
  rw [PiLp.norm_sq_eq_of_L2,tile_sites]
  have b := sum_le_sum (s:=univ) (fun r (_ : r ∈ (univ : Finset (Site m))) =>
    pow_le_pow_left₀ (norm_nonneg _) (tile_spread g a r) 2)
  refine le_trans (le_of_eq ?_) (b.trans_eq ?_)
  · apply sum_congr rfl
    intro r _
    rw [PiLp.norm_sq_eq_of_L2]
    simp only [PiLp.sub_apply,replicate_restrict,tile_view_value,baseSite]
  · rw [sum_const,card_univ,show Fintype.card (Site m) = m^4 by simp [Site]; ring,
       nsmul_eq_mul,Nat.cast_pow]
    unfold residueCost
    ring

def compareCost (s : Selection) (m : ℕ) [NeZero m] (C B : ℝ) :=
  residueCost s m B+(192/s.ε)*transferCost s m C B

theorem compare_pos (s : Selection) (m : ℕ) [NeZero m] (p : 0 ≤ C) (q : 0 ≤ B) :
    0 < compareCost s m C B := by
  have a := inside_pos s q
  have b := transfer_pos s m p q
  have t := s.shift.1
  have hm : 0 < (m:ℝ) := by exact_mod_cast NeZero.pos m
  unfold compareCost residueCost
  positivity

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.replicate_distance
#print axioms XuGap.MagneticGrid.compare_pos

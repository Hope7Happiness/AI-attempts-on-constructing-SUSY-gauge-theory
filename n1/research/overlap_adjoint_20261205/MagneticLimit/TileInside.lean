import TileLocal

/-!
# Residue steps never cross an exterior seam inside a cell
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

omit [NeZero n] [NeZero m] in
theorem tile_val (x : Site n) (r : Site m) (i : Fin 4) :
    (coord (tileGrid n m (x,r)) i).val = (coord r i).val + m*(coord x i).val := by
  rw [tile_coord]
  rfl

theorem tile_interior (x : Site n) (h : (coord r₀ i).val+1 < m) :
    wind (tileGrid n m (x,r₀)) i = 0 ∧
    advance (tileGrid n m (x,r₀)) i = tileGrid n m (x,advance r₀ i) := by
  have b : (coord (tileGrid n m (x,r₀)) i).val + 1 < n*m := by
    rw [tile_val]
    have z : m*((coord x i).val+1) ≤ n*m := by
      rw [mul_comm n]
      exact Nat.mul_le_mul_left m (coord x i).isLt
    rw [Nat.mul_succ] at z
    omega
  refine ⟨by rw [wind,if_neg b.ne],?_⟩
  apply (nativeIndex (n*m)).injective
  funext k
  change coord _ k = coord _ k
  rw [coord_next,tile_coord x (advance r₀ i),coord_next]
  by_cases p : i=k
  · subst k
    rw [if_pos rfl,if_pos rfl]
    apply Fin.ext
    rw [Fin.val_add,Fin.val_one',Nat.add_mod_mod,Nat.mod_eq_of_lt b,tile_val]
    change _ = (coord r₀ i + 1).val + m*(coord x i).val
    rw [Fin.val_add,Fin.val_one',Nat.add_mod_mod,Nat.mod_eq_of_lt h]
    omega
  rw [if_neg p,if_neg p,tile_coord]

def tileView (n m : ℕ) (r : Site m) (v : Fields (n*m)) : Fields n :=
  asSite.symm fun x => v (tileGrid n m (x,r))

omit [NeZero n] [NeZero m] in
theorem tile_view_value (r : Site m) (v : Fields (n*m)) (x : Site n) :
    tileView n m r v x = v (tileGrid n m (x,r)) := rfl

omit [NeZero n] [NeZero m] in
theorem tile_view_bound (r : Site m) (v : Fields (n*m)) : ‖tileView n m r v‖ ≤ ‖v‖ := by
  apply le_of_sq_le_sq _ (norm_nonneg _)
  rw [PiLp.norm_sq_eq_of_L2,PiLp.norm_sq_eq_of_L2,tile_sites]
  exact single_le_sum (f:=fun y => ∑ x, ‖v (tileGrid n m (x,y))‖^2)
    (fun _ _ => sum_nonneg fun _ _ => sq_nonneg _) (mem_univ r)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.tile_val
#print axioms XuGap.MagneticGrid.tile_interior
#print axioms XuGap.MagneticGrid.tile_view_value
#print axioms XuGap.MagneticGrid.tile_view_bound

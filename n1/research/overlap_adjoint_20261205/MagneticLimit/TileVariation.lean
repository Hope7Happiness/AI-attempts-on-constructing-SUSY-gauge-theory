import TileInside

/-!
# The plain counting difference between two adjacent residue classes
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

def insideCost (s : Selection) (B : ℝ) :=
  firstCost (centerLoops s) B + (cell_uniform s.ε).choose

theorem inside_pos (s : Selection) (p : 0 ≤ B) : 0 < insideCost s B :=
  add_pos_of_nonneg_of_pos (derivative_prices (centerLoops_pos s).le p).1
    (cell_uniform s.ε).choose_spec.1

theorem tile_turn (s : Selection) (h : (coord r₀ i).val+1 < m) (v : Fields (n*m)) :
    ‖tileView n m r₀ (pathField (seam (reference s.ε (n*m))) [(i,true)] v) -
      tileView n m (advance r₀ i) v‖ ≤
      (cell_uniform s.ε).choose*((n*m:ℕ):ℝ)⁻¹*‖v‖ := by
  have a := (cell_uniform s.ε).choose_spec.1
  have p := mul_nonneg a.le (mesh_range (n*m)).1
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (tile_view_bound (n:=n) (advance r₀ i) v) p)
  apply perm_bound _ _ (Equiv.refl _) p
  intro x
  have t := tile_interior x h
  have b := (cell_uniform s.ε).choose_spec.2 (n*m) (tileGrid n m (x,r₀)) i t.1
    (v (advance (tileGrid n m (x,r₀)) i))
  conv_lhs => rw [PiLp.sub_apply,tile_view_value,tile_view_value,←t.2]
  conv_rhs => rw [Equiv.refl_apply,tile_view_value,←t.2]
  exact b

theorem tile_delta (g : ColumnControl s B G) {v : Fields (n*m)} (a : v ∈ missing G)
    (h : (coord r₀ i).val+1 < m) :
    ‖tileView n m (advance r₀ i) v - tileView n m r₀ v‖ ≤
      insideCost s B*((n*m:ℕ):ℝ)⁻¹*‖v‖ := by
  obtain ⟨k,hk⟩ := control_word g a
  have b := (tile_view_bound (n:=n) r₀ _).trans
    (step_first g.late (centerLoops_pos s).le g.price (center_loops s (n*m)) hk (i,true))
  let z := pathField (seam (reference s.ε (n*m))) [(i,true)] v
  have e : tileView n m r₀ (z-v) = tileView n m r₀ z - tileView n m r₀ v := rfl
  rw [e] at b
  rw [norm_sub_rev]
  exact (norm_sub_le_norm_sub_add_norm_sub _ (tileView n m r₀ z) _).trans
    ((add_le_add ((norm_sub_rev _ _).trans_le b) (tile_turn s h v)).trans_eq
      (by unfold insideCost;ring))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.inside_pos
#print axioms XuGap.MagneticGrid.tile_turn
#print axioms XuGap.MagneticGrid.tile_delta

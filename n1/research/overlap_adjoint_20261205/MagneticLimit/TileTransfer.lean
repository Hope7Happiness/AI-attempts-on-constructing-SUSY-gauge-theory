import TileControl

/-!
# A summable distance to the smaller missing space without a width match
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

def centerLoops (s : Selection) := (patch_loops s.ε).choose

theorem centerLoops_pos (s : Selection) : 0 < centerLoops s := (patch_loops s.ε).choose_spec.1

theorem center_loops (s : Selection) (n : ℕ) [NeZero n] :
    loops (seam (reference s.ε n)) (centerLoops s*(n:ℝ)⁻¹^2) := by
  have hn : (0:ℝ)<n := by exact_mod_cast NeZero.pos n
  exact (patch_loops s.ε).choose_spec.2 n _ (own_center _ (by positivity))

def transferCost (s : Selection) (m : ℕ) [NeZero m] (C B : ℝ) :=
  C*(m:ℝ)^2+s.D*(tile_price s.ε m).choose*(m:ℝ)^2+sampleCost m (centerLoops s) B

theorem transfer_pos (s : Selection) (m : ℕ) [NeZero m] (p : 0 ≤ C) (q : 0 ≤ B) :
    0 ≤ transferCost s m C B := by
  have a := sample_pos m (centerLoops_pos s).le q
  have b := s.hD
  have t := (tile_price s.ε m).choose_spec.1
  unfold transferCost
  positivity

theorem transfer_residual (f : ColumnControl s C F) (g : ColumnControl s B G)
    {v : Fields (n*m)} (a : v ∈ missing G) :
    ‖bandDirac F (restrictGrid n m v)‖ ≤ transferCost s m C B*(n:ℝ)⁻¹^2*‖v‖ := by
  obtain ⟨k,h⟩ := control_word g a
  obtain ⟨l,y⟩ := f.graph
  have d := tile_estimate (n:=n) (m:=m) g.late (centerLoops_pos s).le g.price
    (center_loops s (n*m)) h l
  have p := (tile_price s.ε m).choose_spec
  have r := f.price
  have x := s.hD
  have b := (y (restrictGrid n m v)).trans
    (mul_le_mul_of_nonneg_left (restrict_bound v) (by positivity))
  have e := (s.words n (by have := p.1; positivity) (p.2 n) l (restrictGrid n m v)).trans
    (mul_le_mul_of_nonneg_left (restrict_bound v) (by have := p.1; positivity))
  rw [norm_sub_rev] at b e
  have j := (norm_le_norm_add_norm_sub _ _).trans (add_le_add d e)
  exact (norm_le_norm_add_norm_sub _ _).trans
    ((add_le_add j b).trans_eq (by unfold transferCost;ring))

theorem transfer_distance (f : ColumnControl s C F) (g : ColumnControl s B G)
    {v : Fields (n*m)} (a : v ∈ missing G) :
    ‖restrictGrid n m v-((missing F).orthogonalProjection (restrictGrid n m v) : Fields n)‖ ≤
    ((192/s.ε)*transferCost s m C B)*(n:ℝ)⁻¹*‖v‖ := by
  have p := s.shift.1
  have hn : (0:ℝ)<n := by exact_mod_cast NeZero.pos n
  exact (control_distance f _).trans
    ((mul_le_mul_of_nonneg_left (transfer_residual f g a) (by positivity)).trans_eq
      (by field_simp;ring))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.centerLoops_pos
#print axioms XuGap.MagneticGrid.center_loops
#print axioms XuGap.MagneticGrid.transfer_pos
#print axioms XuGap.MagneticGrid.transfer_residual
#print axioms XuGap.MagneticGrid.transfer_distance

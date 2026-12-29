import TileSmooth

/-!
# Second-order reference error under any fixed integral subdivision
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

theorem mesh_scale (n m : ℕ) [NeZero n] [NeZero m] :
    ((n*m:ℕ):ℝ)⁻¹ * (m:ℝ) = (n:ℝ)⁻¹ := by
  have hm : (m:ℝ) ≠ 0 := by exact_mod_cast NeZero.ne m
  rw [Nat.cast_mul,mul_inv, mul_assoc,inv_mul_cancel₀ hm,mul_one]

theorem mesh_mono (n m : ℕ) [NeZero n] [NeZero m] :
    ((n*m:ℕ):ℝ)⁻¹ ≤ (n:ℝ)⁻¹ := by
  have hn : (0:ℝ)<n := by exact_mod_cast NeZero.pos n
  exact inv_anti₀ hn (Nat.cast_le.mpr (Nat.le_mul_of_pos_right n (NeZero.pos m)))

theorem subdivision_cost (ε : ℝ) (m : ℕ) [NeZero m] (i : Fin 4) :
    ∃ C : ℝ, 0 < C ∧ ∀ n : ℕ, ∀ [NeZero n], ∀ x ∈ Icc (0:Vec) 1,
      ‖chainEdge ε i m (x,((n*m:ℕ):ℝ)⁻¹) - matrixEdge ε i (x,(n:ℝ)⁻¹)‖ ≤ C*(n:ℝ)⁻¹^2 := by
  obtain ⟨C,p,h⟩ := chain_taylor ε i m
  obtain ⟨B,q,t⟩ := edge_taylor ε i (Icc 0 1) isCompact_Icc (convex_Icc _ _)
  refine ⟨C+B,by positivity,?_⟩
  intro n _ x hx
  have y := h x hx _ (mesh_range (n*m))
  rw [smul_smul,mesh_scale] at y
  have a := y.trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (mesh_range (n*m)).1 (mesh_mono n m) 2) p.le)
  have b := t x hx _ (mesh_range n)
  rw [add_mul]
  have d := (norm_sub_le _ _).trans (add_le_add a b)
  rwa [sub_sub_sub_cancel_right,sub_sub_sub_cancel_right] at d

theorem subdivision_uniform (ε : ℝ) (m : ℕ) [NeZero m] :
    ∃ C : ℝ, 0 < C ∧ ∀ n : ℕ, ∀ [NeZero n], ∀ i, ∀ x ∈ Icc (0:Vec) 1,
      ‖chainEdge ε i m (x,((n*m:ℕ):ℝ)⁻¹) - matrixEdge ε i (x,(n:ℝ)⁻¹)‖ ≤ C*(n:ℝ)⁻¹^2 := by
  choose C p h using subdivision_cost ε m
  obtain ⟨B,b⟩ := (Set.finite_range C).bddAbove
  have r (i : Fin 4) : C i ≤ B := b (Set.mem_range_self i)
  exact ⟨B,(p 0).trans_le (r 0),fun n _ i x hx =>
    (h i n x hx).trans (mul_le_mul_of_nonneg_right (r i) (sq_nonneg _))⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.mesh_scale
#print axioms XuGap.MagneticGrid.mesh_mono
#print axioms XuGap.MagneticGrid.subdivision_cost
#print axioms XuGap.MagneticGrid.subdivision_uniform

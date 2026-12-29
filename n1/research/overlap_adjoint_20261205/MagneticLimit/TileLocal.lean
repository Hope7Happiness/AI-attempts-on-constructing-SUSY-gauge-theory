import TileTransfer

/-!
# A uniform trivialization bound on edges contained in the unit cell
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

theorem cell_edge (ε : ℝ) (i : Fin 4) :
    ∃ C : ℝ, 0 < C ∧ ∀ x ∈ Icc (0:Vec) 1, ∀ t ∈ Icc (0:ℝ) 1,
      ‖matrixEdge ε i (x,t)-1‖ ≤ C*t := by
  let F := matrixEdge ε i
  let s := Icc (0:Vec) 1 ×ˢ Icc (0:ℝ) 1
  have k : IsCompact s := isCompact_Icc.prod isCompact_Icc
  have c : Convex ℝ s := (convex_Icc _ _).prod (convex_Icc _ _)
  have h : ContDiff ℝ 1 F := (smooth_edge ε i).of_le (by norm_num)
  obtain ⟨C,a⟩ := k.exists_bound_of_continuousOn (h.continuous_fderiv le_rfl).continuousOn
  refine ⟨|C|+1,by positivity,?_⟩
  intro x hx t ht
  have b := c.norm_image_sub_le_of_norm_fderiv_le
    (fun y _ => (h.differentiable le_rfl) y)
    (fun y hy => (a y hy).trans (by linarith [le_abs_self C] : C ≤ |C|+1))
    (show (x,(0:ℝ)) ∈ s from ⟨hx,left_mem_Icc.mpr zero_le_one⟩)
    (show (x,t) ∈ s from ⟨hx,ht⟩)
  have d : ‖(x,t) - (x,(0:ℝ))‖ = t := by
    simp [Prod.norm_def,Real.norm_eq_abs,abs_of_nonneg ht.1,ht.1]
  simpa only [F,d,matrixEdge_zero] using b

theorem cell_uniform (ε : ℝ) :
    ∃ C : ℝ, 0 < C ∧ ∀ (n : ℕ) [NeZero n] (x : Site n) (i : Fin 4), wind x i = 0 →
      ∀ u : Fiber, ‖fiberAct (seam (reference ε n) (x,i)) u - u‖ ≤ C*(n:ℝ)⁻¹*‖u‖ := by
  choose C p h using cell_edge ε
  obtain ⟨B,b⟩ := (Set.finite_range C).bddAbove
  obtain ⟨D,q,d⟩ := uniform_color
  have k (i : Fin 4) : C i ≤ B := b (Set.mem_range_self i)
  have a := (p 0).trans_le (k 0)
  refine ⟨D*B,by positivity,?_⟩
  intro n _ x i y u
  let z := seam (reference ε n) (x,i)
  have e : ‖fundamental z - fundamental 1‖ ≤ B*(n:ℝ)⁻¹ := by
    change ‖(unitaryLink (seam (reference ε n) (x,i)):Mat) - 1‖ ≤ _
    rw [forward_link,y,rotation_zero,mul_one]
    exact (h i _ (vertex_range x) _ (mesh_range _)).trans
      (mul_le_mul_of_nonneg_right (k i) (mesh_range _).1)
  have f := d z 1 u
  rw [fiber_one] at f
  exact f.trans ((mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left e q.le)
    (norm_nonneg _)).trans_eq (by ring))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cell_edge
#print axioms XuGap.MagneticGrid.cell_uniform

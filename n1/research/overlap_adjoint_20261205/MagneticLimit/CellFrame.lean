import CellGram

/-!
# A paired frame uniformly approximating the fixed continuum lines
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
open MeasureTheory Filter Topology
open XuGap.NativeGridCells947 (Position corner gridCell unitCell unitMeasure gridCell_cover
  gridCell_corner_distance gridCell_subset unitMeasure_probability)
open XuGap.NativeGridStep947 (step step_on_cell step_memLp step_norm_sq_integral)
local instance : IsProbabilityMeasure unitMeasure := unitMeasure_probability
variable {x y : CellSpace}
open scoped ComplexConjugate
structure FrameAt (F : Op n) (x y : CellSpace) (u v : Fields n) (r : ℝ) : Prop where
  left : u ∈ missing F
  right : v ∈ missing F
  un : ‖u‖ = 1
  vn : ‖v‖ = 1
  uv : ⟪v,u⟫_ℂ = 0
  uj : ⟪v,gridJ physicalJ u⟫_ℂ = 0
  ud : ‖cellLift n u-x‖ ≤ 2*r
  vd : ‖cellLift n v-y‖ ≤ 14*r

theorem frame_control (a : x ∈ continuumSpace s) (b : y ∈ continuumSpace s)
    (p : ‖x‖ = 1) (q : ‖y‖ = 1) (e : ⟪y,x⟫_ℂ = 0) (g : ⟪y,cellPartner x⟫_ℂ = 0)
    (f : ColumnControl s C F) (t : ‖modeProjection F-limitingProjection s‖ ≤ r)
    (l : 7*r < 1) : ∃ u v : Fields n, FrameAt F x y u v r := by
  obtain ⟨u,hu,du⟩ := cell_project t a p
  obtain ⟨v,hv,dv⟩ := cell_project t b q
  obtain ⟨c,cu,dc⟩ := cell_unit p du (by linarith)
  have m := (missing F).smul_mem c hu
  have z : clearPair (c • u) v ∈ missing F :=
    (missing F).sub_mem hv ((missing F).add_mem ((missing F).smul_mem _ m)
      ((missing F).smul_mem _ (f.pair _ m)))
  obtain ⟨k,nk,dk⟩ := cell_unit q (cleared_error cu dc dv q e g) l
  obtain ⟨z₁,z₂⟩ := cleared cu v
  exact ⟨_,_,m,(missing F).smul_mem k z,cu,nk,by rw [inner_smul_left,z₁,mul_zero],
    by rw [inner_smul_left,z₂,mul_zero],dc,dk.trans_eq (by ring)⟩

theorem frame_uniform (s : Selection) :
    ∃ x ∈ continuumSpace s, ∃ y ∈ continuumSpace s,
      ‖x‖ = 1 ∧ ‖y‖ = 1 ∧ ⟪y,x⟫_ℂ = 0 ∧ ⟪y,cellPartner x⟫_ℂ = 0 ∧
      ∀ C : ℝ, ∀ n : ℕ, ∀ [NeZero n], gridRange s n →
      7 * convergencePrice s C < n → ∀ F : Op n, ColumnControl s C F →
      ∃ u v : Fields n, FrameAt F x y u v (convergencePrice s C*(n:ℝ)⁻¹) := by
  obtain ⟨x,a,y,b,p,q,e,g⟩ := continuum_lines s
  refine ⟨x,a,y,b,p,q,e,g,fun C n _ h w F f => frame_control a b p q e g f (mode_error h f) ?_⟩
  have hn : (0:ℝ)<n := by exact_mod_cast NeZero.pos n
  rw [←mul_assoc,←div_eq_mul_inv,div_lt_iff₀ hn,one_mul]
  exact w

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.frame_control
#print axioms XuGap.MagneticGrid.frame_uniform

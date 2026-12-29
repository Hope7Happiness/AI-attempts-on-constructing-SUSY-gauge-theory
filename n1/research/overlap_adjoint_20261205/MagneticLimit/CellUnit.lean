import CellStable

/-!
# A normalized projected column with a sharp elementary error bound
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
theorem cell_project (h : ‖modeProjection F-limitingProjection s‖ ≤ r)
    (a : x ∈ continuumSpace s) (p : ‖x‖ = 1) :
    ∃ u ∈ missing F, ‖cellLift n u-x‖ ≤ r := by
  have t : modeProjection F x ∈ modeSpace F := plane_image _ _
  obtain ⟨u,hu,e⟩ := t
  have b := (modeProjection F-limitingProjection s).le_opNorm x
  rw [ContinuousLinearMap.sub_apply,p,mul_one,show limitingProjection s x = x from fixed_iff.mp a] at b
  exact ⟨u,hu,by rw [show cellLift n u = modeProjection F x from e]; exact b.trans h⟩

theorem cell_unit (a : ‖x‖ = 1) (p : ‖cellLift n u-x‖ ≤ r) (b : r < 1) :
    ∃ c : ℂ, ‖c • u‖ = 1 ∧ ‖cellLift n (c • u)-x‖ ≤ 2*r := by
  have h := abs_norm_sub_norm_le (cellLift n u) x
  rw [a,(cellLift n).norm_map] at h
  have hn : 0 < ‖u‖ := by linarith only [h,p,b,neg_le_abs (‖u‖-1)]
  let v := (‖u‖:ℂ)⁻¹ • u
  have t : ‖v‖ = 1 := by
    unfold v
    rw [norm_smul,norm_inv,Complex.norm_real,Real.norm_eq_abs,
      abs_of_pos hn,inv_mul_cancel₀ hn.ne']
  have d : ‖v-u‖ ≤ r := by
    have z : (‖u‖:ℂ) • v = u := smul_inv_smul₀ (by exact_mod_cast hn.ne') _
    conv_lhs => arg 1;rhs;rw [←z]
    rw [norm_sub_rev,show (‖u‖:ℂ) • v - v = ((‖u‖:ℂ) - 1) • v by rw [sub_smul,one_smul],norm_smul,t,mul_one,←Complex.ofReal_one,
      ←Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs]
    exact h.trans p
  refine ⟨(‖u‖:ℂ)⁻¹,t,?_⟩
  refine (norm_sub_le_norm_sub_add_norm_sub (cellLift n v) (cellLift n u) x).trans ?_
  rw [←map_sub,(cellLift n).norm_map,two_mul]
  exact add_le_add d p

theorem cross_price (e : ⟪y,x⟫_ℂ = 0) (p : ‖y‖ = 1)
    (a : ‖u‖ = 1) (b : ‖cellLift n u-x‖ ≤ 2*r) (d : ‖cellLift n v-y‖ ≤ r) :
    ‖⟪u,v⟫_ℂ‖ ≤ 3*r := by
  have q : ⟪x,y⟫_ℂ = 0 := by rw [←inner_conj_symm,e,map_zero]
  rw [←(cellLift n).inner_map_map u v]
  have z := norm_sub_le_norm_sub_add_norm_sub ⟪cellLift n u,cellLift n v⟫_ℂ
    ⟪cellLift n u,y⟫_ℂ ⟪x,y⟫_ℂ
  rw [←inner_sub_right,←inner_sub_left,q,sub_zero] at z
  refine z.trans ((add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _)).trans ?_)
  rw [(cellLift n).norm_map,a,p,one_mul,mul_one]
  linarith

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cell_project
#print axioms XuGap.MagneticGrid.cell_unit
#print axioms XuGap.MagneticGrid.cross_price

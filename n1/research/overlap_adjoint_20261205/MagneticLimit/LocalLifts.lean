import LocalChoice

/-!
# Choosing one lift for both supports with strict room below a half period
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
open scoped ENNReal
variable {h k : C(UnitBox,ℝ)}
open XuGap.MagneticMixedDerivatives947 (MagCoord)
open scoped ContDiff
variable {i j : Fin 4}
theorem mesh_support (t : 2 < m) {z w : MagCoord} (p : w ∈ tsupport (meshCell m z)) :
    ∃ k, liftBox (m:ℝ)⁻¹ z w k := by
  have e : tsupport (meshCell m z) ⊆ tsupport (cellBump (m:ℝ)⁻¹ z) := by
    apply closure_mono
    intro x h
    apply prod_ne_zero_iff.mpr
    intro i hi
    have a : cellWeight m (x i - z i) ≠ 0 := prod_ne_zero_iff.mp h i hi
    exact (div_ne_zero_iff.mp a).1
  have a : (m:ℝ)⁻¹ < 1/2 := by
    rw [←one_div]
    exact one_div_lt_one_div_of_lt (by norm_num) (by exact_mod_cast t)
  exact cell_support (by positivity) a (e p)

theorem mesh_displacement {u v : ZMod m} (p : v-u ∉ forbiddenAxis m) :
    ∃ k : ℤ, 3*(m:ℝ)⁻¹ ≤ |knot v-knot u-k| ∧
      |knot v-knot u-k| ≤ 1/2-5/2*(m:ℝ)⁻¹ := by
  obtain ⟨k,h⟩ := knot_add (v-u) u
  rw [sub_add_cancel] at h
  obtain ⟨a,b,d⟩ := forbidden_out p
  have hm : 0 < (m:ℝ) := by exact_mod_cast NeZero.pos m
  have e : 3*(m:ℝ)⁻¹ ≤ knot (v-u) := by
    rw [knot,←div_eq_mul_inv]
    exact div_le_div_of_nonneg_right (by exact_mod_cast a) hm.le
  have f : knot (v-u) ≤ 1-3*(m:ℝ)⁻¹ := by
    rw [knot,div_le_iff₀ hm,sub_mul,mul_assoc,inv_mul_cancel₀ hm.ne']
    have w : ((v-u).val:ℝ)+3 ≤ m := by exact_mod_cast b
    linarith only [w]
  rcases d with d|d
  · refine ⟨-k,?_⟩
    rw [Int.cast_neg,show knot v-knot u- -(k:ℝ) = knot (v-u) by linarith,
      abs_of_nonneg (knot_cell _).1]
    refine ⟨e,?_⟩
    rw [knot,div_le_iff₀ hm,sub_mul,mul_assoc (5/2:ℝ),inv_mul_cancel₀ hm.ne']
    have w : 2*((v-u).val:ℝ)+6 ≤ m := by exact_mod_cast d
    linarith only [w]
  refine ⟨1-k,?_⟩
  rw [Int.cast_sub,Int.cast_one,show knot v-knot u-(1-(k:ℝ)) = knot (v-u)-1 by linarith,
    abs_of_neg (sub_neg.mpr (knot_cell _).2)]
  refine ⟨by linarith,?_⟩
  rw [neg_sub,sub_le_comm,knot,le_div_iff₀ hm,sub_mul,sub_mul,mul_assoc (5/2:ℝ),
    inv_mul_cancel₀ hm.ne']
  have w : (m:ℝ)+5 ≤ 2*((v-u).val:ℝ) := by exact_mod_cast d
  linarith only [w]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.mesh_support
#print axioms XuGap.MagneticGrid.mesh_displacement

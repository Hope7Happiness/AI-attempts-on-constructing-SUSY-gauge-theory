import CellUnit

/-!
# Project both columns and remove the first quaternionic line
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
def clearPair (u v : Fields n) :=
  v - (⟪u,v⟫_ℂ • u + ⟪gridJ physicalJ u,v⟫_ℂ • gridJ physicalJ u)

omit [NeZero n] in
theorem cleared (a : ‖u‖ = 1) (v : Fields n) :
    ⟪clearPair u v,u⟫_ℂ = 0 ∧ ⟪clearPair u v,gridJ physicalJ u⟫_ℂ = 0 := by
  have z : ⟪gridJ physicalJ u,u⟫_ℂ = 0 := by rw [←inner_conj_symm,j_self,map_zero]
  constructor <;> rw [←inner_conj_symm,clearPair,inner_sub_right,inner_add_right,
    inner_smul_right,inner_smul_right] <;>
    simp only [inner_self_eq_norm_sq_to_K,fieldJ_norm,a,RCLike.ofReal_one,one_pow,
      j_self,z,mul_one,mul_zero,zero_add,add_zero,sub_self,map_zero]

theorem cleared_error (a : ‖u‖ = 1) (b : ‖cellLift n u-x‖ ≤ 2*r)
    (d : ‖cellLift n v-y‖ ≤ r) (p : ‖y‖ = 1) (e : ⟪y,x⟫_ℂ = 0)
    (g : ⟪y,cellPartner x⟫_ℂ = 0) : ‖cellLift n (clearPair u v)-y‖ ≤ 7*r := by
  have t : ‖cellLift n (gridJ physicalJ u) - cellPartner x‖ ≤ 2*r := by
    rw [←partner_lift]
    exact (partner_distance _ _).trans b
  have q := cross_price e p a b d
  have w := cross_price g p ((fieldJ_norm u).trans a) t d
  refine (norm_sub_le_norm_sub_add_norm_sub _ (cellLift n v) _).trans ?_
  rw [←map_sub,(cellLift n).norm_map,clearPair,sub_right_comm,sub_self,zero_sub,norm_neg]
  have h := norm_add_le (⟪u,v⟫_ℂ • u) (⟪gridJ physicalJ u,v⟫_ℂ • gridJ physicalJ u)
  rw [norm_smul,norm_smul,fieldJ_norm,a,mul_one,mul_one] at h
  exact (add_le_add (h.trans (add_le_add q w)) d).trans_eq (by ring)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cleared
#print axioms XuGap.MagneticGrid.cleared_error

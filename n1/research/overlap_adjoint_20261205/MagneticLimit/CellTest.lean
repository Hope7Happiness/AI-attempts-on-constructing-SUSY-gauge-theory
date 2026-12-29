import CellFrame

/-!
# Continuous profile multiplication on the half-open physical cube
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
def boxClip (z : Position) : UnitBox :=
  ⟨z ⊓ 1 ⊔ 0,le_sup_right,sup_le inf_le_right zero_le_one⟩

theorem clip_continuous : Continuous boxClip :=
  (show Continuous (fun z : Position => z ⊓ 1 ⊔ 0) from
    continuous_pi fun i => ((continuous_apply i).min continuous_const).max continuous_const).subtype_mk _

theorem clip_fixes (z : UnitBox) : boxClip z = z :=
  Subtype.ext ((congrArg (· ⊔ (0:Position)) (inf_eq_left.mpr z.prop.2)).trans
    (sup_eq_left.mpr z.prop.1))

theorem clip_test (h : C(UnitBox,ℝ)) :
    MemLp (fun z => (h (boxClip z) : ℂ)) ∞ unitMeasure := by
  refine MemLp.of_bound (Complex.continuous_ofReal.comp
    (h.continuous.comp clip_continuous)).aestronglyMeasurable ‖h‖ ?_
  exact Eventually.of_forall fun z => by
    rw [Complex.norm_real]
    exact h.norm_coe_le_norm _

def cellProduct (h : C(UnitBox,ℝ)) (x : CellSpace) : CellSpace :=
  ((Lp.memLp x).smul (r:=2) (clip_test h)).toLp _

theorem product_ae (h : C(UnitBox,ℝ)) (x : CellSpace) :
    ∀ᵐ z ∂unitMeasure, cellProduct h x z = (h (boxClip z):ℂ) • x z :=
  ((Lp.memLp x).smul (r:=2) (clip_test h)).coeFn_toLp

theorem product_norm (h : C(UnitBox,ℝ)) (x : CellSpace) :
    ‖cellProduct h x‖ ≤ ‖h‖ * ‖x‖ := by
  apply Lp.norm_le_mul_norm_of_ae_le_mul
  filter_upwards [product_ae h x] with z t
  rw [t,norm_smul,Complex.norm_real]
  exact mul_le_mul_of_nonneg_right (h.norm_coe_le_norm _) (norm_nonneg _)

theorem product_change (h : C(UnitBox,ℝ)) (x y : CellSpace) :
    ‖cellProduct h x-cellProduct h y‖ ≤ ‖h‖ * ‖x-y‖ := by
  apply Lp.norm_le_mul_norm_of_ae_le_mul
  filter_upwards [Lp.coeFn_sub (cellProduct h x) (cellProduct h y),product_ae h x,
    product_ae h y,Lp.coeFn_sub x y] with z t u w a
  rw [t,a,Pi.sub_apply,Pi.sub_apply,u,w,←smul_sub,norm_smul,Complex.norm_real]
  exact mul_le_mul_of_nonneg_right (h.norm_coe_le_norm _) (norm_nonneg _)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.clip_continuous
#print axioms XuGap.MagneticGrid.clip_fixes
#print axioms XuGap.MagneticGrid.clip_test
#print axioms XuGap.MagneticGrid.product_ae
#print axioms XuGap.MagneticGrid.product_norm
#print axioms XuGap.MagneticGrid.product_change

import CellFour

/-!
# The spin partner commutes with the exact isometric embedding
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
def fiberPartner (x : Fiber) := -physicalJ x

theorem fiber_zero : fiberPartner 0 = 0 := by
  ext i j
  fin_cases j <;> simp [fiberPartner,physicalJ_apply]

theorem fiber_sub (x y : Fiber) : fiberPartner (x-y) = fiberPartner x-fiberPartner y := by
  ext i j
  fin_cases j <;> simp [fiberPartner,physicalJ_apply] <;> abel

theorem fiber_smul (x : Fiber) (c : ℂ) : fiberPartner (c • x) = star c • fiberPartner x := by
  ext i j
  fin_cases j <;> simp [fiberPartner,physicalJ_apply,mul_comm]

theorem fiber_norm (x : Fiber) : ‖fiberPartner x‖ = ‖x‖ := by
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [fiberPartner,norm_neg,←inner_self_eq_norm_sq (𝕜:=ℂ),
    ←inner_self_eq_norm_sq (𝕜:=ℂ) (x:=x),physicalJ_anti]
  simp

theorem fiber_isometry : Isometry fiberPartner := by
  apply Isometry.of_dist_eq
  intro x y
  rw [dist_eq_norm,dist_eq_norm,←fiber_sub,fiber_norm]

def cellPartner : CellSpace → CellSpace :=
  fiber_isometry.lipschitz.compLp fiber_zero

theorem partner_continuous : Continuous cellPartner :=
  fiber_isometry.lipschitz.continuous_compLp fiber_zero

theorem partner_ae (x : CellSpace) :
    ∀ᵐ y ∂unitMeasure, cellPartner x y = fiberPartner (x y) :=
  fiber_isometry.lipschitz.coeFn_compLp _ _

theorem partner_lift (v : Fields n) :
    cellPartner (cellLift n v) = cellLift n (gridJ physicalJ v) := by
  change cellPartner (cellVector v) = cellVector (gridJ physicalJ v)
  apply Lp.ext
  filter_upwards [partner_ae _,cell_partition n,cell_eval v,cell_eval (gridJ physicalJ v)]
    with y t p q r
  obtain ⟨j,hj⟩ := p
  rw [t,q j hj,r j hj,fiber_smul,gridJ_apply]
  simp [fiberPartner]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.fiber_zero
#print axioms XuGap.MagneticGrid.fiber_sub
#print axioms XuGap.MagneticGrid.fiber_smul
#print axioms XuGap.MagneticGrid.fiber_norm
#print axioms XuGap.MagneticGrid.fiber_isometry
#print axioms XuGap.MagneticGrid.partner_continuous
#print axioms XuGap.MagneticGrid.partner_ae
#print axioms XuGap.MagneticGrid.partner_lift

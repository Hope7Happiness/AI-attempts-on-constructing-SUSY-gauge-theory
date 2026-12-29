import CellPlus

/-!
# A uniform essential bound and positive chirality for the four continuum modes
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
open XuGap.ActualFiniteSU2OverlapU01 (gammaSpin)
open XuGap.NativeGridStep947 (step_sampling_error)
variable {f : Vec → Fiber}
open XuGap.ActualFiniteSU2OverlapU01 (gradingSpin)
variable {x : CellSpace}
theorem limit_grade {v : ℕ → Fiber} {w : Fiber} (a : Tendsto v atTop (𝓝 w))
    (h : ∀ k (j : Fin 3), gradingSpin.mulVec (fun i => v k j i) = fun i => v k j i) :
    ∀ j : Fin 3, gradingSpin.mulVec (fun i => w j i) = fun i => w j i := by
  intro j
  have c : Continuous (fun u : Fiber => fun i => u j i) := by fun_prop
  have d : Continuous (fun u : Fiber => gradingSpin.mulVec (fun i => u j i)) :=
    continuous_const.matrix_mulVec c
  exact tendsto_nhds_unique ((d.tendsto _).comp a)
    (((c.tendsto _).comp a).congr (fun k => (h k j).symm))

theorem continuum_point (a : x ∈ continuumSpace s) :
    ∀ᵐ z ∂unitMeasure, ‖x z‖ ≤ pointCost (centerLoops s)*(referencePrice s+1)*‖x‖ ∧
      ∀ j : Fin 3, gradingSpin.mulVec (fun i => x z j i) = fun i => x z j i := by
  obtain ⟨n,p,r⟩ := grid_start s
  haveI : NeZero n := ⟨p.ne'⟩
  have q := chain_converges r
  rw [limit_identification r] at q
  have t := projected_limit q (tendsto_const_nhds (x:=x))
  rw [show limitingProjection s x = x from fixed_iff.mp a] at t
  obtain ⟨φ,_,u⟩ := (tendstoInMeasure_of_tendsto_Lp t).exists_seq_tendsto_ae
  filter_upwards [u,ae_all_iff.mpr (fun k =>
    mode_cell_point (reference_control (grid_product r (3^(φ k)))) x)] with z b e
  exact ⟨le_of_tendsto' b.norm (fun i => (e i).1),limit_grade b (fun i => (e i).2)⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.limit_grade
#print axioms XuGap.MagneticGrid.continuum_point

import CellTerminal

/-!
# Normalized smooth test columns converge in the same physical space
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
theorem in_cube {x : Vec} (h : x ∈ unitCell) : x ∈ Set.Icc (0:Vec) 1 :=
  ⟨fun i => (Set.mem_univ_pi.mp h i).1,fun i => (Set.mem_univ_pi.mp h i).2.le⟩

theorem physical_square (h : Continuous f) : MemLp f 2 unitMeasure := by
  obtain ⟨C,a⟩ := (isCompact_Icc (a:=(0:Vec)) (b:=1)).exists_bound_of_continuousOn h.continuousOn
  refine MemLp.of_bound h.aestronglyMeasurable C ?_
  have u : ∀ᵐ x ∂unitMeasure, x ∈ unitCell := ae_restrict_mem
    (MeasurableSet.pi (Set.to_countable _) (fun _ _ => measurableSet_Ico))
  exact u.mono fun x p => a _ (in_cube p)

def physicalField (h : Continuous f) : CellSpace := (physical_square h).toLp _

theorem field_eval (h : Continuous f) : ∀ᵐ x ∂unitMeasure, physicalField h x = f x :=
  (physical_square h).coeFn_toLp

theorem lifted_sample (f : Vec → Fiber) :
    ∀ᵐ x ∂unitMeasure, cellLift n (sample n f) x = step n (fun j => f (corner n j)) x := by
  filter_upwards [cell_eval (sample n f),cell_partition n] with x t a
  obtain ⟨j,q⟩ := a
  change cellVector (sample n f) x = _
  rw [t j q,step_on_cell n (NeZero.pos n) _ _ _ q]
  change (n:ℂ)^2 • ((n:ℝ)⁻¹^2 • f (vertex j)) = f (vertex j)
  rw [←Complex.coe_smul,smul_smul,Complex.ofReal_pow,Complex.ofReal_inv,Complex.ofReal_natCast,
    ←mul_pow,mul_inv_cancel₀ (by exact_mod_cast NeZero.ne n),one_pow,one_smul]

theorem sample_price (h : ContDiff ℝ 1 f) :
    ∃ L : ℝ, 0 < L ∧ ∀ n : ℕ, ∀ [NeZero n],
      ‖cellLift n (sample n f)-physicalField h.continuous‖ ≤ L/(n:ℝ) := by
  obtain ⟨C,a⟩ := (isCompact_Icc (a:=(0:Vec)) (b:=1)).exists_bound_of_continuousOn
    (h.continuous_fderiv le_rfl).continuousOn
  let L := |C|+1
  have b : 0 < L := by unfold L; positivity
  refine ⟨L,b,?_⟩
  intro n _
  have y : ∀ x ∈ unitCell, ∀ z ∈ unitCell, ‖f x-f z‖ ≤ L*‖x-z‖ := by
    intro x u z w
    exact (convex_Icc (0:Vec) 1).norm_image_sub_le_of_norm_fderiv_le
      (fun j _ => (h.differentiable le_rfl) j)
      (fun j k => (a j k).trans (by unfold L;linarith [le_abs_self C])) (in_cube w) (in_cube u)
  rw [norm_sub_rev]
  apply le_of_sq_le_sq _ (by positivity)
  rw [←real_inner_self_eq_norm_sq,L2.inner_def]
  refine le_trans (le_of_eq ?_) (step_sampling_error n (NeZero.pos n) f
    (physical_square h.continuous) L b.le y)
  apply integral_congr_ae
  filter_upwards [Lp.coeFn_sub (physicalField h.continuous) (cellLift n (sample n f)),
    field_eval h.continuous,lifted_sample (n:=n) f] with x e u w
  rw [e,Pi.sub_apply,u,w,real_inner_self_eq_norm_sq]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.in_cube
#print axioms XuGap.MagneticGrid.physical_square
#print axioms XuGap.MagneticGrid.field_eval
#print axioms XuGap.MagneticGrid.lifted_sample
#print axioms XuGap.MagneticGrid.sample_price

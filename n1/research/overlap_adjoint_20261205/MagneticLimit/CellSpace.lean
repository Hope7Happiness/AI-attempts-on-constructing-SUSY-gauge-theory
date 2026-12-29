import TileClose

/-!
# The physical counting isometry into a common Hilbert space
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

abbrev CellSpace := Lp Fiber 2 unitMeasure

def cellValue (v : Fields n) (j : XuGap.NativeGridCells947.Site n) :=
  (n:ℂ)^2 • v ((nativeIndex n).symm j)

def cellVector (v : Fields n) : CellSpace :=
  (step_memLp n (cellValue v) 2).toLp _

theorem cell_partition (n : ℕ) [NeZero n] :
    ∀ᵐ x ∂unitMeasure, ∃ j : Site n, x ∈ gridCell n (nativeIndex n j) := by
  have p : ∀ᵐ x ∂unitMeasure, x ∈ unitCell := ae_restrict_mem
    (MeasurableSet.pi (Set.to_countable _) (fun _ _ => measurableSet_Ico))
  filter_upwards [p] with x hx
  obtain ⟨j,hj⟩ := gridCell_cover n (NeZero.pos n) x hx
  exact ⟨(nativeIndex n).symm j,by rw [Equiv.apply_symm_apply];exact hj⟩

theorem cell_eval (v : Fields n) :
    ∀ᵐ x ∂unitMeasure, ∀ j : Site n, x ∈ gridCell n (nativeIndex n j) →
      cellVector v x = (n:ℂ)^2 • v j := by
  filter_upwards [(step_memLp n (cellValue v) 2).coeFn_toLp] with x hx
  intro j h
  rw [cellVector,hx,step_on_cell n (NeZero.pos n) _ _ _ h,cellValue,Equiv.symm_apply_apply]

theorem cell_norm (v : Fields n) : ‖cellVector v‖ = ‖v‖ := by
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  have a : ‖cellVector v‖^2 = ∫ x, ‖step n (cellValue v) x‖^2 ∂unitMeasure := by
    rw [←real_inner_self_eq_norm_sq,L2.inner_def]
    apply integral_congr_ae
    filter_upwards [(step_memLp n (cellValue v) 2).coeFn_toLp] with x hx
    rw [cellVector,hx,real_inner_self_eq_norm_sq]
  rw [a,step_norm_sq_integral n (NeZero.pos n),PiLp.norm_sq_eq_of_L2,
    ←Equiv.sum_comp (nativeIndex n),Finset.mul_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [cellValue,Equiv.symm_apply_apply,norm_smul,norm_pow,Complex.norm_natCast]
  have hn : (n:ℝ) ≠ 0 := by exact_mod_cast NeZero.ne n
  field_simp
  ring

def cellLift (n : ℕ) [NeZero n] : Fields n →ₗᵢ[ℂ] CellSpace where
  toFun := cellVector
  map_add' u v := by
    apply Lp.ext
    filter_upwards [cell_partition n,cell_eval u,cell_eval v,cell_eval (u+v),
      Lp.coeFn_add (cellVector u) (cellVector v)] with x hx a b c d
    obtain ⟨j,h⟩ := hx
    rw [d,Pi.add_apply,c j h,a j h,b j h,PiLp.add_apply,smul_add]
  map_smul' c v := by
    apply Lp.ext
    filter_upwards [cell_partition n,cell_eval v,cell_eval (c • v),
      Lp.coeFn_smul c (cellVector v)] with x hx a b d
    obtain ⟨j,h⟩ := hx
    rw [RingHom.id_apply,d,Pi.smul_apply,b j h,a j h,PiLp.smul_apply,smul_comm]
  norm_map' := cell_norm

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cell_partition
#print axioms XuGap.MagneticGrid.cell_eval
#print axioms XuGap.MagneticGrid.cell_norm

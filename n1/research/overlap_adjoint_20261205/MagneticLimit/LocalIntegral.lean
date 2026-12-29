import LocalBox

/-!
# Sharp bounds for each continuum matrix coefficient on a smooth cell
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
def meshBox (t : 2 < m) (z : FlatSite m) : C(UnitBox,ℝ) :=
  ⟨fun w => meshCell m (meshPoint z) w.val,
    (mesh_regular t _).continuous.comp continuous_subtype_val⟩

theorem mesh_box_sum (t : 2 < m) : ∑ z, meshBox t z = 1 := by
  ext w
  rw [ContinuousMap.sum_apply]
  exact mesh_sum t w.val

theorem mesh_box_integrable (t : 2 < m) (z : FlatSite m) :
    Integrable (meshCell m (meshPoint z)) unitMeasure ∧
    (∫ w, meshCell m (meshPoint z) w ∂unitMeasure) ≤ (m:ℝ)⁻¹^4 := by
  have u : unitCell ⊆ Set.Icc (0:MagCoord) 1 := by
    intro w p
    have h := Set.mem_univ_pi.mp p
    exact ⟨fun i => (h i).1,fun i => (h i).2.le⟩
  have a : IntegrableOn (meshCell m (meshPoint z)) (Set.Icc (0:MagCoord) 1) :=
    (mesh_regular t _).continuous.continuousOn.integrableOn_compact isCompact_Icc
  have p : unitMeasure ≤ volume.restrict (Set.Icc (0:MagCoord) 1) :=
    Measure.restrict_mono u le_rfl
  refine ⟨a.mono_set u,(integral_mono_measure p
    (ae_of_all _ (fun w => mesh_nonneg t (meshPoint z) w)) a).trans_eq ?_⟩
  unfold meshCell
  rw [cube_integral (fun i v => cellWeight m (v-meshPoint z i))]
  simp only [cell_shift_integral,weight_integral t,prod_const,card_univ,Fintype.card_fin]

def cellCap (C : ℝ) (x : CellSpace) := ∀ᵐ z ∂unitMeasure, ‖x z‖ ≤ C

theorem cellCap.flip (p : cellCap C x) : cellCap C (cellPartner x) := by
  unfold cellCap at *
  filter_upwards [p,partner_ae x] with z a b
  rwa [b,fiber_norm]

theorem local_inner_bound {u v : Fiber} {t : ℝ} (hu : ‖u‖ ≤ C) (hv : ‖v‖ ≤ C)
    (ht : 0 ≤ t) : ‖⟪u,(t:ℂ) • v⟫_ℂ‖ ≤ C^2*t := by
  refine (norm_inner_le_norm _ _).trans ?_
  rw [norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg ht]
  exact (mul_le_mul hu (mul_le_mul_of_nonneg_left hv ht) (by positivity)
    ((norm_nonneg _).trans hu)).trans_eq (by ring)

theorem mesh_box_value (t : 2 < m) (z : FlatSite m) :
    ∀ᵐ w ∂unitMeasure, meshBox t z (boxClip w) = meshCell m (meshPoint z) w := by
  have e : ∀ᵐ w ∂unitMeasure, w ∈ unitCell := ae_restrict_mem
    (MeasurableSet.pi (Set.to_countable _) (fun _ _ => measurableSet_Ico))
  filter_upwards [e] with w o
  have r := Set.mem_univ_pi.mp o
  have u : w ∈ Set.Icc (0:MagCoord) 1 := ⟨fun i => (r i).1,fun i => (r i).2.le⟩
  change meshBox t z (boxClip w) = meshBox t z ⟨w,u⟩
  exact congrArg (meshBox t z) (clip_fixes ⟨w,u⟩)

theorem cell_product_bound {g : Position → ℝ}
    (e : ∀ᵐ w ∂unitMeasure, h (boxClip w) = g w) (nn : ∀ w, 0 ≤ g w)
    (a : cellCap C x) (b : cellCap C y) :
    ∀ᵐ w ∂unitMeasure, ‖⟪x w,cellProduct h y w⟫_ℂ‖ ≤ C^2*g w := by
  unfold cellCap at a b
  filter_upwards [a,b,e,product_ae h y] with w v d o j
  rw [j,o]
  exact local_inner_bound v d (nn w)

theorem cell_coefficient_bound {g : Position → ℝ} (a : Integrable g unitMeasure)
    (t : ∀ᵐ w ∂unitMeasure, ‖⟪x w,cellProduct h y w⟫_ℂ‖ ≤ C^2*g w) :
    ‖cellCoeff h x y‖ ≤ C^2 * ∫ w, g w ∂unitMeasure := by
  rw [cellCoeff,L2.inner_def,←integral_const_mul]
  exact norm_integral_le_of_norm_le (a.const_mul (C^2)) t

theorem mesh_box_bound (t : 2 < m) (z : FlatSite m) (_c : 0 ≤ C)
    (a : cellCap C x) (b : cellCap C y) :
    ‖cellCoeff (meshBox t z) x y‖ ≤ C^2*(m:ℝ)⁻¹^4 := by
  obtain ⟨h,q⟩ := mesh_box_integrable t z
  have e := cell_product_bound (mesh_box_value t z) (mesh_nonneg t _) a b
  exact (cell_coefficient_bound h e).trans (mul_le_mul_of_nonneg_left q (sq_nonneg _))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.mesh_box_sum
#print axioms XuGap.MagneticGrid.mesh_box_integrable
#print axioms XuGap.MagneticGrid.cellCap.flip
#print axioms XuGap.MagneticGrid.local_inner_bound
#print axioms XuGap.MagneticGrid.mesh_box_value
#print axioms XuGap.MagneticGrid.cell_product_bound
#print axioms XuGap.MagneticGrid.cell_coefficient_bound
#print axioms XuGap.MagneticGrid.mesh_box_bound

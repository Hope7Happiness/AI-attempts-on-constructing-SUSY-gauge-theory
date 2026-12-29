import CellTest

/-!
# Control by the modulus of continuity at exactly one lattice spacing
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
def resolves (n : ℕ) (h : C(UnitBox,ℝ)) (t : ℝ) :=
  ∀ z w : UnitBox, dist z w ≤ 1/(n:ℝ) → |h z-h w| ≤ t

theorem resolves_late (h : C(UnitBox,ℝ)) (p : 0 < r) :
    ∀ᶠ n : ℕ in atTop, resolves n h r := by
  obtain ⟨d,a,b⟩ := Metric.uniformContinuous_iff.mp
    (CompactSpace.uniformContinuous_of_continuous h.continuous) r p
  filter_upwards [(tendsto_one_div_atTop_nhds_zero_nat).eventually (gt_mem_nhds a)]
    with n q
  intro z w t
  rw [←Real.dist_eq]
  exact (b (t.trans_lt q)).le

omit [NeZero n] in
theorem site_corner (i : Site n) : corner n (nativeIndex n i) = unitSite i := by
  funext j
  fin_cases j <;> rfl

theorem resolved_value (p : resolves n h r) {i : Site n} {z : Position}
    (a : z ∈ gridCell n (nativeIndex n i)) : |sampleBox n h i-h (boxClip z)| ≤ r := by
  refine p (location (i,0)) _ ?_
  have t := Set.mem_univ_pi.mp (gridCell_subset n (NeZero.pos n) _ a)
  have l : z ∈ UnitBox := ⟨fun j => (t j).1,fun j => (t j).2.le⟩
  have e : boxClip z = ⟨z,l⟩ := clip_fixes ⟨z,l⟩
  rw [e,dist_comm,Subtype.dist_eq,dist_eq_norm]
  change ‖z - unitSite i‖ ≤ _
  rw [←site_corner]
  exact gridCell_corner_distance _ (NeZero.pos n) _ _ a

def scaledField (h : C(UnitBox,ℝ)) (v : Fields n) : Fields n :=
  asSite.symm fun i => (sampleBox n h i:ℂ) • v i

theorem scaled_inner (h : C(UnitBox,ℝ)) (u v : Fields n) :
    coeff (sampleBox n h) (asSite u) (asSite v) =
      ⟪cellLift n u,cellLift n (scaledField h v)⟫_ℂ := by
  rw [LinearIsometry.inner_map_map,PiLp.inner_apply]
  exact sum_congr rfl fun i _ => (inner_smul_right _ _ _).symm

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.resolves_late
#print axioms XuGap.MagneticGrid.site_corner
#print axioms XuGap.MagneticGrid.resolved_value
#print axioms XuGap.MagneticGrid.scaled_inner

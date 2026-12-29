import CellPartner

/-!
# The limiting space is invariant under the physical spin partner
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
theorem partner_distance (x y : CellSpace) :
    ‖cellPartner x-cellPartner y‖ ≤ ‖x-y‖ := by
  simpa using fiber_isometry.lipschitz.norm_compLp_sub_le fiber_zero x y

theorem mode_partner (f : ColumnControl s C F) (x : CellSpace) (u : x ∈ modeSpace F) :
    cellPartner x ∈ modeSpace F := by
  obtain ⟨v,hv,rfl⟩ := u
  exact ⟨gridJ physicalJ v,f.pair _ hv,(partner_lift v).symm⟩

theorem limit_stable (s : Selection) (x : CellSpace) (a : x ∈ continuumSpace s) :
    cellPartner x ∈ continuumSpace s := by
  obtain ⟨n,p,r⟩ := grid_start s
  haveI : NeZero n := ⟨p.ne'⟩
  have t : Tendsto (chainProjection s n) atTop (𝓝 (limitingProjection s)) :=
    (limit_identification r) ▸ chain_converges r
  have b : Continuous (fun T : CellSpace →L[ℂ] CellSpace => cellPartner (T x)) :=
    partner_continuous.comp (continuous_id.clm_apply continuous_const)
  have c : Continuous (fun T : CellSpace →L[ℂ] CellSpace => T (cellPartner (T x))) :=
    continuous_id.clm_apply b
  have e : limitingProjection s x = x := fixed_iff.mp a
  have d : limitingProjection s (cellPartner (limitingProjection s x)) =
      cellPartner (limitingProjection s x) := by
    apply tendsto_nhds_unique ((c.tendsto _).comp t)
    refine ((b.tendsto _).comp t).congr fun j => ?_
    exact ((plane_fixes _).mpr (mode_partner (reference_control (grid_product r (3^j)))
      _ (plane_image _ _))).symm
  rw [e] at d
  exact fixed_iff.mpr d

theorem continuum_lines (s : Selection) :
    ∃ x ∈ continuumSpace s, ∃ y ∈ continuumSpace s,
      ‖x‖ = 1 ∧ ‖y‖ = 1 ∧ ⟪y,x⟫_ℂ = 0 ∧ ⟪y,cellPartner x⟫_ℂ = 0 := by
  classical
  let S := continuumSpace s
  obtain ⟨x,hx,ex⟩ := unit_in S (by rw [show finrank ℂ S = 4 from (continuum_four s).2]; decide)
  let R : Submodule ℂ CellSpace := Submodule.span ℂ {x,cellPartner x}
  have l : R ≤ S := by
    refine Submodule.span_le.mpr ?_
    intro z hz
    simp only [Set.mem_insert_iff,Set.mem_singleton_iff] at hz
    rcases hz with rfl | rfl
    · exact hx
    exact limit_stable s _ hx
  have a : finrank ℂ R ≤ 2 := by
    refine (finrank_span_le_card (R:=ℂ) ({x,cellPartner x} : Set CellSpace)).trans ?_
    rw [Set.toFinset_insert, Set.toFinset_singleton]
    exact (Finset.card_insert_le _ _).trans (by simp)
  have r := finrank_add_inf_finrank_orthogonal l
  rw [show finrank ℂ S = 4 from (continuum_four s).2] at r
  obtain ⟨y,hy,ey⟩ := unit_in (Rᗮ ⊓ S) (by omega)
  have d := (R.mem_orthogonal' y).mp hy.1
  exact ⟨x,hx,y,hy.2,ex,ey,d _ (Submodule.subset_span (by simp)),
    d _ (Submodule.subset_span (by simp))⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.partner_distance
#print axioms XuGap.MagneticGrid.mode_partner
#print axioms XuGap.MagneticGrid.limit_stable
#print axioms XuGap.MagneticGrid.continuum_lines

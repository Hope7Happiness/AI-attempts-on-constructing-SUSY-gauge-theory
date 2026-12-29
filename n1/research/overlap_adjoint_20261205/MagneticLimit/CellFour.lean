import CellRank

/-!
# Four continuum modes and the orthogonal projection onto them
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
theorem mode_chain (s : Selection) :
    ∃ T : ℕ → Submodule ℂ CellSpace, ∃ _f : ∀ j, FiniteDimensional ℂ (T j),
    (∀ j, finrank ℂ (T j) = 4) ∧
    Tendsto (fun j => planeProj (T j)) atTop (𝓝 (limitingProjection s)) := by
  obtain ⟨n,p,r⟩ := grid_start s
  haveI : NeZero n := ⟨p.ne'⟩
  refine ⟨fun j => modeSpace (referenceOccupied s (n*3^j)),fun j => inferInstance,
    fun j => mode_rank (reference_control (grid_product r (3^j))),?_⟩
  rw [←limit_identification r]
  exact chain_converges r

theorem limit_fixed (s : Selection) (x : CellSpace) :
    limitingProjection s (limitingProjection s x) = limitingProjection s x := by
  obtain ⟨P,f,_,a⟩ := mode_chain s
  letI : ∀ j, FiniteDimensional ℂ (P j) := f
  have t : Continuous (fun T : CellSpace →L[ℂ] CellSpace => T x) :=
    continuous_id.clm_apply continuous_const
  have u : Continuous (fun T : CellSpace →L[ℂ] CellSpace => T (T x)) :=
    continuous_id.clm_apply t
  apply tendsto_nhds_unique ((u.tendsto _).comp a)
  refine ((t.tendsto _).comp a).congr fun j => ?_
  exact ((plane_fixes (P j)).mpr (plane_image _ _)).symm

theorem limit_inner (s : Selection) (x y : CellSpace) :
    ⟪limitingProjection s x,y⟫_ℂ = ⟪x,limitingProjection s y⟫_ℂ := by
  obtain ⟨P,f,_,a⟩ := mode_chain s
  letI : ∀ j, FiniteDimensional ℂ (P j) := f
  have t (u : CellSpace) : Continuous (fun T : CellSpace →L[ℂ] CellSpace => T u) :=
    continuous_id.clm_apply continuous_const
  have b : Continuous (fun T : CellSpace →L[ℂ] CellSpace => ⟪T x,y⟫_ℂ) :=
    (t x).inner continuous_const
  have c : Continuous (fun T : CellSpace →L[ℂ] CellSpace => ⟪x,T y⟫_ℂ) :=
    continuous_const.inner (t y)
  apply tendsto_nhds_unique ((b.tendsto _).comp a)
  exact ((c.tendsto _).comp a).congr fun j => (plane_inner (P:=P j)).symm

def continuumSpace (s : Selection) := fixedSpace (limitingProjection s)

theorem continuum_four (s : Selection) :
    FiniteDimensional ℂ (continuumSpace s) ∧ finrank ℂ (continuumSpace s) = 4 := by
  obtain ⟨P,f,r,a⟩ := mode_chain s
  letI : ∀ j, FiniteDimensional ℂ (P j) := f
  obtain ⟨j,b⟩ := (a.eventually (Metric.ball_mem_nhds _ zero_lt_one)).exists
  rw [dist_eq_norm] at b
  obtain ⟨e,t⟩ := fixed_rank (P j) (limit_fixed s) b
  exact ⟨e,t.trans (r j)⟩

instance continuum_finite (s : Selection) : FiniteDimensional ℂ (continuumSpace s) :=
  (continuum_four s).1

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.mode_chain
#print axioms XuGap.MagneticGrid.limit_fixed
#print axioms XuGap.MagneticGrid.limit_inner
#print axioms XuGap.MagneticGrid.continuum_four

import CellTerminal
import WideMeasure

/-!
# Column estimates on the original widening link balls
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
open Matrix
open XuGap.ActualMagneticGraphBound XuGap.ActualMagneticGraphClosure
variable {d : Band A B} {β : ℝ}
open XuGap.MagneticFock947
open XuGap.ActualNativePhysicalSignMatrix (FullIndex)
variable {p : PatchChoice} {W : ℝ}
open XuGap.MagneticMixedDerivatives947 (MagCoord)
variable {ρ : ℝ} {M : ℕ}
theorem ball_control (g : wideTime s B n K) (d : Band A B)
    (q : A ∈ patch (reference s.ε n) ((n:ℝ)⁻¹^4)) :
    ColumnControl s |2*B+s.D| d.F ∧
    (∀ u ∈ (physicalPlus n)ᗮ, s.ε/(96*n)*‖u‖ ≤ ‖u - onFields d.F u‖) := by
  have hn : (1:ℝ) ≤ n := by exact_mod_cast NeZero.one_le
  have e := s.shift.1
  have hd : 0 < s.ε/(96*(n:ℝ)) := by positivity
  have hd' : s.ε/(96*(n:ℝ)) ≤ 1 :=
    (div_le_iff₀ (by positivity)).mpr (by linarith only [hn,s.shift.2.1])
  have proj := (band_graph d).1
  obtain ⟨rank,_,lift⟩ := wide_estimates s g d q
  have b (w) (hw : w ∈ (physicalPlus n)ᗮ) :
      s.ε/(96*(n:ℝ)) * ‖w‖ ≤ ‖(occupied d.F)ᗮ.orthogonalProjection w‖ := by
    rw [occupied_complement_norm d.F proj]
    exact lift w hw
  have four := four_missing _ _ hd hd' b rank
  have f : s.ε/(192*n) ≤ s.ε/(96*n) := by gcongr; norm_num
  have z : ∀ u ∈ (missing d.F)ᗮ ⊓ physicalPlus n, s.ε/(192*n)*‖u‖ ≤ ‖onFields d.F u‖ := by
    intro u hu
    rw [←proj,← show s.ε/(96*(n:ℝ))/2 = s.ε/(192*n) by ring]
    exact reduced_lower _ _ hd hd' b u hu
  have hc : 0 < s.ε/(192*n) := by positivity
  have w := full_floor proj hc.le z
    (fun y hy => (mul_le_mul_of_nonneg_right f (norm_nonneg y)).trans (lift y hy))
  exact ⟨⟨size_eight g.1,abs_nonneg _,⟨d.width,band_moved d s.hD.le s.words q⟩,
    exact_kernel proj hc w,four,fun _ hu => graph_partner d hu,w⟩,lift⟩

omit [NeZero n] in
theorem rate_split (s : Selection) (C ρ : ℝ) (n : ℕ) (p : 0 ≤ C) (r : 0 ≤ ρ) :
    readRate s (meshCost C ρ n) =
    readRate s (fineCost*uniform_color.choose*C) + (1536/s.ε)*meshSlope*ρ*n := by
  have a := fine_nonneg
  have b := uniform_color.choose_spec.1
  have h := slope_positive
  have t := s.hD
  rw [mesh_split,readRate,readRate,abs_of_nonneg (by positivity),
    abs_of_nonneg (by positivity)]
  unfold convergencePrice compareCost transferCost
  ring

theorem ball_rate (s : Selection) (C ρ : ℝ) (p : 0 ≤ C) (r : 0 ≤ ρ) :
    readRate s (meshCost C ρ n)*(n:ℝ)⁻¹ =
    readRate s (fineCost*uniform_color.choose*C)*(n:ℝ)⁻¹ + (1536/s.ε)*meshSlope*ρ := by
  rw [rate_split s _ _ _ p r,add_mul,mul_assoc ((1536/s.ε)*meshSlope*ρ),
    mul_inv_cancel₀ (by exact_mod_cast NeZero.ne n),mul_one]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.ball_control
#print axioms XuGap.MagneticGrid.rate_split
#print axioms XuGap.MagneticGrid.ball_rate

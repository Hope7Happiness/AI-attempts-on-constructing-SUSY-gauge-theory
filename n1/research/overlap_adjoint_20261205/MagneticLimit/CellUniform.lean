import CellChoice

/-!
# One delay for all admissible periods, widths, configurations and frames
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
theorem pair_delay (B C : ℝ) (p : 0 < ε) :
    ∃ r : ℝ, 0 < r ∧ ∀ᶠ n : ℕ in atTop,
      pairError r C (14*(B*(n:ℝ)⁻¹)) < ε := by
  have w : Continuous (fun t : ℝ => pairError t C 0) := by unfold pairError; fun_prop
  have l : Tendsto (fun j : ℕ => pairError (1/(j:ℝ)) C 0) atTop (𝓝 0) := by
    have u := (w.tendsto 0).comp tendsto_one_div_atTop_nhds_zero_nat
    simpa only [Function.comp_def,show pairError 0 C 0 = 0 by unfold pairError;ring] using u
  obtain ⟨i,a,b⟩ := ((l.eventually (gt_mem_nhds p)).and (eventually_gt_atTop 0)).exists
  refine ⟨1/(i:ℝ),by positivity,?_⟩
  have c : Continuous (fun t : ℝ => pairError (1/(i:ℝ)) C (14*(B*t))) := by
    unfold pairError
    fun_prop
  have u := (c.tendsto 0).comp
    (tendsto_natCast_atTop_atTop (R:=ℝ)).inv_tendsto_atTop
  simp only [Function.comp_def,mul_zero] at u
  exact u.eventually (gt_mem_nhds a)

theorem uniform_reading (a : FixedLines s x y) (B : ℝ) (h k : C(UnitBox,ℝ))
    (p : 0 < ε) : ∀ᶠ n : ℕ in atTop, ∀ [NeZero n],
    ∀ K, ready s B n K → ∀ A ∈ patch (reference s.ε n) ((n:ℝ)⁻¹^4),
    ∀ d : Band A B, ∀ u v, PairedRead d.F u v →
    ‖modeRead h k u v-continuumPair h k x y‖ < ε := by
  obtain ⟨r,w,e⟩ := pair_delay (readRate s B) (max ‖h‖ ‖k‖) p
  filter_upwards [e,resolves_late h w,resolves_late k w,eventually_ge_atTop (referenceStart s),
    (tendsto_natCast_atTop_atTop (R:=ℝ)).eventually (eventually_gt_atTop (7*readRate s B))]
    with n r' ph pk t₀ t₁
  intro _ K g A q d u v f
  exact (arbitrary_error a g q f t₀ t₁ ph pk (le_max_left _ _) (le_max_right _ _)).trans_lt r'

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.pair_delay
#print axioms XuGap.MagneticGrid.uniform_reading

import CellSample

/-!
# The physical covariant Dirac test and its exact first moment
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
def continuumDirac (ε : ℝ) (f : Vec → Fiber) (x : Vec) : Fiber :=
  asSite.symm fun j => physicalSlash j (fun i => covariant ε f i x)

def gammaTest (i : Fin 4) : Spin →L[ℝ] Spin :=
  ((asSite.symm.toLinearMap.comp ((gammaSpin i).mulVecLin.comp
    asSite.toLinearMap)).toContinuousLinearMap).restrictScalars ℝ

theorem dirac_smooth (ε : ℝ) (h : ContDiff ℝ 2 f) :
    ContDiff ℝ 1 (continuumDirac ε f) := by
  let k (x : Vec) (j : Fin 3) := physicalSlash j (fun i => covariant ε f i x)
  have t : ContDiff ℝ 1 k := by
    apply contDiff_pi.mpr
    intro j
    unfold k physicalSlash
    apply ContDiff.sum
    intro i _
    have b : ContDiff ℝ 1 (fun x => covariant ε f i x j) :=
      ((PiLp.proj (𝕜:=ℂ) 2 (fun _ : Fin 3 => Spin) j).restrictScalars ℝ).contDiff.comp
        (smooth_covariant ε h i)
    exact (gammaTest i).contDiff.comp b
  exact insertSpins.contDiff.comp t

theorem slash_sample (ε : ℝ) (f : Vec → Fiber) (n : ℕ) :
    slash (fun i x => (n:ℝ)⁻¹^2 • covariant ε f i (vertex x)) = sample n (continuumDirac ε f) := by
  apply PiLp.ext
  intro x
  apply PiLp.ext
  intro j
  change physicalSlash j (fun i => (n:ℝ)⁻¹^2 • covariant ε f i (vertex x)) =
    (n:ℝ)⁻¹^2 • physicalSlash j (fun i => covariant ε f i (vertex x))
  simp only [physicalSlash,PiLp.smul_apply,←Complex.coe_smul,map_smul,Matrix.mulVec_smul,
    ←Finset.smul_sum]

theorem dirac_word (ε : ℝ) (h : ContDiff ℝ 2 f) (a : periodicColor f) :
    ∃ L : ℝ, 0 < L ∧ ∀ n : ℕ, ∀ [NeZero n], ∀ k,
      ‖word k (seam (reference ε n)) (asSite (sample n f)) -
        (((n:ℂ)⁻¹/2) • sample n (continuumDirac ε f))‖ ≤ L*(n:ℝ)⁻¹^2 := by
  obtain ⟨C,p,q⟩ := sampled_forward ε h a
  let b := Real.sqrt 3 * 2*C*secondMoment
  refine ⟨|b|+1,by positivity,?_⟩
  intro n _ k
  have t := word_total (rescale_bonds (q n) (sq_nonneg (n:ℝ)⁻¹)) (by positivity) k
  simp only [Function.comp_apply,slash_sample,Complex.ofReal_inv,Complex.ofReal_natCast] at t
  have hb : b ≤ |b|+1 := by linarith [le_abs_self b]
  exact t.trans ((show Real.sqrt 3 * 2 * ((n:ℝ)⁻¹^2*C) * secondMoment = b*(n:ℝ)⁻¹^2 by
    unfold b; ring).trans_le (mul_le_mul_of_nonneg_right hb (sq_nonneg _)))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.dirac_smooth
#print axioms XuGap.MagneticGrid.slash_sample
#print axioms XuGap.MagneticGrid.dirac_word

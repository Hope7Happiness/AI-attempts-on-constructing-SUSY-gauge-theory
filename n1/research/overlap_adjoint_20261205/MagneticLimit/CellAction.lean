import CellSlash

/-!
# Strong consistency of twice the inverse mesh times the original Dirac operator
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
theorem test_column_bound (h : ContDiff ℝ 1 f) :
    ∃ b : ℝ, 0 < b ∧ ∀ n : ℕ, ∀ [NeZero n], ‖sample n f‖ ≤ b := by
  obtain ⟨L,p,t⟩ := sample_price h
  refine ⟨L+‖physicalField h.continuous‖,by positivity,fun n _ => ?_⟩
  have l := (t n).trans (div_le_self p.le (show (1:ℝ) ≤ n by exact_mod_cast NeZero.one_le))
  have e := (norm_sub_norm_le _ _).trans l
  rw [(cellLift n).norm_map] at e
  linarith only [e]

def scaledDirac (F : Op n) (f : Vec → Fiber) :=
  ((2:ℂ)*n) • bandDirac F (sample n f)

theorem test_action (s : Selection) (C : ℝ) (h : ContDiff ℝ 2 f) (a : periodicColor f) :
    ∃ L : ℝ, 0 < L ∧ ∀ n : ℕ, ∀ [NeZero n], ∀ F : Op n, ColumnControl s C F →
      ‖scaledDirac F f - sample n (continuumDirac s.ε f)‖ ≤ L/(n:ℝ) := by
  obtain ⟨M,p,t⟩ := test_column_bound (h.of_le (by norm_num))
  obtain ⟨R,b,q⟩ := dirac_word s.ε h a
  refine ⟨2*(|C| * M + R),by positivity,?_⟩
  intro n _ F w
  obtain ⟨k,z⟩ := w.graph
  have y := norm_sub_le_norm_sub_add_norm_sub (bandDirac F (sample n f))
    (word k (seam (reference s.ε n)) (asSite (sample n f)))
    (((n:ℂ)⁻¹/2) • sample n (continuumDirac s.ε f))
  have c := y.trans (add_le_add (z (sample n f)) (q n k))
  have hn : (0:ℝ)<n := by exact_mod_cast NeZero.pos n
  have hz : (n:ℂ) ≠ 0 := by exact_mod_cast NeZero.ne n
  have e : (2:ℂ)*n*((n:ℂ)⁻¹/2) = 1 := by field_simp; ring
  let v := sample n (continuumDirac s.ε f)
  have u : scaledDirac F f - v =
      ((2:ℂ)*n) • (bandDirac F (sample n f) - ((n:ℂ)⁻¹/2) • v) := by
    rw [smul_sub,smul_smul,e,one_smul,scaledDirac]
  rw [u,norm_smul,norm_mul,Complex.norm_natCast,Complex.norm_ofNat]
  have k₀ := w.price
  rw [abs_of_nonneg k₀]
  exact (mul_le_mul_of_nonneg_left (c.trans
    (add_le_add (mul_le_mul_of_nonneg_left (t n) (by positivity)) le_rfl))
    (by positivity : 0 ≤ 2*(n:ℝ))).trans_eq (by field_simp;ring)

theorem strong_action (s : Selection) (C : ℝ) (h : ContDiff ℝ 2 f) (a : periodicColor f) :
    ∃ L : ℝ, 0 < L ∧ ∀ n : ℕ, ∀ [NeZero n], ∀ F : Op n, ColumnControl s C F →
      ‖cellLift n (scaledDirac F f) - physicalField (dirac_smooth s.ε h).continuous‖ ≤ L/(n:ℝ) := by
  obtain ⟨R,p,r⟩ := test_action s C h a
  obtain ⟨T,b,t⟩ := sample_price (dirac_smooth s.ε h)
  refine ⟨R+T,by positivity,?_⟩
  intro n _ F u
  refine (norm_sub_le_norm_sub_add_norm_sub _
    (cellLift n (sample n (continuumDirac s.ε f))) _).trans ?_
  rw [←map_sub,(cellLift n).norm_map,add_div]
  exact add_le_add (r _ F u) (t n)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.test_column_bound
#print axioms XuGap.MagneticGrid.test_action
#print axioms XuGap.MagneticGrid.strong_action

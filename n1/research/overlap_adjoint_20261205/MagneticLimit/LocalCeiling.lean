import LocalIntegral

/-!
# The six terms cost at most six times the square of the local bound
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
def referenceCap (s : Selection) := pointCost (centerLoops s)*(referencePrice s+1)

theorem reference_cap_finite (s : Selection) : 0 < referenceCap s :=
  mul_pos (pointCost_pos (centerLoops_pos s).le) (add_pos_of_nonneg_of_pos (abs_nonneg _) zero_lt_one)

theorem local_cap (a : x ∈ continuumSpace s) (p : ‖x‖ = 1) : cellCap (referenceCap s) x := by
  unfold cellCap
  filter_upwards [continuum_point a] with z h
  rw [referenceCap]
  simpa only [p,mul_one] using h.1

theorem six_ceiling {a b c d e f : ℂ} {M : ℝ}
    (p : ‖a‖ ≤ M) (q : ‖b‖ ≤ M) (r : ‖c‖ ≤ M)
    (s : ‖d‖ ≤ M) (h : ‖e‖ ≤ M) (l : ‖f‖ ≤ M) :
    (a+b-(c+d)+(e+f)).re ≤ 6*M := by
  have t := six_changes (u:=0) (v:=0) (w:=0) (x:=0) (y:=0) (z:=0)
    (by simpa only [sub_zero] using p : ‖a-0‖ ≤ M)
    (by simpa only [sub_zero] using q : ‖b-0‖ ≤ M)
    (by simpa only [sub_zero] using r : ‖c-0‖ ≤ M)
    (by simpa only [sub_zero] using s : ‖d-0‖ ≤ M)
    (by simpa only [sub_zero] using h : ‖e-0‖ ≤ M)
    (by simpa only [sub_zero] using l : ‖f-0‖ ≤ M)
  exact (Complex.re_le_norm _).trans (by simpa using t)

theorem local_ceiling (t : 2 < m) (a : FixedLines s x y) (u v : FlatSite m) :
    (continuumPair (meshBox t u) (meshBox t v) x y).re ≤
      6*(referenceCap s)^4*(m:ℝ)⁻¹^8 := by
  let R := referenceCap s ^ 2 * (m:ℝ)⁻¹^4
  have b := local_cap a.left a.un
  have c := local_cap a.right a.vn
  have e {p q : CellSpace} (z : FlatSite m)
      (u₁ : cellCap (referenceCap s) p) (u₂ : cellCap (referenceCap s) q) :
      ‖cellCoeff (meshBox t z) p q‖ ≤ R :=
    mesh_box_bound t z (reference_cap_finite s).le u₁ u₂
  have d {w l : ℂ} (p : ‖w‖ ≤ R) (q : ‖l‖ ≤ R) : ‖w*l‖ ≤ R*R :=
    (norm_mul w l).le.trans (mul_le_mul p q (norm_nonneg _) ((norm_nonneg _).trans p))
  rw [show 6*referenceCap s^4*(m:ℝ)⁻¹^8 = 6*(R*R) by dsimp [R];ring,continuumPair]
  have g {w : ℂ} (t₀ : ‖w‖ ≤ R) : ‖-w‖ ≤ R := (norm_neg w).trans_le t₀
  exact six_ceiling
    (d (e u b b) (e v c c))
    (d (e v b b) (e u c c))
    (d (g (e u b c.flip)) (e v b.flip c))
    (d (g (e v b c.flip)) (e u b.flip c))
    (d (e u b c) (g (e v b.flip c.flip)))
    (d (e v b c) (g (e u b.flip c.flip)))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.reference_cap_finite
#print axioms XuGap.MagneticGrid.local_cap
#print axioms XuGap.MagneticGrid.six_ceiling
#print axioms XuGap.MagneticGrid.local_ceiling

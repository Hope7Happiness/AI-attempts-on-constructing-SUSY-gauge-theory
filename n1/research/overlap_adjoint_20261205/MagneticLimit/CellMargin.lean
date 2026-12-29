import CellReferenceRead

/-!
# A nonzero separated continuum reading independent of the limiting frame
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
theorem continuum_independent {x' y' : CellSpace}
    (a : FixedLines s x y) (a' : FixedLines s x' y') (h k : C(UnitBox,ℝ)) :
    continuumPair h k x y = continuumPair h k x' y' := by
  obtain ⟨i,p⟩ := power_frequency s
  by_contra d
  have z := norm_pos_iff.mpr (sub_ne_zero.mpr d)
  let B := fineCost*centerLoops s
  obtain ⟨N,e⟩ := eventually_atTop.1 ((uniform_reading a B h k (half_pos z)).and
    (uniform_reading a' B h k (half_pos z)))
  obtain ⟨n,t,u,w,g⟩ := cofinal_ready p N
  haveI : NeZero n := ⟨t.ne'⟩
  have hn : 0 < (n:ℝ) := by exact_mod_cast t
  have q := own_center (reference s.ε n) (by positivity : 0 < (n:ℝ)⁻¹^4)
  obtain ⟨v,l,f,_⟩ := reference_margin w g
  have b := (e n u).1 _ g _ q _ v l f
  have c := (e n u).2 _ g _ q _ v l f
  have r := norm_sub_le_norm_sub_add_norm_sub (continuumPair h k x y)
    (modeRead h k v l) (continuumPair h k x' y')
  rw [norm_sub_rev (continuumPair h k x y) (modeRead h k v l)] at r
  linarith only [b,c,r]

theorem continuum_margin (a : FixedLines s x y) (p : s.J ≤ K) :
    let z := continuumPair (probeBox K 0) (probeBox K Real.pi) x y
    1/32 ≤ z.re ∧ z.im = 0 := by
  let z := continuumPair (probeBox K 0) (probeBox K Real.pi) x y
  have real_witness (ε : ℝ) (v : 0 < ε) : ∃ b : ℝ, 1/32 ≤ b ∧ ‖(b:ℂ)-z‖ < ε := by
    obtain ⟨N,e⟩ := eventually_atTop.1 (uniform_reading a (fineCost*centerLoops s)
      (probeBox K 0) (probeBox K Real.pi) v)
    obtain ⟨n,t,u,w,g⟩ := cofinal_ready p N
    haveI : NeZero n := ⟨t.ne'⟩
    have hn : 0 < (n:ℝ) := by exact_mod_cast t
    have q := own_center (reference s.ε n) (by positivity : 0 < (n:ℝ)⁻¹^4)
    obtain ⟨v,l,f,b,b₀,b₁⟩ := reference_margin w g
    exact ⟨b,b₁,b₀ ▸ e n u K g _ q _ v l f⟩
  change 1/32 ≤ z.re ∧ z.im = 0
  constructor
  · by_contra! h
    obtain ⟨b,l,t⟩ := real_witness _ (sub_pos.mpr h)
    have k := (Complex.re_le_norm _).trans_lt t
    rw [Complex.sub_re,Complex.ofReal_re] at k
    linarith
  by_contra h
  obtain ⟨b,_,t⟩ := real_witness _ (abs_pos.mpr h)
  have k := (Complex.abs_im_le_norm _).trans_lt t
  rw [Complex.sub_im,Complex.ofReal_im,zero_sub,abs_neg] at k
  exact lt_irrefl _ k

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.continuum_independent
#print axioms XuGap.MagneticGrid.continuum_margin

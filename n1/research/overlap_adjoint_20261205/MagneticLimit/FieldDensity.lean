import FieldClock
import PairExact

/-!
# The original unmodified two-source coefficient on the entire short-profile patch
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
open XuGap.ActualFiniteSU2OverlapU01 (linkMeasure)
variable {S : MagneticScales} {b : Micro S}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
def twoFloor (p : PatchChoice) (n : ℕ) (c ε : ℝ) :=
  c^2 * ((2*complementCost p.D p.s)⁻¹^(6*n^4-4) * (ε/2))

theorem two_floor_pos (p : PatchChoice) (n : ℕ) {c : ℝ} (a : 0 < c) (t : 0 < ε) :
    0 < twoFloor p n c ε := by
  have h := complementCost_pos p.p.le p.s
  unfold twoFloor
  positivity

theorem shrink_loss {v z : ℂ} (b : ε < z.re) (q : ‖v-z‖ < ε/2) : ε/2 < v.re := by
  have p := (Complex.abs_re_le_norm _).trans_lt q
  rw [Complex.sub_re,abs_lt] at p
  linarith only [b,p.1]

theorem ball_source (m₀ : 0 < M) (f : FixedLines p.s x y)
    (a : 0 < ε) (l : ε < (continuumPair h k x y).re)
    (t : fineAccurate p h k (ε/2) M n)
    (q : A ∈ patch (reference p.s.ε n) ((M:ℝ)⁻¹/(n:ℝ)))
    (e : twistedGauge β A ≠ 0) (c : ℝ) :
    twoFloor p n c ε ≤
      (barePair (plusKet n) (fineKet A) (sampleBox n h) (sampleBox n k) c).re := by
  have r : 0 ≤ (M:ℝ)⁻¹ := by positivity
  have wide := t.1.2.2.2
  let d := centeredFine e (chart_positive p.s).le r (reference_chart p.s n) q
  obtain ⟨_,_,_,⟨u,v,b⟩,o⟩ := centered_read f r e q wide t.2
  have h₀ := (shrink_loss l (o u v b)).le
  have b' : PairedRead d.F u v := by
    rw [show d.F = fineOccupied (seam A) 1 from
      centered_projection e (chart_positive p.s).le r (reference_chart p.s n) q]
    exact b
  have hn : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
  have y₀ := own_center (reference p.s.ε n) (by positivity : 0 < (n:ℝ)⁻¹^4)
  obtain ⟨size,j,_,pt⟩ := wide_measure wide p.p.le (p.loops n _ y₀) d y₀
  obtain ⟨w,Z,⟨ord⟩⟩ := reading_exists d j (fine_transport A)
  obtain ⟨T⟩ := slope_exists j
  obtain ⟨_,u₀,eu⟩ := plus_choice n
  obtain ⟨_,v₀,ev⟩ := fine_choice A
  rw [reading_size d Z] at size
  have h₈ := size_eight wide.1
  have nz := injective_det Z j
  have b₄ : 16 ≤ n^4 := Nat.pow_le_pow_left (show 2 ≤ n by omega) 4
  have bd := point_det ord nz (complementCost_pos p.p.le p.s) pt (by omega)
  have st := exact_pair ord (show d.C₀ = 0 from rfl) T u₀ v₀ size nz b'.left b'.right
    b'.un b'.vn b'.uv b'.uj (sampleBox n h) (sampleBox n k) c
  rw [eu,ev,st,reading_sign Z ord,←Complex.ofReal_pow,Complex.re_ofReal_mul,
    Complex.re_ofReal_mul,twoFloor,show 6*n^4-4 = w by omega]
  exact mul_le_mul_of_nonneg_left
    (mul_le_mul bd h₀ (half_pos a).le (norm_nonneg _)) (sq_nonneg c)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.two_floor_pos
#print axioms XuGap.MagneticGrid.shrink_loss
#print axioms XuGap.MagneticGrid.ball_source

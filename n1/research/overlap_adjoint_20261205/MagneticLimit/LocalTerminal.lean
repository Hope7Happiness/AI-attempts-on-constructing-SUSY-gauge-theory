import LocalChart

/-!
# A fixed smooth same-chart pair and a stable lower bound at every terminal width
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
theorem chart_order (s : Selection) (N : ℕ) :
    ∃ m : ℕ, N ≤ m ∧ 2 < m ∧ 288*referenceCap s^4 < (m:ℝ) := by
  obtain ⟨m,h⟩ := exists_nat_gt (288*referenceCap s^4)
  exact ⟨m+N+3,by omega,by omega,h.trans_le (Nat.cast_le.mpr (by omega))⟩

theorem stable_real {u v : ℂ} {t : ℝ} (p : t < v.re)
    (q : ‖u-v‖ < t/4) (e : ℂ) (b : ‖e‖ ≤ t/4) : t/2 < (u+e).re := by
  have h := (Complex.abs_re_le_norm _).trans_lt q
  have r := (Complex.abs_re_le_norm _).trans b
  rw [Complex.sub_re,abs_lt] at h
  rw [abs_le] at r
  rw [Complex.add_re]
  linarith only [p,h.1,r.1]

theorem short_read (p : PatchChoice) (N : ℕ) :
    ∃ m : ℕ, ∃ _inst : NeZero m, ∃ t : 2 < m, N ≤ m ∧
    ∃ (i j : FlatSite m) (x y : CellSpace), FixedLines p.s x y ∧
      commonBox (meshCell m (meshPoint i)) (meshCell m (meshPoint j)) ∧
      tsupport (meshCell m (meshPoint i)) ×ˢ tsupport (meshCell m (meshPoint j)) ⊆ offPeriods ∧
      (m:ℝ)⁻¹^8 < (continuumPair (meshBox t i) (meshBox t j) x y).re ∧
      ∀ C r : ℝ, ∃ L : ℕ, ∀ k l : ℕ, L ≤ l → ∀ n : ℕ, ∀ [NeZero n], n = 32*3^k*3^l →
      ∀ A ∈ patch (reference p.s.ε n) ((n:ℝ)⁻¹^4), ∀ w : ℕ, ∀ z : ConnectedRows n C r,
      let F := terminalGraph w A (z.read A)
      Witness p.s p.c w (3^p.j) A (z.read A) F ∧
      (∃ u v, PairedRead F u v) ∧
      ∀ u v, PairedRead F u v → ∀ e : ℂ, ‖e‖ ≤ (m:ℝ)⁻¹^8/4 →
        (m:ℝ)⁻¹^8/2 < (modeRead (meshBox t i) (meshBox t j) u v + e).re := by
  obtain ⟨x,y,a,_,g⟩ := actual_read p
  obtain ⟨m,b,t,h⟩ := chart_order p.s N
  haveI : NeZero m := ⟨by omega⟩
  obtain ⟨i,j,q,r⟩ := fixed_cells t a h
  refine ⟨m,inferInstance,t,b,i,j,x,y,a,common_mesh t q,apart_mesh t q,r,?_⟩
  intro C R
  obtain ⟨L,u⟩ := g C R (meshBox t i) (meshBox t j) ((m:ℝ)⁻¹^8/4) (by positivity)
  refine ⟨L,?_⟩
  intro k l late n _ size A mem w z
  obtain ⟨W,_,d⟩ := u k l late n size A mem w z
  obtain ⟨v₁,h₁,v₂,h₂,a₁,a₂,e,f,_⟩ := W.pair
  exact ⟨W,⟨v₁,v₂,h₁,h₂,a₁,a₂,e,f⟩,fun _ _ b => stable_real r (d _ _ b)⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.chart_order
#print axioms XuGap.MagneticGrid.stable_real
#print axioms XuGap.MagneticGrid.short_read

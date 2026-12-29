import CellMargin

/-!
# Convergence and finite control for the actual terminal graph on every original side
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
theorem side_delay (N : ℕ) : ∃ l₀ : ℕ, ∀ i l : ℕ, l₀ ≤ l → N ≤ 32*3^i*3^l := by
  obtain ⟨l₀,m⟩ := pow_unbounded_of_one_lt N (by decide : 1<(3:ℕ))
  exact ⟨l₀,fun i l a => m.le.trans ((Nat.pow_le_pow_right (by decide) a).trans
    (Nat.le_mul_of_pos_left _ (by positivity)))⟩

theorem terminal_read (a : FixedLines p.s x y) (W C : ℝ) (h k : C(UnitBox,ℝ))
    (e : 0 < ε) :
    ∃ L : ℕ, ∀ i l : ℕ, L ≤ l → ∀ n : ℕ, ∀ [NeZero n], n = 32*3^i*3^l →
    p.late W C n ∧
    ∀ A ∈ patch (reference p.s.ε n) ((n:ℝ)⁻¹^4), ∀ j : ℕ,
    ∀ M : Matrix (FullIndex n) (FullIndex n) ℂ, Stationary M W →
    let F := terminalGraph j A M
    Witness p.s p.c j (3^p.j) A M F ∧
    ‖modeProjection F-limitingProjection p.s‖ ≤ readRate p.s (totalPrice p.D W)*(n:ℝ)⁻¹ ∧
    ∀ u v, PairedRead F u v → ‖modeRead h k u v-continuumPair h k x y‖ < ε := by
  obtain ⟨N,t⟩ := eventually_atTop.1 (uniform_reading a (totalPrice p.D W) h k e)
  obtain ⟨L,g⟩ := extra_delay p W C
  obtain ⟨H,m⟩ := side_delay (max N (referenceStart p.s))
  refine ⟨max L H,?_⟩
  intro i l b n _ side
  have r : p.late W C n := side.symm ▸ g i l (by omega)
  have w : max N (referenceStart p.s) ≤ n := side.symm ▸ m i l (by omega)
  obtain ⟨j,y₀⟩ := r.1.2.1
  have z : gridRange p.s n := ⟨by omega,j,3^p.j,y₀,p.probes⟩
  refine ⟨r,?_⟩
  intro A q j M b
  refine ⟨chosen_graph r q j b,?_⟩
  let d := sampledBand j p.p.le (p.loops _ A q) r.2.1 b
  rw [terminal_graph j p.p.le (p.loops _ A q) r.2.1 b]
  exact ⟨mode_error z (control_band p.s r.1 d q),t n (by omega) _ r.1 A q d⟩

theorem actual_read (p : PatchChoice) :
    ∃ x y, FixedLines p.s x y ∧
    1/32 ≤ (continuumPair (probeBox (3^p.j) 0) (probeBox (3^p.j) Real.pi) x y).re ∧
    ∀ (C r : ℝ) (h k : C(UnitBox,ℝ)) (ε : ℝ), 0 < ε →
      ∃ L : ℕ, ∀ i l : ℕ, L ≤ l → ∀ n : ℕ, ∀ [NeZero n], n = 32*3^i*3^l →
      ∀ A ∈ patch (reference p.s.ε n) ((n:ℝ)⁻¹^4), ∀ j : ℕ, ∀ z : ConnectedRows n C r,
      let F := terminalGraph j A (z.read A)
      Witness p.s p.c j (3^p.j) A (z.read A) F ∧
      ‖modeProjection F-limitingProjection p.s‖ ≤
        readRate p.s (totalPrice p.D (connectedPrice p.s C r))*(n:ℝ)⁻¹ ∧
      ∀ u v, PairedRead F u v → ‖modeRead h k u v-continuumPair h k x y‖ < ε := by
  obtain ⟨x,y,a⟩ := lines_exist p.s
  refine ⟨x,y,a,(continuum_margin a p.probes).1,?_⟩
  intro C r h k ε e
  obtain ⟨L,t⟩ := terminal_read (p:=p) a (connectedPrice p.s C r) (chartPrice p.s) h k e
  refine ⟨L,?_⟩
  intro i l b n _ side A q j z
  obtain ⟨u,v⟩ := t i l b n side
  exact v A q j _ (connectedStationary z q u.2.2)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.side_delay
#print axioms XuGap.MagneticGrid.terminal_read
#print axioms XuGap.MagneticGrid.actual_read

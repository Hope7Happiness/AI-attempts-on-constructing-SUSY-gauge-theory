import FieldIntegral
import PositivePatch

/-!
# A single short chart for the original integrals and all admitted terminal graphs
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
open scoped ContDiff

theorem short_pair (p : PatchChoice) (N : ℕ) :
    ∃ m : ℕ, ∃ _inst : NeZero m, ∃ t : 2 < m, N ≤ m ∧
    ∃ (i j : FlatSite m) (x y : CellSpace),
    let f := meshCell m (meshPoint i)
    let g := meshCell m (meshPoint j)
    FixedLines p.s x y ∧ commonBox f g ∧ tsupport f ×ˢ tsupport g ⊆ offPeriods ∧
    ContDiff ℝ ∞ f ∧ ContDiff ℝ ∞ g ∧ isPeriodic f ∧ isPeriodic g ∧
    (∀ z, 0 ≤ f z ∧ f z ≤ 1) ∧ (∀ z, 0 ≤ g z ∧ g z ≤ 1) ∧
    (∀ S : MagneticScales, 0 < cellVolume S m ∧
      profileMass S f = cellVolume S m ∧ profileMass S g = cellVolume S m) ∧
    (m:ℝ)⁻¹^8 < (continuumPair (meshBox t i) (meshBox t j) x y).re ∧
    (∃ M : ℕ, 0 < M ∧ ∃ J : ℕ, ∀ S : MagneticScales, ∀ Y : Boxes S, ∀ l q : ℕ, J ≤ q →
      let b := Y.fixed l q
      0 < (pfVacuum b).re ∧ (pfVacuum b).im = 0 ∧
      0 < localFloor b p M ((m:ℝ)⁻¹^8) ∧
      localFloor b p M ((m:ℝ)⁻¹^8) ≤ (normalizedMass b f g).re ∧ (normalizedMass b f g).im = 0) ∧
    (∀ C r B R : ℝ, 0 < R →
      ∀ᶠ z : ℝ in atTop, ∀ l : ℕ, ((32*3^l:ℕ):ℝ) ≤ B*blockRadius z →
        ∀ S : MagneticScales, S.x = z → S.n = 32*3^l*3^(periodIndex z l) → S.c ≤ p.c →
        ∃ d : Admitted p S C r R,
          0 < S.volume ∧
          S.volume ≤ (linkMeasure S.n).real (patch (center d.terminal) ((S.n:ℝ)⁻¹^4)) ∧
          ∀ A ∈ patch (center d.terminal) ((S.n:ℝ)⁻¹^4), good d.terminal A ∧
          ∀ w : ℕ, ∀ Z : ConnectedRows S.n C r, let F := terminalGraph w A (Z.read A)
          Witness p.s S.c w (3^p.j) A (Z.read A) F ∧
          (∃ u v, PairedRead F u v) ∧
          ∀ u v, PairedRead F u v → ∀ e : ℂ, ‖e‖ ≤ (m:ℝ)⁻¹^8/4 →
            (m:ℝ)⁻¹^8/2 < (modeRead (meshBox t i) (meshBox t j) u v + e).re) := by
  obtain ⟨m,μ,t,b,i,j,x,y,a,o,q,u,g⟩ := short_read p N
  letI : NeZero m := μ
  refine ⟨m,μ,t,b,i,j,x,y,a,o,q,mesh_regular t _,mesh_regular t _,mesh_periodic _ _,
    mesh_periodic _ _,cell_range t i,cell_range t j,?_,u,?_,?_⟩
  · intro S
    have w := S.period_pos
    exact ⟨by unfold cellVolume; positivity,mesh_mass t S _,mesh_mass t S _⟩
  · obtain ⟨M,m₁,L,d⟩ := boxes_onset p (meshBox t i) (meshBox t j)
      (by positivity : 0 < (m:ℝ)⁻¹^8/2)
    exact ⟨M,m₁,L,fun S Y l j h₀ => original_ball _ (fixed_even Y l j) m₁ a t
      _ _ (by positivity) u (d S Y l j h₀)⟩
  intro C r B R w
  obtain ⟨L,d⟩ := g C r
  filter_upwards [admitted_eventually p C r B w,period_delay B L] with z late₀ late₁
  intro l h₀ S sz sn sc
  obtain ⟨D,_⟩ := late₀ l h₀ S sz sn sc
  refine ⟨D,S.volume_pos,haar_volume _ _ D.terminal.chart,?_⟩
  intro A hA
  refine ⟨terminal_admission D.terminal hA,?_⟩
  intro w Z
  have hD := d l (periodIndex z l) (late₁ l h₀).le S.n sn A hA w Z
  exact ⟨(admitted_witness D hA w Z).2,hD.2⟩

theorem reference_and_limit :
    ∃ p : PatchChoice, FiniteDimensional ℂ (continuumSpace p.s) ∧
      finrank ℂ (continuumSpace p.s) = 4 ∧
      (∀ x ∈ continuumSpace p.s, ∀ f : Vec → Fiber, ∀ h : ContDiff ℝ 2 f,
        periodicColor f → ⟪x,physicalField (dirac_smooth p.s.ε h).continuous⟫_ℂ = 0) ∧
      (∀ f : Vec → Fiber, ∀ h : ContDiff ℝ 2 f, periodicColor f →
        physicalField h.continuous ∈ (continuumSpace p.s)ᗮ →
        p.s.ε/96 * ‖physicalField h.continuous‖ ≤
          ‖physicalField (dirac_smooth p.s.ε h).continuous‖) := by
  obtain ⟨p⟩ := patch_choice
  exact ⟨p,(continuum_four p.s).1,(continuum_four p.s).2,fun _ a _ b c => weak_kernel a b c,
    fun _ a b c => continuum_complement p.s a b c⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.short_pair
#print axioms XuGap.MagneticGrid.reference_and_limit

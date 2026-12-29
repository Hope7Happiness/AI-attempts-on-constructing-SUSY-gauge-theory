import PairSelection

/-!
# Conditional law of the pair in the order of the two physical limits
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
open MeasureTheory Filter Topology
open XuGap.ActualFiniteSU2OverlapU01 (SU2 Mat2 fundamental traceReal collar cutoffBump gaugeHaar
  linkMeasure plaquetteWeight)
open XuGap.ActualU1GaugeAdmissionU01 (fund_mul fund_inv fund_unitaryL fund_norm_one fundamental_chord_sq)
open XuGap.NativePTransitions947 (Mat)
open TopologicalSpace
open scoped CompactlySupported
variable {n : ℕ} [NeZero n] {β C : ℝ} {A : Config n}
open XuGap.ActualFiniteSU2OverlapU01 (Link)
variable {M : ℕ} {ρ : ℝ} {U : Config n}
variable {S : MagneticScales} {b : Micro S} {p : PatchChoice}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
local instance (n : ℕ) : IsProbabilityMeasure (linkMeasure n) := by unfold linkMeasure; infer_instance
open XuGap.MagneticMixedDerivatives947 (MagCoord)
variable {f g : MagCoord → ℝ} {K : ℕ}
variable {Y : Boxes S} {l : ℕ → ℕ} (L : SectorLimits Y l)

def SectorLimits.stage (L : SectorLimits Y l) (t : ℕ × ℕ) :=
  Y.fixed (l (L.ψ t.1)) (L.φ t.2)

theorem sector_geometry (s : StrictMono l) :
    Tendsto (fun t => (L.stage t).spacing) inOrder (𝓝 0) ∧
    Tendsto (fun t : ℕ × ℕ => (3:ℝ)^(l (L.ψ t.1))) inOrder atTop := by
  refine ⟨through_order (fun i => (common_cutoff Y (l (L.ψ i))).1.comp L.fine.tendsto_atTop)
    tendsto_const_nhds,?_⟩
  have h := (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 3)).comp
      (s.tendsto_atTop.comp L.large.tendsto_atTop)
  exact fun _ a => Filter.mem_curry_iff.mpr ((h.eventually a).mono fun _ b =>
    Eventually.of_forall fun _ => b)

theorem sector_admitted :
    ∀ᶠ t in inOrder, 0 < (L.stage t).vac.integral ∧ 0 < fourIntegral (L.stage t) ∧
      0 < (pairStage (L.stage t)).1 ∧ (pairStage (L.stage t)).1 < 1 ∧
      Even (L.stage t).side := by
  obtain ⟨J,p⟩ := on_stages Y
  refine Filter.eventually_curry_iff.mpr (Eventually.of_forall fun i => ?_)
  filter_upwards [L.fine.tendsto_atTop.eventually (eventually_ge_atTop J)] with j e
  obtain ⟨x,y,z,q,_⟩ := p (l (L.ψ i)) (L.φ j) e
  exact ⟨x,y,z,q,fixed_even Y _ _⟩

theorem sector_limits : Tendsto (fun t => pairStage (L.stage t)) inOrder (𝓝 L.out) :=
  through_order (fun i => (L.inner (L.ψ i)).2) L.outer.2

def SectorLimits.law (L : SectorLimits Y l) := pairMeasure L.outer.1.2.1

theorem sector_probability : IsProbabilityMeasure L.law :=
  pair_probability L.outer.1.2.1 L.outer.1.2.2

theorem sector_limit_test (h : C(PairBox,ℝ)) :
    Tendsto (fun t => (sectorLaw (L.stage t)).val h) inOrder (𝓝 (∫ x, h x ∂L.law)) := by
  rw [SectorLimits.law,pair_representation]
  have e := (continuous_snd.tendsto L.out).comp (sector_limits L)
  exact ((pair_evaluation h).tendsto L.out.2).comp e

theorem joint_limit_test (h : C(PairBox,ℝ)) :
    Tendsto (fun t => (jointLaw (L.stage t)).val h) inOrder
      (𝓝 (L.out.1 * ∫ x, h x ∂L.law)) := by
  simp_rw [joint_division _ h]
  have e := (continuous_fst.tendsto L.out).comp (sector_limits L)
  exact e.mul (sector_limit_test L h)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.sector_geometry
#print axioms XuGap.MagneticGrid.sector_admitted
#print axioms XuGap.MagneticGrid.sector_limits
#print axioms XuGap.MagneticGrid.sector_probability
#print axioms XuGap.MagneticGrid.sector_limit_test
#print axioms XuGap.MagneticGrid.joint_limit_test

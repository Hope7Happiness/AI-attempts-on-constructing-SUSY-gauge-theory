import PairCoordinates

/-!
# Characterizing the separated reading by the sector weight and a first Fourier variance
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
open Metric
open scoped ContDiff
variable {x y : MagCoord}

theorem variance_criterion (h : C(UnitBox,ℝ)) :
    (0 < ∫ x, differenceSq h x ∂L.law) ↔
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ t in inOrder, c ≤ meanVariance (L.stage t) h := by
  have v := sector_limit_test L (differenceSq h)
  constructor
  · intro p
    obtain ⟨r,a,b⟩ := exists_between p
    refine ⟨r/4,by positivity,?_⟩
    filter_upwards [v.eventually (lt_mem_nhds b)] with t e
    exact (div_le_iff₀' (by norm_num : (0:ℝ)<4)).mpr
      ((le_of_lt e).trans (mean_spread_bounds (L.stage t) h).2)
  rintro ⟨c,a,b⟩
  apply (mul_pos (by norm_num : (0:ℝ)<2) a).trans_le
  exact ge_of_tendsto v (b.mono fun t e =>
    (mul_le_mul_of_nonneg_left e (by norm_num : (0:ℝ)≤2)).trans (mean_spread_bounds _ _).1)

theorem one_mode_criterion :
    0 < L.law distinctSites ↔
    ∃ (i : Fin 4) (s : Bool) (c : ℝ), 0 < c ∧
      ∀ᶠ t in inOrder, c ≤ meanVariance (L.stage t) (circleMode i s) := by
  letI := sector_probability L
  simp only [spread_detects,variance_criterion]

theorem lower_criterion (u : L.out.1 < 1) :
    0 < L.out.1 ↔ ∃ r : ℝ, 0 < r ∧
      ∀ᶠ t in inOrder, r ≤ (normalizedMass (L.stage t) 1 1).re := by
  have t := total_limit L u
  constructor
  · intro p
    obtain ⟨r,a,b⟩ := exists_between (div_pos p (sub_pos.mpr u))
    exact ⟨r,a,(t.eventually (lt_mem_nhds b)).mono fun _ v => le_of_lt v⟩
  rintro ⟨r,p,q⟩
  have h := p.trans_le (ge_of_tendsto t q)
  rwa [lt_div_iff₀ (sub_pos.mpr u),zero_mul] at h

theorem separated_criterion :
    ((∃ R : ℝ, ∀ᶠ t in inOrder, (normalizedMass (L.stage t) 1 1).re ≤ R) ∧
      ∃ (f g : MagCoord → ℝ), ContDiff ℝ ∞ f ∧ ContDiff ℝ ∞ g ∧
        isPeriodic f ∧ isPeriodic g ∧ (∀ x, 0 ≤ f x) ∧ (∀ x, 0 ≤ g x) ∧
        tsupport f ×ˢ tsupport g ⊆ offPeriods ∧ detects L f g) ↔
    (∃ R : ℝ, ∀ᶠ t in inOrder, (normalizedMass (L.stage t) 1 1).re ≤ R) ∧
    (∃ r : ℝ, 0 < r ∧ ∀ᶠ t in inOrder, r ≤ (normalizedMass (L.stage t) 1 1).re) ∧
    ∃ (i : Fin 4) (s : Bool) (c : ℝ), 0 < c ∧
      ∀ᶠ t in inOrder, c ≤ meanVariance (L.stage t) (circleMode i s) := by
  rw [←total_criterion L]
  apply and_congr_right
  intro u
  rw [←smooth_criterion L u,←lower_criterion L u,←one_mode_criterion L]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.variance_criterion
#print axioms XuGap.MagneticGrid.one_mode_criterion
#print axioms XuGap.MagneticGrid.lower_criterion
#print axioms XuGap.MagneticGrid.separated_criterion

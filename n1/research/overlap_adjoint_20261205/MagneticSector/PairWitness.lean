import PairSupport

/-!
# Necessary and sufficient conditions for a positive separated magnetic continuum limit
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

def detects (L : SectorLimits Y l) (f g : MagCoord → ℝ) : Prop :=
  ∃ r : ℝ, 0 < r ∧ Tendsto (fun t => normalizedMass (L.stage t) f g) inOrder (𝓝 (r:ℂ))

theorem positive_separated (u : L.out.1 < 1) (v : 0 < L.out.1)
    (a : 0 < L.law distinctSites) (q : 0 < ρ) :
    ∃ (x y : MagCoord) (δ : ℝ), 0 < δ ∧ δ < ρ ∧ δ < 1/2 ∧
      tsupport (cellBump δ x) ×ˢ tsupport (cellBump δ y) ⊆ offPeriods ∧
      detects L (cellBump δ x) (cellBump δ y) := by
  letI := sector_probability L
  obtain ⟨x,y,δ,h,e,j,s,p⟩ := pair_detection a q
  exact ⟨x,y,δ,h,e,j,s,_,div_pos (mul_pos v p) (sub_pos.mpr u),
    all_pair_limits L u (cell_smooth δ x).continuous (cell_smooth δ y).continuous⟩

theorem positive_requires (u : L.out.1 < 1)
    (a : Continuous f) (b : Continuous g) (p : ∀ x, 0 ≤ f x) (q : ∀ x, 0 ≤ g x)
    (h : tsupport f ×ˢ tsupport g ⊆ offPeriods) (v : detects L f g) :
    0 < L.out.1 ∧ 0 < L.law distinctSites := by
  obtain ⟨r,r₀,t⟩ := v
  have e := Complex.ofReal_injective (tendsto_nhds_unique t (all_pair_limits L u a b))
  rw [e,lt_div_iff₀ (sub_pos.mpr u),zero_mul] at r₀
  letI := sector_probability L
  have k := pos_of_mul_pos_right r₀ L.outer.1.1.1
  exact ⟨pos_of_mul_pos_left r₀ k.le,positive_site_mass a b p q h k⟩

theorem smooth_criterion (u : L.out.1 < 1) :
    0 < L.out.1 ∧ 0 < L.law distinctSites ↔
    ∃ (f g : MagCoord → ℝ), ContDiff ℝ ∞ f ∧ ContDiff ℝ ∞ g ∧
      isPeriodic f ∧ isPeriodic g ∧ (∀ x, 0 ≤ f x) ∧ (∀ x, 0 ≤ g x) ∧
      tsupport f ×ˢ tsupport g ⊆ offPeriods ∧ detects L f g := by
  constructor
  · intro h
    obtain ⟨x,y,δ,_,_,_,t,v⟩ := positive_separated L u h.1 h.2 (by norm_num : (0:ℝ)<1)
    exact ⟨_,_,cell_smooth δ x,cell_smooth δ y,cell_periodic _ _,cell_periodic _ _,
      cell_weight _ _,cell_weight _ _,t,v⟩
  rintro ⟨f,g,a,b,_,_,p,q,t,v⟩
  exact positive_requires L u a.continuous b.continuous p q t v

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.positive_separated
#print axioms XuGap.MagneticGrid.positive_requires
#print axioms XuGap.MagneticGrid.smooth_criterion

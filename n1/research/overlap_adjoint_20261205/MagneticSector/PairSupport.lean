import PairOpen

/-!
# A positive separated smear is equivalent to positive mass off the periodic diagonal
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

theorem positive_neighbor {μ : Measure PairBox} (p : 0 < μ distinctSites) :
    ∃ x ∈ distinctSites, ∀ s : Set PairBox, IsOpen s → x ∈ s → 0 < μ s := by
  by_contra! h
  choose U a b c using fun x : distinctSites => h x.val x.property
  obtain ⟨T,r,j⟩ := TopologicalSpace.isOpen_iUnion_countable U a
  have k : distinctSites ⊆ ⋃ x ∈ T, U x := by
    rw [j]
    exact fun x hx => Set.mem_iUnion.mpr ⟨⟨x,hx⟩,b _⟩
  have v : μ (⋃ x ∈ T, U x) = 0 :=
    (measure_biUnion_null_iff r).mpr fun x _ => nonpos_iff_eq_zero.mp (c x)
  exact p.ne' (measure_mono_null k v)

def pairedBump (x y : MagCoord) (δ : ℝ) :=
  pairedTest (cell_smooth δ x).continuous (cell_smooth δ y).continuous

theorem bump_positive (x y : MagCoord) (δ : ℝ) : 0 ≤ pairedBump x y δ :=
  fun _ => mul_nonneg (cell_weight _ _ _) (cell_weight _ _ _)

theorem pair_detection {μ : Measure PairBox} [IsFiniteMeasure μ] (p : 0 < μ distinctSites)
    (q : 0 < ρ) :
    ∃ (x y : MagCoord) (δ : ℝ), 0 < δ ∧ δ < ρ ∧ δ < 1/2 ∧
      tsupport (cellBump δ x) ×ˢ tsupport (cellBump δ y) ⊆ offPeriods ∧
      0 < ∫ z, pairedBump x y δ z ∂μ := by
  obtain ⟨z,b,h⟩ := positive_neighbor p
  obtain ⟨δ,r,s,t,u⟩ := distinct_bumps b q
  let f := pairedBump z.1.val z.2.val δ
  refine ⟨_,_,δ,r,s,t,u,?_⟩
  apply (integral_pos_iff_support_of_nonneg (f:=f)
    (bump_positive _ _ _) (f.continuous.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _))).mpr
  refine h _ (isOpen_ne_fun f.continuous continuous_const) ?_
  exact (mul_pos (cell_center r t z.1.val) (cell_center r t z.2.val)).ne'

theorem positive_site_mass {μ : Measure PairBox} [IsFiniteMeasure μ]
    (a : Continuous f) (b : Continuous g) (p : ∀ x, 0 ≤ f x) (q : ∀ x, 0 ≤ g x)
    (h : tsupport f ×ˢ tsupport g ⊆ offPeriods)
    (v : 0 < ∫ z, pairedTest a b z ∂μ) : 0 < μ distinctSites := by
  have r := (integral_pos_iff_support_of_nonneg (f:=pairedTest a b) (fun x =>
    mul_nonneg (p _) (q _)) ((pairedTest a b).continuous.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _))).mp v
  apply r.trans_le
  apply measure_mono
  intro x hx
  change f x.1.val * g x.2.val ≠ 0 at hx
  exact h ⟨subset_tsupport _ (left_ne_zero_of_mul hx),subset_tsupport _ (right_ne_zero_of_mul hx)⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.positive_neighbor
#print axioms XuGap.MagneticGrid.bump_positive
#print axioms XuGap.MagneticGrid.pair_detection
#print axioms XuGap.MagneticGrid.positive_site_mass

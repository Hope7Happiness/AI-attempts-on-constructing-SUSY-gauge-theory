import ScatterLimits

/-!
# A positive limiting share detects two smooth bumps away from every periodic diagonal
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
variable {h : C(UnitBox,ℝ)} {r : ℝ}
variable {Y : Boxes S} {l : ℕ → ℕ}
variable {I : Type*} {w : I → C(UnitBox,ℝ)} {a : ∀ i, 0 ≤ w i}
variable (L : CutLimits Y l a) (i : I) (m : ℕ)

def awayTest (r : ℝ) : C(PairBox,ℝ) :=
  ⟨fun z => min 1 (pairDistance z / r),
   continuous_const.min (distance_continuous.div_const r)⟩

theorem away_nonnegative (p : 0 < r) : 0 ≤ awayTest r :=
  fun z => le_min zero_le_one (div_nonneg (show 0 ≤ pairDistance z from dist_nonneg) p.le)

theorem away_support (p : 0 < r) :
    Function.support (awayTest r) ⊆ distinctSites := by
  intro z e
  have u : 0 < awayTest r z := lt_of_le_of_ne (away_nonnegative p z) (Ne.symm e)
  apply (distance_positive z).mp
  simpa only [zero_mul] using (lt_div_iff₀ p).mp (u.trans_le (min_le_right 1 (pairDistance z / r)))

theorem cut_away (b : Micro S) (a : 0 ≤ h) (p : 0 < r) :
    (cutLaw b a r).val (awayTest r) = (cutLaw b a r).val 1 := by
  rw [cut_law_eval,cut_law_eval,cut_read_eval,cut_read_eval]
  apply congrArg (fun t : ℝ => b.mass^2 / b.vac.integral * t / (1+outsideMass b h r))
  refine sum_congr rfl fun k _ => sum_congr rfl fun j _ => ?_
  by_cases q : r < pairDistance (location k,location j)
  · have v : awayTest r (location k,location j) = 1 :=
      min_eq_left ((one_le_div₀ p).mpr q.le)
    simp only [v,ContinuousMap.one_apply]
  simp only [sliceWindow,sliceValue,if_neg q,zero_mul]

theorem cut_positive_sites (q : 0 < cutShare L i m) :
    0 < L.measure i m distinctSites := by
  have p := cut_radius_pos m
  have e : 0 < ∫ z, awayTest (cutRadius m) z ∂L.measure i m := by
    rw [CutLimits.measure,pair_representation]
    apply q.trans_eq
    exact (tendsto_nhds_unique_of_eventuallyEq (limit_cut_test L i m (awayTest (cutRadius m)))
      (limit_cut_test L i m 1) (Eventually.of_forall fun t => cut_away _ (a i) p)).symm
  letI : IsFiniteMeasure (L.measure i m) := pair_finite (cut_law_end L i m)
  have v := (integral_pos_iff_support_of_nonneg (μ:=L.measure i m)
    (f:=awayTest (cutRadius m)) (away_nonnegative p)
    ((awayTest (cutRadius m)).continuous.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _))).mp e
  exact v.trans_le (measure_mono (away_support p))

theorem cut_bumps (q : 0 < cutShare L i m) (p : 0 < ρ) :
    ∃ (x y : MagCoord) (δ : ℝ), 0 < δ ∧ δ < ρ ∧ δ < 1/2 ∧
      tsupport (cellBump δ x) ×ˢ tsupport (cellBump δ y) ⊆ offPeriods ∧
      0 < (L.ends i m).val (pairedBump x y δ) := by
  letI : IsFiniteMeasure (L.measure i m) := pair_finite (cut_law_end L i m)
  obtain ⟨x,y,δ,u,v,c,e,z⟩ := pair_detection (cut_positive_sites L i m q) p
  exact ⟨x,y,δ,u,v,c,e,z.trans_eq (pair_representation (cut_law_end L i m) _)⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.away_nonnegative
#print axioms XuGap.MagneticGrid.away_support
#print axioms XuGap.MagneticGrid.cut_away
#print axioms XuGap.MagneticGrid.cut_positive_sites
#print axioms XuGap.MagneticGrid.cut_bumps

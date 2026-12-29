import PairLimits

/-!
# Exact alternatives for the original vacuum denominator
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

theorem pair_share_limit :
    Tendsto (fun t => (jointLaw (L.stage t)).val 1) inOrder (𝓝 L.out.1) :=
  (continuous_fst.tendsto L.out).comp (sector_limits L)

theorem all_pair_limits (u : L.out.1 < 1) (a : Continuous f) (d : Continuous g) :
    Tendsto (fun t => normalizedMass (L.stage t) f g) inOrder
      (𝓝 (((L.out.1 * ∫ x, pairedTest a d x ∂L.law) / (1-L.out.1) : ℝ):ℂ)) := by
  have h := (joint_limit_test L (pairedTest a d)).div
    (tendsto_const_nhds.sub (pair_share_limit L)) (sub_pos.mpr u).ne'
  apply (Complex.continuous_ofReal.continuousAt.tendsto.comp h).congr'
  filter_upwards [sector_admitted L] with t v
  exact (mass_joint v.2.2.2.2 v.1 a d).symm

theorem total_limit (u : L.out.1 < 1) :
    Tendsto (fun t => (normalizedMass (L.stage t) 1 1).re)
      inOrder (𝓝 (L.out.1/(1-L.out.1))) := by
  apply ((pair_share_limit L).div (tendsto_const_nhds.sub (pair_share_limit L))
    (sub_pos.mpr u).ne').congr'
  filter_upwards [sector_admitted L] with t v
  exact (constant_joint v.2.2.2.2 v.1).symm

theorem total_diverges (u : L.out.1 = 1) :
    Tendsto (fun t => (normalizedMass (L.stage t) 1 1).re) inOrder atTop := by
  have h := pair_share_limit L
  rw [u] at h
  refine tendsto_atTop.2 fun r => ?_
  have a := (tendsto_const_nhds (x:=r)).mul ((tendsto_const_nhds (x:=(1:ℝ))).sub h)
  have b := a.eventually_lt h (by simp)
  filter_upwards [sector_admitted L,b] with t y q
  rw [constant_joint y.2.2.2.2 y.1]
  exact (le_div_iff₀ (sub_pos.mpr y.2.2.2.1)).mpr q.le

theorem total_criterion :
    L.out.1 < 1 ↔ ∃ R : ℝ, ∀ᶠ t in inOrder, (normalizedMass (L.stage t) 1 1).re ≤ R := by
  refine ⟨fun e => ⟨_,((total_limit L e).eventually
    (gt_mem_nhds (lt_add_one _))).mono fun _ a => le_of_lt a⟩,?_⟩
  rintro ⟨R,p⟩
  refine lt_of_le_of_ne L.outer.1.1.2 fun h => ?_
  obtain ⟨_,q,u⟩ := (p.and ((total_diverges L h).eventually (eventually_gt_atTop R))).exists
  exact (not_lt_of_ge q) u

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.pair_share_limit
#print axioms XuGap.MagneticGrid.all_pair_limits
#print axioms XuGap.MagneticGrid.total_limit
#print axioms XuGap.MagneticGrid.total_diverges
#print axioms XuGap.MagneticGrid.total_criterion

import ScatterDensity

/-!
# The minimizing center depends measurably on the links through its value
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

theorem minimum_meas (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) :
    Measurable (escapeDensity b h r) := by
  unfold escapeDensity
  refine (measurable_twisted _).mul ?_
  simp_rw [leastOutside,inf'_univ_eq_ciInf]
  refine Measurable.iInf fun i => ?_
  simp_rw [outsideEnd,window_marginal]
  exact Finset.measurable_sum _ fun _ _ => measurable_const.mul
    (measurable_const.mul (config_meas _ _))

theorem minimum_comparison (b : Micro S) (a : 0 ≤ h) (p : 0 ≤ r) (U : Config b.side) :
    0 ≤ escapeDensity b h r U ∧ cutDensity b h (2*r) U ≤ 2*escapeDensity b h r U ∧
      2*escapeDensity b h (2*r) U ≤ 5*cutDensity b h r U := by
  by_cases t : twistedGauge b.β U = 0
  · simp [escapeDensity,cutDensity,t]
  have w := site_window_sign t a
  have q := gauge_positive b.β U
  refine ⟨mul_nonneg q (least_nonneg w.pos _ _),?_,?_⟩
  · rw [cutDensity,escapeDensity,mul_left_comm 2 (twistedGauge _ _)]
    exact mul_le_mul_of_nonneg_left (pair_from_end w _ _) q
  rw [cutDensity,escapeDensity,mul_left_comm 2 (twistedGauge _ _),
    mul_left_comm 5 (twistedGauge _ _)]
  exact mul_le_mul_of_nonneg_left (end_from_pair w _ p) q

theorem minimum_integrable (b : Micro S) (a : 0 ≤ h) (p : 0 ≤ r) :
    Integrable (escapeDensity b h r) (linkMeasure b.side) := by
  refine ((cut_integrable b h (r/2)).const_mul (5:ℝ)).mono'
    (minimum_meas _ _ _).aestronglyMeasurable (Eventually.of_forall fun U => ?_)
  have z := (minimum_comparison b a p U).1
  have v := (minimum_comparison b a (div_nonneg p (by norm_num : (0:ℝ) ≤ 2)) U).2.2
  rw [two_mul (r/2),add_halves] at v
  change ‖escapeDensity b h r U‖ ≤ 5 * cutDensity b h (r/2) U
  rw [Real.norm_eq_abs,abs_of_nonneg z]
  linarith only [v,z]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.minimum_meas
#print axioms XuGap.MagneticGrid.minimum_comparison
#print axioms XuGap.MagneticGrid.minimum_integrable

import PairVariance

/-!
# The variance integrated over the original gauge measure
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

theorem config_meas (f g : Site n → ℝ) : Measurable (fun U : Config n => configurationPair U f g) :=
  measurable_reading (fun v => (barePair (plusKet n) v f g 1).re)
    (Complex.continuous_re.comp (continuous_marked _ _ _ _))

theorem variance_meas (f : Site n → ℝ) : Measurable (fun U : Config n => siteVariance U f) := by
  have a (i : RootColor n) : Measurable (fun U : Config n => centeredTest U f i.1) :=
    measurable_const.sub ((config_meas f 1).div (config_meas 1 1))
  have c (i j : RootColor n) : Measurable (fun U : Config n => pairEntry U i j) :=
    measurable_reading (fun v => ‖bareEntry (plusKet n) v i j‖)
      (continuous_const.inner ((continuous_pair i).comp (continuous_pair j))).norm
  simp only [siteVariance,config_sum,Pi.pow_apply,Pi.one_apply,mul_one]
  exact Finset.measurable_sum _ fun i _ => Finset.measurable_sum _ fun j _ =>
    ((a i).pow_const 2).mul (c i j)

def spreadDensity (b : Micro S) (f : Site b.side → ℝ) (U : Config b.side) :=
  twistedGauge b.β U * pairSpread U f

def varianceDensity (b : Micro S) (f : Site b.side → ℝ) (U : Config b.side) :=
  twistedGauge b.β U * siteVariance U f

theorem spread_bounds (b : Micro S) (f : Site b.side → ℝ) (U : Config b.side) :
    2 * varianceDensity b f U ≤ spreadDensity b f U ∧
    spreadDensity b f U ≤ 4 * varianceDensity b f U := by
  by_cases h : twistedGauge b.β U = 0
  · simp [varianceDensity,spreadDensity,h]
  have p := variance_bounds h f
  rw [varianceDensity,spreadDensity,mul_left_comm _ (twistedGauge b.β U),
    mul_left_comm 4 (twistedGauge b.β U)]
  exact ⟨mul_le_mul_of_nonneg_left p.1 (gauge_positive _ _),
    mul_le_mul_of_nonneg_left p.2 (gauge_positive _ _)⟩

theorem spread_expand (b : Micro S) (f : Site b.side → ℝ) (U : Config b.side) :
    spreadDensity b f U = ∑ i : RootColor b.side, ∑ j : RootColor b.side,
      (f i.1-f j.1)^2 * (pairCell b i j).density U := by
  rw [spreadDensity,pairSpread,Finset.mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  exact sum_congr rfl fun j _ => mul_left_comm _ _ _

theorem spread_integrable (b : Micro S) (f : Site b.side → ℝ) :
    Integrable (spreadDensity b f) (linkMeasure b.side) := by
  rw [show spreadDensity b f = _ from funext (spread_expand b f)]
  exact integrable_finset_sum _ fun i _ => integrable_finset_sum _ fun j _ =>
    (density_integrable (pairCell b i j)).const_mul _

theorem variance_integrable (b : Micro S) (f : Site b.side → ℝ) :
    Integrable (varianceDensity b f) (linkMeasure b.side) := by
  refine (spread_integrable b f).mono' ((measurable_twisted _).mul
    (variance_meas f)).aestronglyMeasurable ?_
  refine Eventually.of_forall fun U => ?_
  have h : 0 ≤ varianceDensity b f U := mul_nonneg (gauge_positive _ _) (variance_positive _ _)
  change ‖varianceDensity b f U‖ ≤ _
  rw [Real.norm_eq_abs,abs_of_nonneg h]
  exact le_trans (by linarith only [h] : _ ≤ 2*varianceDensity b f U) (spread_bounds b f U).1

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.config_meas
#print axioms XuGap.MagneticGrid.variance_meas
#print axioms XuGap.MagneticGrid.spread_bounds
#print axioms XuGap.MagneticGrid.spread_expand
#print axioms XuGap.MagneticGrid.spread_integrable
#print axioms XuGap.MagneticGrid.variance_integrable

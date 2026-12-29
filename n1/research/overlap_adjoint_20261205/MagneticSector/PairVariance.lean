import PairCenter

/-!
# Two-sided bounds for squared separation by the conditional one-site variance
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
variable {n m k r K : ℕ} {P : Submodule ℂ (Fields n)}
variable {u v w t : Fields n} {f g : Site n → ℝ}

variable [NeZero n] {U : Config n} {B D β : ℝ} {s : Selection}
variable {d : Band U B} {T : BandSlope d}
open Matrix
variable {Z : Reading d m} {c : ℝ}
open MeasureTheory Filter Topology
open XuGap.ActualFiniteSU2OverlapU01 (linkMeasure)

def pairSpread (U : Config n) (f : Site n → ℝ) :=
  ∑ i : RootColor n, ∑ j : RootColor n, (f i.1-f j.1)^2 * pairEntry U i j

def siteVariance (U : Config n) (f : Site n → ℝ) :=
  configurationPair U (centeredTest U f ^ 2) 1

theorem centered_spread (U : Config n) (f : Site n → ℝ) :
    pairSpread U f = pairSpread U (centeredTest U f) := by
  simp only [pairSpread,centeredTest,sub_sub_sub_cancel_right]

theorem expansion_spread (U : Config n) (f : Site n → ℝ) :
    pairSpread U f = 2*configurationPair U (f^2) 1 - 2*configurationPair U f f := by
  rw [two_mul,config_exchange U (f^2) 1]
  conv_rhs => lhs; rhs; rw [config_exchange]
  rw [pairSpread,config_sum,config_sum,config_sum,←Finset.sum_add_distrib,Finset.mul_sum,
    ←Finset.sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [←Finset.sum_add_distrib,Finset.mul_sum,←Finset.sum_sub_distrib]
  refine sum_congr rfl fun j _ => ?_
  simp only [Pi.one_apply,Pi.pow_apply]
  ring

theorem spread_le (U : Config n) (f : Site n → ℝ) :
    pairSpread U f ≤ 4*configurationPair U (f^2) 1 := by
  rw [show 4*configurationPair U (f^2) 1 = 2*(configurationPair U (f^2) 1 +
    configurationPair U 1 (f^2)) by rw [config_exchange U 1];ring]
  rw [pairSpread,config_sum,config_sum,←Finset.sum_add_distrib,Finset.mul_sum]
  refine sum_le_sum fun i _ => ?_
  rw [←Finset.sum_add_distrib,Finset.mul_sum]
  refine sum_le_sum fun j _ => ?_
  simp only [Pi.one_apply,Pi.pow_apply,one_mul,mul_one,←add_mul,←mul_assoc]
  exact mul_le_mul_of_nonneg_right (by nlinarith only [sq_nonneg (f i.1+f j.1)]) (norm_nonneg _)

theorem variance_positive (U : Config n) (f : Site n → ℝ) : 0 ≤ siteVariance U f := by
  rw [siteVariance,config_sum]
  simp only [Pi.pow_apply,Pi.one_apply,mul_one]
  exact sum_nonneg fun _ _ => sum_nonneg fun _ _ => mul_nonneg (sq_nonneg _) (norm_nonneg _)

theorem variance_bounds (t : twistedGauge β U ≠ 0) (f : Site n → ℝ) :
    2*siteVariance U f ≤ pairSpread U f ∧ pairSpread U f ≤ 4*siteVariance U f := by
  rw [centered_spread U f,siteVariance]
  refine ⟨?_,spread_le _ _⟩
  rw [expansion_spread]
  exact (le_sub_self_iff _).mpr (mul_nonpos_of_nonneg_of_nonpos (by norm_num) (centered_nonpos t f))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.centered_spread
#print axioms XuGap.MagneticGrid.expansion_spread
#print axioms XuGap.MagneticGrid.spread_le
#print axioms XuGap.MagneticGrid.variance_positive
#print axioms XuGap.MagneticGrid.variance_bounds

import PairCovariance

/-!
# Centered marginal of a single configuration, including all vanishing sectors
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

theorem config_zero (z : configurationPair U 1 1 = 0) (f g : Site n → ℝ) :
    configurationPair U f g = 0 := by
  have t : ∑ i : RootColor n, ∑ j : RootColor n, pairEntry U i j = 0 := by
    rwa [sum_pairEntry,←config_unit]
  rw [config_sum]
  have a := Finset.sum_eq_zero_iff_of_nonneg (fun i _ =>
    Finset.sum_nonneg (s:=univ) fun j _ => show 0 ≤ pairEntry U i j from norm_nonneg _) |>.mp t
  refine sum_eq_zero fun i hi => sum_eq_zero fun j hj => ?_
  have q := (sum_eq_zero_iff_of_nonneg (fun _ _ => norm_nonneg _)).mp (a i hi) j hj
  rw [show pairEntry U i j = 0 from q,mul_zero]

theorem config_covariance (t : twistedGauge β U ≠ 0) (f : Site n → ℝ) :
    configurationPair U 1 1 * configurationPair U f f ≤ configurationPair U f 1 ^ 2 := by
  by_cases y : fourWeight U = 0
  · rw [config_unit,y,mul_zero,zero_mul]
    exact sq_nonneg _
  have p := (four_support t).mp (lt_of_le_of_ne (four_positive U) (Ne.symm y))
  obtain ⟨u,a,v,b,nu,nv,h,e⟩ := sector_frames t p.1 p.2
  have r := (four_sector t p.1 p.2).2.2 u a v b nu nv h e
  rw [config_unit,configurationPair,configurationPair,r,r,slot_single nu nv h e,slot_self]
  simp only [Complex.ofReal_one,one_pow,one_mul,←Complex.ofReal_mul,Complex.ofReal_re]
  exact slot_covariance (fourWeight U) f u v

def centeredTest (U : Config n) (f : Site n → ℝ) (x : Site n) :=
  f x - configurationPair U f 1 / configurationPair U 1 1

theorem config_center (U : Config n) (f : Site n → ℝ) :
    configurationPair U (centeredTest U f) 1 = 0 := by
  by_cases z : configurationPair U 1 1 = 0
  · exact config_zero z _ _
  let r := configurationPair U f 1 / configurationPair U 1 1
  have e : configurationPair U (centeredTest U f) 1 =
      configurationPair U f 1 - r * configurationPair U 1 1 := by
    rw [config_sum,config_sum,config_sum,Finset.mul_sum,←Finset.sum_sub_distrib]
    refine sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum,←Finset.sum_sub_distrib]
    refine sum_congr rfl fun j _ => ?_
    simp only [centeredTest,Pi.one_apply,mul_one,one_mul,sub_mul,r]
  rw [e,div_mul_cancel₀ _ z,sub_self]

theorem centered_nonpos (t : twistedGauge β U ≠ 0) (f : Site n → ℝ) :
    configurationPair U (centeredTest U f) (centeredTest U f) ≤ 0 := by
  have h := config_covariance t (centeredTest U f)
  rw [config_center,zero_pow (by decide : 2 ≠ 0)] at h
  have p : 0 ≤ configurationPair U 1 1 := by
    rw [config_unit]
    exact mul_nonneg (by norm_num) (four_positive _)
  rcases p.eq_or_lt with y|y
  · exact (config_zero y.symm _ _).le
  exact nonpos_of_mul_nonpos_right h y

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.config_zero
#print axioms XuGap.MagneticGrid.config_covariance
#print axioms XuGap.MagneticGrid.config_center
#print axioms XuGap.MagneticGrid.centered_nonpos

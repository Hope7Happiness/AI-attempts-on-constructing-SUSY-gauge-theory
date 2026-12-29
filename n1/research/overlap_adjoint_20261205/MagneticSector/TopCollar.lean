import TopCompression

/-!
# Pointwise Haar collar margin in the fundamental lift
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
open scoped Matrix.L2OpNorm
variable {n : ℕ} [NeZero n] {β C : ℝ} {A : Config n}

theorem bump_below (u : SU2) (a : ‖fundamental u - 1‖ ≤ 1/480) :
    Real.exp (-2) ≤ cutoffBump (fundamental u) := by
  have e : 240^2*(2-traceReal (fundamental u)) ≤ 1/2 := by
    rw [←fundamental_chord_sq,norm_sub_rev]
    nlinarith only [sq_le_sq₀ (norm_nonneg _) (by norm_num) |>.mpr a]
  rw [cutoffBump,if_pos (by linarith only [e]),Real.exp_le_exp]
  apply _root_.neg_le_neg
  rw [inv_le_iff_one_le_mul₀ (by linarith only [e] : 0 < 1-240^2*(2-traceReal (fundamental u)))]
  linarith only [e]

theorem cap_shift (u v : SU2) (a : ‖fundamental u - 1‖ ≤ 1/960)
    (b : v ∈ linkBall 1 (1/960)) :
    ‖fundamental (u⁻¹*v)-1‖ ≤ 1/480 := by
  change ‖fundamental v - 1‖ < 1/960 at b
  have h : fundamental (u⁻¹*v)-1 = fundamental u⁻¹*(fundamental v-fundamental u) := by
    rw [fund_mul,mul_sub,fund_inv,fund_unitaryL]
  rw [h]
  refine (norm_mul_le _ _).trans ?_
  rw [fund_norm_one,one_mul]
  have h₀ := norm_sub_le_norm_sub_add_norm_sub (fundamental v) 1 (fundamental u)
  rw [norm_sub_rev 1] at h₀
  linarith only [a,b,h₀]

def capPrice := gaugeHaar.real (linkBall 1 (1/960)) * (Real.exp (-2)*Real.exp (-2))

theorem cap_positive : 0 < capPrice := by
  have p : (linkBall 1 (1/960)).Nonempty := ⟨1,by simp [linkBall]⟩
  exact mul_pos (ENNReal.toReal_pos
    (((linkBall_open _ _).measure_pos gaugeHaar p).ne') (measure_ne_top gaugeHaar _))
    (mul_pos (Real.exp_pos _) (Real.exp_pos _))

theorem collar_floor (u : SU2) (a : ‖fundamental u - 1‖ ≤ 1/960) :
    capPrice ≤ collar (fundamental u) := by
  let f := fun v : SU2 => cutoffBump (fundamental v) * cutoffBump (star (fundamental u)*fundamental v)
  have t : Integrable f gaugeHaar :=
    (integrable_const (1:ℝ)).mono'
      ((bump_meas continuous_link).mul
        (bump_meas (continuous_const.matrix_mul continuous_link))).aestronglyMeasurable
      (Eventually.of_forall fun v => by
        rw [Real.norm_eq_abs,abs_of_nonneg (mul_nonneg (bump_unit _).1 (bump_unit _).1)]
        exact mul_le_one₀ (bump_unit _).2 (bump_unit _).1 (bump_unit _).2)
  have h := setIntegral_mono_on (μ:=gaugeHaar) (f:=fun _ => Real.exp (-2)*Real.exp (-2))
    (integrable_const _).integrableOn t.integrableOn (linkBall_open 1 (1/960)).measurableSet
    (fun v hv => by
      change ‖fundamental v-1‖ < 1/960 at hv
      exact mul_le_mul (bump_below v (by linarith only [hv]))
        (bump_below (u⁻¹*v) (cap_shift u v a hv)) (Real.exp_pos _).le (bump_unit _).1)
  rw [setIntegral_const,smul_eq_mul] at h
  exact h.trans (setIntegral_le_integral t (Eventually.of_forall fun v =>
    mul_nonneg (bump_unit _).1 (bump_unit _).1))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.bump_below
#print axioms XuGap.MagneticGrid.cap_shift
#print axioms XuGap.MagneticGrid.cap_positive
#print axioms XuGap.MagneticGrid.collar_floor

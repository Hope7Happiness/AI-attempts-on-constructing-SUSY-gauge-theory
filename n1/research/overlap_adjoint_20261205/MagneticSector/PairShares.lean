import PairRadon

/-!
# Physical relative normalization and the two limiting functionals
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

theorem sector_unit (q : 0 < fourIntegral b) : (sectorLaw b).val 1 = 1 :=
  inv_mul_cancel₀ q.ne'

theorem joint_eval (b : Micro S) (h : C(PairBox,ℝ)) :
    (jointLaw b).val h = b.mass^2 * cellEval b h / jointScale b := by
  change b.mass^2 / jointScale b * cellEval b h = _
  exact div_mul_eq_mul_div _ _ _

theorem joint_division (b : Micro S) (h : C(PairBox,ℝ)) :
    (jointLaw b).val h = (jointLaw b).val 1 * (sectorLaw b).val h := by
  rw [joint_eval,joint_eval,cell_one]
  change _ = _ * ((fourIntegral b)⁻¹ * cellEval b h)
  by_cases t : fourIntegral b = 0
  · have v := cell_eval_bound b h
    rw [t,mul_zero,abs_nonpos_iff] at v
    simp [v,t]
  rw [div_mul_eq_mul_div,mul_assoc,←mul_assoc (fourIntegral b),
    mul_inv_cancel₀ t,one_mul]

theorem joint_vacuum (a : 0 < b.vac.integral) :
    0 < jointScale b ∧ 1-(jointLaw b).val 1 = b.vac.integral / jointScale b ∧
    (jointLaw b).val 1 < 1 := by
  have q := add_pos_of_pos_of_nonneg a (mul_nonneg (sq_nonneg b.mass) (four_integral_nonneg b))
  have z : 0 < jointScale b := q
  have e : 1-(jointLaw b).val 1 = b.vac.integral / jointScale b := by
    rw [joint_eval,cell_one,←div_self z.ne',←sub_div,jointScale,add_sub_cancel_right]
  exact ⟨z,e,sub_pos.mp (e.symm ▸ div_pos a z)⟩

theorem mass_joint (e : Even b.side) (z : 0 < b.vac.integral)
    (a : Continuous f) (d : Continuous g) :
    normalizedMass b f g =
      (((jointLaw b).val (pairedTest a d) / (1-(jointLaw b).val 1) : ℝ):ℂ) := by
  rw [paired_read e a d,(joint_vacuum z).2.1,joint_eval,
    div_div_div_cancel_right₀ (joint_vacuum z).1.ne']

theorem constant_joint (e : Even b.side) (z : 0 < b.vac.integral) :
    (normalizedMass b 1 1).re = (jointLaw b).val 1/(1-(jointLaw b).val 1) := by
  rw [source_one e,Complex.ofReal_re,(joint_vacuum z).2.1,joint_eval,cell_one,
    div_div_div_cancel_right₀ (joint_vacuum z).1.ne']

theorem pair_share_pos (e : Even b.side) (p : PatchChoice)
    (a : 0 < b.vac.integral) (v : 0 < (b.pair (3^p.j)).integral) :
    0 < fourIntegral b ∧ 0 < (jointLaw b).val 1 := by
  have h := div_pos v a
  have x := mass_joint e a (unit_continuous (3^p.j) 0) (unit_continuous (3^p.j) Real.pi)
  rw [normalized_probes b e,Complex.ofReal_inj] at x
  change 0 < b.quotient (3^p.j) at h
  rw [x] at h
  have y := (lt_div_iff₀ (sub_pos.mpr (joint_vacuum a).2.2)).mp h
  rw [zero_mul] at y
  have w : 0 < fourIntegral b := by
    by_contra! t
    have zero := t.antisymm (four_integral_nonneg b)
    rw [joint_division,joint_eval,cell_one,zero,mul_zero,zero_div,zero_mul] at y
    exact lt_irrefl _ y
  rw [joint_eval,cell_one]
  exact ⟨w,div_pos (mul_pos (pow_pos (micro_mass b).2 _) w) (joint_vacuum a).1⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.sector_unit
#print axioms XuGap.MagneticGrid.joint_eval
#print axioms XuGap.MagneticGrid.joint_division
#print axioms XuGap.MagneticGrid.joint_vacuum
#print axioms XuGap.MagneticGrid.mass_joint
#print axioms XuGap.MagneticGrid.constant_joint
#print axioms XuGap.MagneticGrid.pair_share_pos

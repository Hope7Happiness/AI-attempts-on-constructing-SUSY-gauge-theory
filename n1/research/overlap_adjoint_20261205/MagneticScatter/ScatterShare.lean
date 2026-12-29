import ScatterFunctional

/-!
# Compactification of each separated reading without control of the diagonal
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
variable (a : 0 ≤ h)

def cutLaw (b : Micro S) (a : 0 ≤ h) (r : ℝ) : PairBall := by
  let F := (1+outsideMass b h r)⁻¹ • cutRead b h r
  have d : 0 < 1+outsideMass b h r := add_pos_of_pos_of_nonneg one_pos (outside_mass_nonnegative b a r)
  have q (v : C(PairBox,ℝ)) : ‖F v‖ ≤ 1 * ‖v‖ := by
    change ‖(1+outsideMass b h r)⁻¹ * cutRead b h r v‖ ≤ _
    rw [Real.norm_eq_abs,abs_mul,abs_of_pos (inv_pos.mpr d),one_mul,inv_mul_le_iff₀ d]
    exact (cut_read_bound b a r v).trans (by linarith only [norm_nonneg v])
  let y := F.mkContinuous 1 q
  refine ⟨NormedSpace.Dual.toWeakDual y,?_⟩
  rw [Metric.mem_closedBall,dist_zero_right]
  exact y.opNorm_le_bound zero_le_one q

theorem cut_law_eval (b : Micro S) (a : 0 ≤ h) (r : ℝ) (v : C(PairBox,ℝ)) :
    (cutLaw b a r).val v = cutRead b h r v/(1+outsideMass b h r) := by
  change (1+outsideMass b h r)⁻¹ * cutRead b h r v = _
  rw [div_eq_inv_mul]

theorem cut_law_share (b : Micro S) (a : 0 ≤ h) (r : ℝ) :
    1-(cutLaw b a r).val 1 = (1+outsideMass b h r)⁻¹ ∧ (cutLaw b a r).val 1 < 1 := by
  have d := add_pos_of_pos_of_nonneg one_pos (outside_mass_nonnegative b a r)
  rw [cut_law_eval,cut_read_one]
  exact ⟨by field_simp,(div_lt_one d).mpr (by linarith)⟩

theorem cut_lawful (b : Micro S) (a : 0 ≤ h) (r : ℝ) :
    lawfulPair (cutLaw b a r) := by
  refine ⟨fun v p => ?_,fun v => ?_,(cut_law_share b a r).2.le⟩
  · rw [cut_law_eval]
    exact div_nonneg (cut_read_nonnegative b a r p)
      (add_nonneg zero_le_one (outside_mass_nonnegative b a r))
  rw [cut_law_eval,cut_law_eval,cut_read_sym]

theorem cut_invert (b : Micro S) (a : 0 ≤ h) (r : ℝ) (v : C(PairBox,ℝ)) :
    cutRead b h r v = (cutLaw b a r).val v / (1-(cutLaw b a r).val 1) := by
  have d := add_pos_of_pos_of_nonneg one_pos (outside_mass_nonnegative b a r)
  rw [(cut_law_share b a r).1,cut_law_eval,div_inv_eq_mul,div_mul_cancel₀ _ d.ne']

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cut_law_eval
#print axioms XuGap.MagneticGrid.cut_law_share
#print axioms XuGap.MagneticGrid.cut_lawful
#print axioms XuGap.MagneticGrid.cut_invert

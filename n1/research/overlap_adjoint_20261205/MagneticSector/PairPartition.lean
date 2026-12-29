import PairIntegral

/-!
# Two integrated sectors and their exact normalized array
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
open XuGap.ActualFiniteSU2OverlapU01 (Link)
variable {M : ℕ} {ρ : ℝ} {U : Config n}
variable {S : MagneticScales} {b : Micro S} {p : PatchChoice}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
local instance (n : ℕ) : IsProbabilityMeasure (linkMeasure n) := by unfold linkMeasure; infer_instance
open XuGap.MagneticMixedDerivatives947 (MagCoord)
variable {f g : MagCoord → ℝ} {K : ℕ}

def fourIntegral (b : Micro S) : ℝ := cellSum b (fun _ _ => 1)

theorem four_integral (b : Micro S) :
    fourIntegral b = ∫ U, twistedGauge b.β U * (2*fourWeight U) ∂linkMeasure b.side := by
  rw [fourIntegral,←integrate_cells]
  refine integral_congr_ae (Eventually.of_forall fun U => ?_)
  dsimp only
  rw [←sum_pairEntry,Finset.mul_sum]
  apply sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  simp only [one_mul]
  rfl

theorem cellSum_pos (b : Micro S) (h : RootColor b.side → RootColor b.side → ℝ)
    (p : ∀ i j, 0 ≤ h i j) : 0 ≤ cellSum b h :=
  sum_nonneg fun i _ => sum_nonneg fun j _ => mul_nonneg (p i j) (cell_positive _ _ _)

theorem cellSum_bound (b : Micro S) (h : RootColor b.side → RootColor b.side → ℝ)
    (p : ∀ i j, |h i j| ≤ C) : |cellSum b h| ≤ C*fourIntegral b := by
  rw [fourIntegral,cellSum,cellSum,Finset.mul_sum]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  rw [Finset.mul_sum]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => ?_)
  rw [abs_mul,abs_of_nonneg (cell_positive _ _ _),one_mul]
  exact mul_le_mul_of_nonneg_right (p i j) (cell_positive _ _ _)

theorem four_integral_nonneg (b : Micro S) : 0 ≤ fourIntegral b :=
  cellSum_pos _ _ (fun _ _ => zero_le_one)

theorem four_upper (b : Micro S) :
    fourIntegral b ≤ 2 * ∫ U, twistedGauge b.β U ∂linkMeasure b.side := by
  have a : Integrable (twistedGauge (n:=b.side) b.β) (linkMeasure b.side) := by
    refine (integrable_const ((Real.exp b.β)^(6*b.side^4))).mono'
      (measurable_twisted _).aestronglyMeasurable ?_
    refine Eventually.of_forall fun U => ?_
    rw [Real.norm_eq_abs,abs_of_nonneg (gauge_positive _ _)]
    exact gauge_ceiling b.β b.nonneg U
  rw [four_integral,←integral_const_mul]
  refine integral_mono_of_nonneg
    (Eventually.of_forall fun U => mul_nonneg (gauge_positive _ _)
      (mul_nonneg (by norm_num) (four_positive U))) (a.const_mul _) ?_
  refine Eventually.of_forall fun U => ?_
  change twistedGauge b.β U * (2*fourWeight U) ≤ 2*twistedGauge b.β U
  by_cases h : twistedGauge b.β U = 0
  · simp [h]
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left
    (mul_le_of_le_one_right (gauge_positive _ _) (four_ceiling h)) (by norm_num)

theorem source_cells (e : Even b.side) (f g : MagCoord → ℝ) :
    normalizedMass b f g =
      ((b.mass^2*cellSum b (fun i j => f (unitSite i.1)*g (unitSite j.1)) /
        b.vac.integral : ℝ) : ℂ) := by
  rw [normalizedMass,evaluate_cells e,(pf_integrable b e).2,Complex.ofReal_div]
  rfl

theorem source_one (e : Even b.side) :
    normalizedMass b 1 1 = ((b.mass^2*fourIntegral b/b.vac.integral : ℝ) : ℂ) := by
  rw [source_cells e]
  simp only [Pi.one_apply,one_mul,fourIntegral]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.four_integral
#print axioms XuGap.MagneticGrid.cellSum_pos
#print axioms XuGap.MagneticGrid.cellSum_bound
#print axioms XuGap.MagneticGrid.four_integral_nonneg
#print axioms XuGap.MagneticGrid.four_upper
#print axioms XuGap.MagneticGrid.source_cells
#print axioms XuGap.MagneticGrid.source_one

import PairBoxLaw

/-!
# Positive symmetric linear contractions from both finite partitions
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

def cellLaw (b : Micro S) {r : ℝ} (p : 0 ≤ r) (e : r*fourIntegral b ≤ 1) : PairBall := by
  let F := r • cellEval b
  have h (x : C(PairBox,ℝ)) : ‖F x‖ ≤ 1*‖x‖ := by
    change ‖r * (cellEval b x)‖ ≤ _
    rw [Real.norm_eq_abs,abs_mul,abs_of_nonneg p,one_mul]
    refine (mul_le_mul_of_nonneg_left (cell_eval_bound b x) p).trans ?_
    rw [mul_left_comm]
    exact mul_le_of_le_one_right (norm_nonneg _) e
  let y := F.mkContinuous 1 h
  refine ⟨NormedSpace.Dual.toWeakDual y,?_⟩
  rw [Metric.mem_closedBall,dist_zero_right]
  exact y.opNorm_le_bound zero_le_one h

def lawfulPair (z : PairBall) : Prop :=
  (∀ x : C(PairBox,ℝ), 0 ≤ x → 0 ≤ z.val x) ∧
  (∀ x : C(PairBox,ℝ), z.val (flipPair x) = z.val x) ∧
  z.val 1 ≤ 1

theorem cell_lawful (b : Micro S) {r : ℝ} (p : 0 ≤ r) (e : r*fourIntegral b ≤ 1) :
    lawfulPair (cellLaw b p e) := by
  refine ⟨fun x h => mul_nonneg p (cell_nonneg b h),
    fun x => congrArg (r*·) (cell_symmetric_test b x),e⟩

theorem lawful_limit {z : PairBall} {q : ℕ → PairBall}
    (h : Tendsto q atTop (𝓝 z)) (p : ∀ᶠ i in atTop, lawfulPair (q i)) : lawfulPair z := by
  have a (x) := ((pair_evaluation x).tendsto z).comp h
  refine ⟨fun x hx => ge_of_tendsto (a x) (p.mono fun i t => t.1 x hx),fun x => ?_,
    le_of_tendsto (a 1) (p.mono fun i t => t.2.2)⟩
  exact tendsto_nhds_unique_of_eventuallyEq (a (flipPair x)) (a x)
    (p.mono fun i t => t.2.1 x)

def sectorLaw (b : Micro S) : PairBall :=
  cellLaw b (inv_nonneg.mpr (four_integral_nonneg b)) (by
    rcases eq_or_ne (fourIntegral b) 0 with h|h
    · simp [h]
    rw [inv_mul_cancel₀ h])

def jointScale (b : Micro S) : ℝ := b.vac.integral + b.mass^2*fourIntegral b

theorem vac_nonneg (b : Micro S) : 0 ≤ b.vac.integral := integral_nonneg (density_nonneg _)

theorem scale_nonneg (b : Micro S) : 0 ≤ jointScale b :=
  add_nonneg (vac_nonneg b) (mul_nonneg (sq_nonneg _) (four_integral_nonneg b))

def jointLaw (b : Micro S) : PairBall :=
  cellLaw b (div_nonneg (sq_nonneg b.mass) (scale_nonneg b)) (by
    rcases (scale_nonneg b).eq_or_lt with h|h
    · simp only [←h,div_zero,zero_mul,zero_le_one]
    rw [div_mul_eq_mul_div,div_le_one h]
    exact le_add_of_nonneg_left (vac_nonneg _))

theorem joint_lawful (b : Micro S) : lawfulPair (jointLaw b) := cell_lawful _ _ _
theorem sector_lawful (b : Micro S) : lawfulPair (sectorLaw b) := cell_lawful _ _ _

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cell_lawful
#print axioms XuGap.MagneticGrid.lawful_limit
#print axioms XuGap.MagneticGrid.vac_nonneg
#print axioms XuGap.MagneticGrid.scale_nonneg
#print axioms XuGap.MagneticGrid.joint_lawful
#print axioms XuGap.MagneticGrid.sector_lawful

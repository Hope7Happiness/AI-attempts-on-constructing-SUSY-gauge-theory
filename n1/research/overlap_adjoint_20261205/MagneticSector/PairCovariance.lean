import PairWitness

/-!
# Negative covariance for the two slots at each admitted configuration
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

def configurationPair (U : Config n) (f g : Site n → ℝ) :=
  (barePair (plusKet n) (fineKet U) f g 1).re

theorem config_sum (U : Config n) (f g : Site n → ℝ) :
    configurationPair U f g = ∑ i : RootColor n, ∑ j : RootColor n,
      f i.1*g j.1*pairEntry U i j := by
  rw [configurationPair,reading_sum,Complex.ofReal_re,one_pow,one_mul]

theorem config_unit (U : Config n) : configurationPair U 1 1 = 2*fourWeight U := by
  rw [configurationPair,four_saturated,Complex.ofReal_re,one_pow,mul_one]

theorem config_exchange (U : Config n) (f g : Site n → ℝ) :
    configurationPair U f g = configurationPair U g f := by
  rw [config_sum,config_sum,sum_comm]
  exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by rw [pair_symmetric,mul_comm (f _)]

omit [NeZero n] in
theorem slot_single (nu : ‖u‖ = 1) (nv : ‖v‖ = 1)
    (x : ⟪v,u⟫_ℂ = 0) (y : ⟪v,gridJ physicalJ u⟫_ℂ = 0) (f : Site n → ℝ) :
    slotPair f 1 (asSite u) (asSite (gridJ physicalJ u)) (asSite v)
      (asSite (gridJ physicalJ v)) = ((weight f (asSite u)+weight f (asSite v):ℝ):ℂ) := by
  obtain ⟨e,a,b,c⟩ := j_cross x y
  simp only [slotPair,grid_inner,inner_self_eq_norm_sq_to_K,e,a,b,c,nu,nv,weight_self]
  simp [grid_norm,nu,nv]

omit [NeZero n] in
theorem slot_self (f : Site n → ℝ) (u v : Fields n) :
    slotPair f f (asSite u) (asSite (gridJ physicalJ u)) (asSite v)
      (asSite (gridJ physicalJ v)) =
    (polarized f f (asSite u) (asSite v) (partner physicalJ (asSite v)) : ℂ) :=
  slotPair_eq _ physicalJ_anti physicalJ_square _ _ (asSite u) (asSite v)

omit [NeZero n] in
theorem slot_covariance (z : ℝ) (f : Site n → ℝ) (u v : Fields n) :
    2*z*(z*polarized f f (asSite u) (asSite v) (partner physicalJ (asSite v))) ≤
      (z*(weight f (asSite u)+weight f (asSite v)))^2 := by
  rw [show 2*z*(z*polarized f f (asSite u) (asSite v) (partner physicalJ (asSite v))) =
    z^2*(2*polarized f f (asSite u) (asSite v) (partner physicalJ (asSite v))) by ring,mul_pow]
  refine mul_le_mul_of_nonneg_left ?_ (sq_nonneg z)
  unfold polarized
  nlinarith only [sq_nonneg (weight f (asSite u)-weight f (asSite v)),
    sq_nonneg (coeff f (asSite v) (asSite u)).re,sq_nonneg (coeff f (asSite v) (asSite u)).im,
    sq_nonneg (coeff f (partner physicalJ (asSite v)) (asSite u)).re,
    sq_nonneg (coeff f (partner physicalJ (asSite v)) (asSite u)).im]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.config_sum
#print axioms XuGap.MagneticGrid.config_unit
#print axioms XuGap.MagneticGrid.config_exchange
#print axioms XuGap.MagneticGrid.slot_single
#print axioms XuGap.MagneticGrid.slot_self
#print axioms XuGap.MagneticGrid.slot_covariance

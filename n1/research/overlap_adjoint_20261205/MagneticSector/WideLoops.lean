import WideMeasure

/-!
# From a physical link ball to the signed paths and occupied comparison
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
variable {C : ℝ}
open scoped Matrix.L2OpNorm
open XuGap.NativePTransitions947 (Mat)
variable {A : Config n} {ρ : ℝ}

open XuGap.ActualU1AdjointAlgebraU01 (adjoint_one)
open XuGap.ActualNativeSpinColorLift
open XuGap.ActualNativeFinitePath

def chartSide (A : Config n) (C : ℝ) := ∀ x i j, i ≠ j →
  ‖(coverSquare A x i j:Mat)-1‖ ≤ C*(n:ℝ)⁻¹^2

theorem reference_chart (s : Selection) (n : ℕ) [NeZero n] :
    chartSide (reference s.ε n) (chartPrice s) :=
  (patch_bound s.ε).choose_spec.2 n _ (own_center _ (by
    have hn : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
    positivity))

theorem flat_chart (n : ℕ) [NeZero n] : chartSide (1 : Config n) 0 := by
  intro x i j _
  have h : unitaryLink 1 = 1 := Units.ext rfl
  have a : coverSquare (1:Config n) x i j = 1 := by simp [coverSquare,h]
  rw [a]
  change ‖(1:Mat)-1‖ ≤ _
  simp

theorem expanded_chart (a : chartSide U C) (q : A ∈ patch U (ρ/(n:ℝ))) :
    chartSide A (C+4*ρ*n) := by
  intro x i j e
  refine (norm_sub_le_norm_sub_add_norm_sub _ (coverSquare U x i j:Mat) _).trans
    ((add_le_add (cover_step _ _ _ q x i j) (a x i j e)).trans_eq ?_)
  have hn : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
  field_simp
  ring

theorem chart_loops (p : 0 ≤ C) (a : chartSide A C) :
    loops (seam A) ((uniform_color.choose*C)*(n:ℝ)⁻¹^2) := by
  have hc := uniform_color.choose_spec.1
  apply from_forward
  intro x i j
  rw [around_forward]
  by_cases ne : i=j
  · subst j
    rw [squareLink,mul_inv_cancel_right,mul_inv_cancel,adjoint_one,colorLift_one,sub_self,norm_zero]
    positivity
  refine ContinuousLinearMap.opNorm_le_bound _ (by positivity) ?_
  intro v
  rw [ContinuousLinearMap.sub_apply,ContinuousLinearMap.one_apply,color_is_link,
    square_read A x i j ne]
  have t := uniform_color.choose_spec.2 (special (coverSquare A x i j) (cover_SU A x i j)) 1 v
  rw [fiber_one] at t
  refine t.trans (mul_le_mul_of_nonneg_right ?_ (norm_nonneg _))
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left (a x i j ne) hc.le

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.reference_chart
#print axioms XuGap.MagneticGrid.flat_chart
#print axioms XuGap.MagneticGrid.expanded_chart
#print axioms XuGap.MagneticGrid.chart_loops

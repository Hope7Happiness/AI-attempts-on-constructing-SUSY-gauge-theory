import WideLoops

/-!
# Recenter the microscopic occupied space while retaining the original links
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

def meshCost (C ρ : ℝ) (n : ℕ) :=
  fineCost * (uniform_color.choose * (C+4*ρ*n)) + vacuumPath*ρ*n

theorem fine_to_center (h : twistedGauge β A ≠ 0) (p : 0 ≤ C) (r : 0 ≤ ρ)
    (a : chartSide U C) (q : A ∈ patch U (ρ/(n:ℝ))) (u : Fields n) :
    ‖bandDirac (fineOccupied (seam A) 1) u - word 0 (seam U) (asSite u)‖ ≤
      meshCost C ρ n*(n:ℝ)⁻¹^2*‖u‖ := by
  have hn : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
  have b := chart_loops (by positivity) (expanded_chart a q)
  have z := uniform_color.choose_spec.1
  have w := fine_comparison h (by positivity) b u
  have x := vacuum_path n (by positivity) (seam_chord _ _ q) 0 u
  refine ((norm_sub_le_norm_sub_add_norm_sub _ _ _).trans (add_le_add w x)).trans_eq ?_
  unfold meshCost
  field_simp
  ring

def centeredFine (h : twistedGauge β A ≠ 0) (p : 0 ≤ C) (r : 0 ≤ ρ)
    (a : chartSide U C) (q : A ∈ patch U (ρ/(n:ℝ))) :
    Band U (meshCost C ρ n) :=
  let b := chart_loops (by positivity) (expanded_chart a q)
  let d := fineBand h (mul_nonneg uniform_color.choose_spec.1.le (by positivity)) b
  { d with
    small := by
      have z := uniform_price.choose_spec.1
      have t : 0 < vacuumPath := z
      exact d.small.trans (mul_le_mul_of_nonneg_right
        (le_add_of_nonneg_right (by positivity : 0 ≤ vacuumPath*ρ*n)) (sq_nonneg _))
    comparison := fine_to_center h p r a q }

theorem centered_projection (h : twistedGauge β A ≠ 0) (p : 0 ≤ C) (r : 0 ≤ ρ)
    (a : chartSide U C) (q : A ∈ patch U (ρ/(n:ℝ))) :
    (centeredFine h p r a q).F = fineOccupied (seam A) 1 :=
  empty_graph _ (fine_projection h).adjoint (fine_projection h).sq

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.fine_to_center
#print axioms XuGap.MagneticGrid.centered_projection

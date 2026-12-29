import TopReading

/-!
# A uniform response criterion for perturbations of order one over the side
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

def wideTime (s : Selection) (B : ℝ) (n K : ℕ) : Prop :=
  ready s 0 n K ∧ readers_norm.choose ≤ n ∧
  32*(|2*B+s.D|+(response_taylor s.ε).choose) ≤ n*s.ε

omit [NeZero n] in
theorem wide_price (g : wideTime s B n K) : 2*|2*B+s.D|/s.ε ≤ n := by
  have c := (response_taylor s.ε).choose_spec.1
  apply (div_le_iff₀ s.shift.1).mpr
  linarith only [g.2.2,c,abs_nonneg (2*B+s.D)]

theorem wide_response (g : wideTime s B n K) (F : Op n) (k : ℕ)
    (cmp : moved F s.ε k |2*B+s.D|) : responseBound F s.ε := by
  refine finite_response s.shift.1 (readers_norm.choose_spec n g.2.1) ?_
  intro j
  have hn : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
  have h := cmp (initial n j)
  rw [initial,unit_opposite,mul_one] at h
  have t := (response_taylor s.ε).choose_spec.2 n k j
  have r := (norm_sub_le_norm_sub_add_norm_sub _ _ _).trans (add_le_add h t)
  refine (mul_le_mul_of_nonneg_left r hn.le).trans ?_
  rw [←add_mul,←mul_assoc,mul_comm (n:ℝ),mul_assoc,inv_pow,
    show (n:ℝ)*((n:ℝ)^2)⁻¹=(n:ℝ)⁻¹ by field_simp; ring,←div_eq_mul_inv,
    div_le_div_iff₀ hn (by norm_num)]
  linarith only [g.2.2]

omit [NeZero n] in
theorem own_center (A : Config n) {r : ℝ} (h : 0 < r) : A ∈ patch A r := by
  rw [patch_mem]
  intro i
  rwa [sub_self,norm_zero]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.wide_price
#print axioms XuGap.MagneticGrid.wide_response
#print axioms XuGap.MagneticGrid.own_center

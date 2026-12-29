import TopTrace

/-!
# Single determinant from the inverse square sum in the right frame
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

omit [NeZero n] in
theorem filled_exp (l : List (Fields n)) :
    ‖filled l‖ ≤ Real.exp (((l.map (fun u => ‖u‖^2)).sum - l.length)/2) := by
  induction l with
  | nil => simp [filled,vacuum_norm]
  | cons u l ih =>
    have e : ‖u‖ ≤ Real.exp ((‖u‖^2-1)/2) :=
      le_trans (by nlinarith only [sq_nonneg (‖u‖-1)]) (Real.add_one_le_exp _)
    refine (insert_norm _ _).trans ((mul_le_mul e ih (norm_nonneg _) (Real.exp_pos _).le).trans_eq ?_)
    rw [←Real.exp_add,List.map_cons,List.sum_cons,List.length_cons]
    congr 1
    push_cast
    ring

theorem inverse_det (o : Ordered Z) (D : Matrix (Fin m) (Fin m) ℂ) :
    ‖D.det‖ ≤ Real.exp (((∑ i, ‖Z.R (fun j => D j i)‖^2) - m)/2) := by
  have h := filled_exp (List.ofFn fun i => Z.R (fun j => D j i))
  rw [slater_det,norm_smul,right_filled o,mul_one,
    List.map_ofFn,List.sum_ofFn,List.length_ofFn] at h
  exact h

theorem det_trace (o : Ordered Z) (a : Z.D.det ≠ 0)
    (t : ∑ i, ‖Z.R (fun j => Z.D⁻¹ j i)‖^2 ≤ 12*(n:ℝ)^4 * C^2) :
    Real.exp (((m:ℝ)-12*(n:ℝ)^4*C^2)/2) ≤ ‖Z.D.det‖ := by
  have h := inverse_det o Z.D⁻¹
  rw [Matrix.det_nonsing_inv,Ring.inverse_eq_inv,norm_inv] at h
  have r := (inv_le_inv₀ (Real.exp_pos _) (inv_pos.mpr (norm_pos_iff.mpr a))).mpr h
  rw [inv_inv,←Real.exp_neg] at r
  refine le_trans (Real.exp_le_exp.mpr ?_) r
  linarith only [t]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.filled_exp
#print axioms XuGap.MagneticGrid.inverse_det
#print axioms XuGap.MagneticGrid.det_trace

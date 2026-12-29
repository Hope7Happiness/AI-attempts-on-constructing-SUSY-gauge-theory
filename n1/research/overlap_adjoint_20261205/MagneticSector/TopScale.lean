import TopInverse

/-!
# A volume exponential determinant lower bound independent of the mesh size per column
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

theorem scaled_det (o : Ordered Z) (a : Z.D.det ≠ 0) {t : ℝ} (p : 0 ≤ t)
    (b : t^2*(∑ i, ‖Z.R (fun j => Z.D⁻¹ j i)‖^2) ≤ m) : t^m ≤ ‖Z.D.det‖ := by
  have h := inverse_det o ((t:ℂ) • Z.D⁻¹)
  have e (i : Fin m) : (fun j => ((t:ℂ) • Z.D⁻¹) j i) =
      (t:ℂ) • (fun j => Z.D⁻¹ j i) := rfl
  simp only [Matrix.det_smul,Matrix.det_nonsing_inv,Ring.inverse_eq_inv,Fintype.card_fin,
    norm_mul,norm_pow,norm_inv,e,map_smul,norm_smul,Complex.norm_real,Real.norm_eq_abs,
    abs_of_nonneg p,mul_pow,←Finset.mul_sum] at h
  rw [←div_le_one (norm_pos_iff.mpr a),div_eq_mul_inv]
  exact h.trans (Real.exp_le_one_iff.mpr (by linarith only [b]))

theorem point_det (o : Ordered Z) (a : Z.D.det ≠ 0) (p : 0 < C)
    (b : ∀ u ∈ (missing d.F)ᗮ, ∀ x, ‖u x‖ ≤ C*‖bandDirac d.F u‖)
    (r : 3*n^4 ≤ m) : (2*C)⁻¹^m ≤ ‖Z.D.det‖ := by
  refine scaled_det o a (by positivity) ?_
  refine (mul_le_mul_of_nonneg_left (inverse_graph_sum o a b) (by positivity: 0 ≤ (2*C)⁻¹^2)).trans ?_
  calc
    _ = 3*(n:ℝ)^4 := by field_simp; ring
    _ ≤ m := by exact_mod_cast r

theorem true_volume (o : Ordered Z) (a : Z.D.det ≠ 0) (p : 0 < C)
    (b : ∀ u ∈ (missing d.F)ᗮ, ∀ x, ‖u x‖ ≤ C*‖bandDirac d.F u‖)
    (hn : 2 ≤ n) (l : 6*n^4 ≤ m+4) :
    (2*C)⁻¹^m ≤ Z.D.det.re := by
  have h : 16 ≤ n^4 := Nat.pow_le_pow_left hn 4
  rw [reading_sign Z o,Complex.ofReal_re]
  exact point_det o a p b (by omega)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.scaled_det
#print axioms XuGap.MagneticGrid.point_det
#print axioms XuGap.MagneticGrid.true_volume

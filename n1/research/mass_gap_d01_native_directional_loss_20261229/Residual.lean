import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-!
# The exact row and its residual on a single alias group

The phases from translating the sample root can be absorbed
into the individual vectors. Realification lets the vectors
have arbitrary spin or complex multiplicity.
-/
noncomputable section
open scoped InnerProductSpace BigOperators
namespace Overlap.Direction

variable {ι H : Type*} [Fintype ι] [NormedAddCommGroup H] [InnerProductSpace ℝ H]

def mix (d : ι → ℝ) (y : ι → H) : H := ∑ i, d i • y i

def res (d : ι → ℝ) (y : ι → H) (i : ι) : H :=
  y i - d i • mix d y

def energy (y : ι → H) : ℝ := ∑ i, ‖y i‖ ^ 2

omit [InnerProductSpace ℝ H] in
theorem energy_nonneg (y : ι → H) : 0 ≤ energy y :=
  Finset.sum_nonneg fun _ _ => sq_nonneg _

theorem norm_mix (a : ι → ℝ) (v : ι → H) :
    ‖mix a v‖ ^ 2 ≤ (∑ i, a i ^ 2) * energy v := by
  have h : ‖mix a v‖ ≤ ∑ i, ‖a i‖ * ‖v i‖ := by
    unfold mix
    simpa only [norm_smul] using norm_sum_le (Finset.univ : Finset ι) (fun i => a i • v i)
  calc
    _ ≤ (∑ i, ‖a i‖ * ‖v i‖) ^ 2 := pow_le_pow_left₀ (norm_nonneg _) h 2
    _ ≤ (∑ i, ‖a i‖ ^ 2) * energy v :=
      Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i => ‖a i‖) (fun i => ‖v i‖)
    _ = _ := by simp [Real.norm_eq_abs]

theorem mix_orth (d : ι → ℝ) (hd : ∑ i, d i ^ 2 = 1) (v : ι → H) :
    mix d (res d v) = 0 := by
  have h : (∑ i, d i • d i • mix d v) = mix d v := by
    simp_rw [smul_smul, ← pow_two, ← Finset.sum_smul, hd, one_smul]
  unfold mix res
  simp only [smul_sub, Finset.sum_sub_distrib]
  change mix d v - (∑ i, d i • d i • mix d v) = 0
  rw [h, sub_self]

theorem mix_pair (d : ι → ℝ) (v : ι → H) (z : H) :
    ∑ i, ⟪v i, d i • z⟫_ℝ = ⟪mix d v, z⟫_ℝ := by
  simp only [mix, sum_inner, real_inner_smul_left, real_inner_smul_right]

theorem res_pair (d : ι → ℝ) (hd : ∑ i, d i ^ 2 = 1) (v : ι → H) :
    ∑ i, ⟪res d v i, v i⟫_ℝ = energy (res d v) := by
  calc
    _ = ∑ i, (‖res d v i‖ ^ 2 + ⟪res d v i, d i • mix d v⟫_ℝ) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← real_inner_self_eq_norm_sq, ← inner_add_right]
      simp [res]
    _ = _ := by
      rw [Finset.sum_add_distrib, mix_pair, mix_orth d hd]
      simp [energy]

theorem res_energy (d : ι → ℝ) (hd : ∑ i, d i ^ 2 = 1) (v : ι → H) :
    energy (res d v) = energy v - ‖mix d v‖ ^ 2 := by
  rw [← res_pair d hd v]
  conv_lhs =>
    arg 2
    ext i
    rw [res, inner_sub_left, real_inner_self_eq_norm_sq, real_inner_comm (v i) (d i • mix d v)]
  rw [Finset.sum_sub_distrib, mix_pair, real_inner_self_eq_norm_sq]
  rfl

theorem residual_component (d : ι → ℝ) (hd : ∑ i, d i ^ 2 = 1) (r : ι → H)
    (hr : mix d r = 0) (i : ι) :
    ‖r i‖ ^ 2 ≤ (1 - d i ^ 2) * energy r := by
  classical
  let a (j : ι) : ℝ := (if j = i then 1 else 0) - d i * d j
  have hh : mix a r = r i := by
    simp only [mix, a, sub_smul, ite_smul, one_smul, zero_smul, Finset.sum_sub_distrib,
      mul_smul, ← Finset.smul_sum]
    change (∑ j, if j = i then r j else 0) - d i • mix d r = r i
    simp [hr]
  have ha : ∑ j, a j ^ 2 = 1 - d i ^ 2 := by
    calc
      _ = ∑ j, ((if j = i then 1 - 2 * d i ^ 2 else 0) + d i ^ 2 * d j ^ 2) := by
        refine Finset.sum_congr rfl fun j _ => ?_
        by_cases h : j = i
        · subst j
          simp [a]
          ring
        · simp [a, h, mul_pow]
      _ = _ := by
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, hd]
        simp
        ring
  simpa only [hh, ha] using norm_mix a r

#print axioms Overlap.Direction.mix
#print axioms Overlap.Direction.res
#print axioms Overlap.Direction.energy
#print axioms Overlap.Direction.energy_nonneg
#print axioms Overlap.Direction.norm_mix
#print axioms Overlap.Direction.mix_orth
#print axioms Overlap.Direction.mix_pair
#print axioms Overlap.Direction.res_pair
#print axioms Overlap.Direction.res_energy
#print axioms Overlap.Direction.residual_component

end Overlap.Direction

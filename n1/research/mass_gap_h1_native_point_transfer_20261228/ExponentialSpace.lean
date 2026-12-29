import D4Bridge.DecayingSpan

/-! Scalar defects form a complex subspace even with unrelated exponents and starting times. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000



theorem lower_exponent {f : ℝ → ℂ} {b δ ε : ℝ}
    (h : ∀ᶠ t in atTop, ‖f t‖ ≤ b * Real.exp (-δ*t)) (he : ε ≤ δ) :
    ∀ᶠ t in atTop, ‖f t‖ ≤ |b| * Real.exp (-ε*t) := by
  filter_upwards [h,eventually_ge_atTop (0:ℝ)] with t ht h0
  exact ht.trans (mul_le_mul (le_abs_self b)
    (Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right (neg_le_neg he) h0))
    (Real.exp_pos _).le (abs_nonneg _))

def exponentialSpace : Submodule ℂ (ℝ → ℂ) where
  carrier := {f | exponentialTail f}
  zero_mem' := ⟨0,1,one_pos,Eventually.of_forall (fun _ => by simp)⟩
  add_mem' := by
    rintro f g ⟨a,δ,hd,hf⟩ ⟨b,ε,he,hg⟩
    refine ⟨|a|+|b|,min δ ε,lt_min hd he,?_⟩
    filter_upwards [lower_exponent (f := f) hf (min_le_left δ ε),
      lower_exponent (f := g) hg (min_le_right δ ε)] with t ht hu
    rw [Pi.add_apply,add_mul]
    exact (norm_add_le _ _).trans (add_le_add ht hu)
  smul_mem' := by
    rintro c f ⟨b,δ,hd,hf⟩
    refine ⟨‖c‖*b,δ,hd,?_⟩
    filter_upwards [hf] with t ht
    rw [Pi.smul_apply,norm_smul,mul_assoc]
    exact mul_le_mul_of_nonneg_left ht (norm_nonneg _)

#print axioms XuGap.NativeSchwartz.lower_exponent
#print axioms XuGap.NativeSchwartz.exponentialSpace
end XuGap.NativeSchwartz

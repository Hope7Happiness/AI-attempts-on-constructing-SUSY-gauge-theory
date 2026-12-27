import XuGap.TimeApproximation
import XuGap.SeparatedBound

/-!
# Identifying equal-time products by compact time smearing

At fixed transfer cutoff remove the time regularization. At fixed
regularization remove the transfer cutoff. Both calculations are
in energy seminorms before external compression.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap
variable {D H : Type*} [AddCommGroup D] [Module ℂ D]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H] {E : EnergyPieces D H}
variable {ι : Type*} {m n : ℕ} {C : ℝ} {b : ContDiffBump (0 : ℝ)}
    (T : SeparatedFields ι E m C b)

def SeparatedFields.smoothWord (f : ι → TimeTest) (l : List ι) : Module.End ℂ D :=
  (l.map fun i => (T.field i).smear (f i)).prod

theorem SeparatedFields.word_apply (f : TimeTest) (l : List ι) (K : ℝ) :
    T.word f l K = T.smoothWord (fun _ => timeDilate f K) l := by
  induction l with
  | nil => rfl
  | cons i l ih =>
    rw [T.word_cons,Pi.mul_apply,ih]
    simp only [SeparatedFields.smoothWord,List.map_cons,List.prod_cons,TimeField.scaled]

def SeparatedFields.AtTimeZero (l : List ι) (a : EnergyInput E n) (U : H →L[ℂ] H) : Prop :=
  ∀ v, Tendsto (fun k : ℕ =>
    E.read n (T.word timeLow l (2^(k+firstShell n)) (a.includeBand v))) atTop (𝓝 (U v))

theorem SeparatedFields.zero_of_tail (l : List ι) (a : EnergyInput E n) (U : H →L[ℂ] H)
    (M : ℝ) (ht : ∀ k : ℕ, ∀ v,
      ‖E.read n (T.word timeLow l (2^(k+firstShell n)) (a.includeBand v)) - U v‖ ≤
        M*(1/2)^k * ‖v‖) : T.AtTimeZero l a U := by
  intro v
  rw [tendsto_iff_norm_sub_tendsto_zero]
  refine squeeze_zero (fun _ => norm_nonneg _) (fun k => ht k v) ?_
  simpa only [mul_zero,zero_mul] using ((tendsto_pow_atTop_nhds_zero_of_lt_one
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)).const_mul M).mul_const ‖v‖

theorem SeparatedFields.zero_unique {l : List ι} {a : EnergyInput E n}
    {U V : H →L[ℂ] H} (hu : T.AtTimeZero l a U) (hv : T.AtTimeZero l a V) : U = V := by
  ext v
  exact tendsto_nhds_unique (hu v) (hv v)

variable [CompleteSpace H]

theorem SeparatedFields.inner_product (S : SeparatedFields ι E m C b)
    (f : ι → TimeTest) (h : ∀ i, TimeAverageOf (S.field i) (T.field i) (f i))
    (l : List ι) (n : ℕ) :
    SmoothApprox E (fun k : ℕ => S.word timeLow l (2^(k+firstShell n)))
      (T.smoothWord f l) := by
  simp_rw [SeparatedFields.word_apply, SeparatedFields.smoothWord]
  refine smooth_product l (fun i k => (S.field i).smear
    (timeDilate timeLow (2^(k+firstShell n)))) _ ?_
  intro i
  exact (h i).inner_limit _ (fun _ =>
    (timeDilate_mass timeLow (by positivity)).trans timeLow_mass)
    ((tendsto_add_atTop_iff_nat (firstShell n)).mpr (dyadic_moment timeLow))

theorem SeparatedFields.inner_identify (S : SeparatedFields ι E m C b)
    (f : ι → TimeTest) (h : ∀ i, TimeAverageOf (S.field i) (T.field i) (f i))
    (l : List ι) (a : EnergyInput E n) (U : H →L[ℂ] H) (hu : S.AtTimeZero l a U) (v : H) :
    U v = E.read n (T.smoothWord f l (a.includeBand v)) := by
  obtain ⟨d,_,hd,he⟩ := (T.inner_product S f h l n).external a
  apply tendsto_nhds_unique (hu v)
  rw [tendsto_iff_norm_sub_tendsto_zero]
  refine squeeze_zero (fun _ => norm_nonneg _) (fun k => he k v) ?_
  simpa only [zero_mul] using hd.mul_const ‖v‖

theorem SeparatedFields.outer_product (S : ℕ → SeparatedFields ι E m C b)
    (f : ℕ → ι → TimeTest) (h : ∀ j i, TimeAverageOf ((S j).field i) (T.field i) (f j i))
    (hf : ∀ i, Tendsto (fun j => timeMoment (f j i)) atTop (𝓝 0))
    (l : List ι) (K : ℝ) :
    SmoothApprox E (fun j => (S j).word timeLow l K) (T.word timeLow l K) := by
  simp_rw [SeparatedFields.word_apply, SeparatedFields.smoothWord]
  exact smooth_product l (fun i j => ((S j).field i).smear (timeDilate timeLow K)) _
    (fun i => time_outer_limit (T.field i) (fun j => (S j).field i)
      (fun j => f j i) (fun j => h j i) (hf i) _)

#print axioms XuGap.SeparatedFields.word_apply
#print axioms XuGap.SeparatedFields.zero_of_tail
#print axioms XuGap.SeparatedFields.zero_unique
#print axioms XuGap.SeparatedFields.inner_product
#print axioms XuGap.SeparatedFields.inner_identify
#print axioms XuGap.SeparatedFields.outer_product

end XuGap

import XuGap.TimeProduct

/-!
# Xu C.1. Agreement with compact regularizations in operator norm

Any sequences of unit-mass smooth time smears giving local fields
in a common spacelike window may be used. The absolute first
moments tend to zero separately at each site.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap
variable {D H : Type*} [AddCommGroup D] [Module ℂ D]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H] {E : EnergyPieces D H}
variable {ι : Type*} {m n : ℕ} {C : ℝ} {b : ContDiffBump (0 : ℝ)}
    (T : SeparatedFields ι E m C b)

theorem equal_time_three_errors {U : ℕ → H →L[ℂ] H} {V : H →L[ℂ] H}
    {A : ℕ → ℕ → H → H} {B : ℕ → H → H} (M N : ℝ)
    (hu : ∀ j k v, ‖A j k v - U j v‖ ≤ M*(1/2)^k * ‖v‖)
    (hv : ∀ k v, ‖B k v - V v‖ ≤ N*(1/2)^k * ‖v‖)
    (hc : ∀ k, ∃ d : ℕ → ℝ, Tendsto d atTop (𝓝 0) ∧
      ∀ j v, ‖A j k v - B k v‖ ≤ d j * ‖v‖) : Tendsto U atTop (𝓝 V) := by
  rw [Metric.tendsto_nhds]
  intro ε he
  have hhalf := tendsto_pow_atTop_nhds_zero_of_lt_one
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  have h : Tendsto (fun k : ℕ => (M+N)*(1/2)^k) atTop (𝓝 0) := by
    simpa only [mul_zero] using hhalf.const_mul (M+N)
  obtain ⟨k,hk⟩ := (h.eventually (gt_mem_nhds (show (0:ℝ) < ε/4 by positivity))).exists
  obtain ⟨d,hd,ha⟩ := hc k
  filter_upwards [hd.eventually (gt_mem_nhds (show (0:ℝ) < ε/4 by positivity))] with j hj
  rw [dist_eq_norm]
  refine lt_of_le_of_lt ?_ (half_lt_self he)
  apply ContinuousLinearMap.opNorm_le_bound _ (by positivity)
  intro v
  rw [ContinuousLinearMap.sub_apply]
  have h1 := norm_sub_le_norm_sub_add_norm_sub (U j v) (A j k v) (V v)
  have h2 := norm_sub_le_norm_sub_add_norm_sub (A j k v) (B k v) (V v)
  rw [norm_sub_rev (U j v) (A j k v)] at h1
  refine (h1.trans (add_le_add (hu j k v)
    (h2.trans (add_le_add (ha j v) (hv k v))))).trans ?_
  rw [← add_mul,← add_mul]
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  change (M+N)*(1/2)^k < ε/4 at hk
  change d j < ε/4 at hj
  linarith

variable [CompleteSpace H]

theorem SeparatedFields.compact_limit (hc : 0 ≤ C)
    (S : ℕ → SeparatedFields ι E m C b) (f : ℕ → ι → TimeTest)
    (h : ∀ j i, TimeAverageOf ((S j).field i) (T.field i) (f j i))
    (hf : ∀ i, Tendsto (fun j => timeMoment (f j i)) atTop (𝓝 0))
    (l : List ι) (hl : l.Nodup) (a : EnergyInput E n)
    (V : H →L[ℂ] H) (hv : T.AtTimeZero l a V) :
    ∃ U : ℕ → H →L[ℂ] H, (∀ j v, U j v = E.read n (T.smoothWord (f j) l (a.includeBand v))) ∧
      Tendsto U atTop (𝓝 V) := by
  obtain ⟨r,M,_,hs⟩ := SeparatedFields.bound (E := fun _ : ℕ => E) S hc l hl
  obtain ⟨p,N,_,ht⟩ := SeparatedFields.bound (E := fun _ : Unit => E) (fun _ => T) hc l hl
  obtain ⟨V',_,hv'⟩ := ht () n a
  have e := T.zero_unique (T.zero_of_tail l a V' (N*(1+(n:ℝ))^p) hv') hv
  subst V'
  choose U hu using fun j => hs j n a
  refine ⟨U,fun j => T.inner_identify (S j) (f j) (h j) l a (U j)
    ((S j).zero_of_tail l a _ (M*(1+(n:ℝ))^r) (hu j).2),?_⟩
  apply equal_time_three_errors (M*(1+(n:ℝ))^r) (N*(1+(n:ℝ))^p)
    (A := fun j k v => E.read n ((S j).word timeLow l (2^(k+firstShell n)) (a.includeBand v)))
    (B := fun k v => E.read n (T.word timeLow l (2^(k+firstShell n)) (a.includeBand v)))
    (fun j => (hu j).2) hv'
  intro k
  obtain ⟨d,_,hd,he⟩ := (T.outer_product S f h hf l (2^(k+firstShell n))).external a
  exact ⟨d,hd,he⟩

theorem SeparatedFields.polynomial {P : Type*} {F : P → EnergyPieces D H}
    (W : ∀ w, SeparatedFields ι (F w) m C b) (hc : 0 ≤ C) (l : List ι) (hl : l.Nodup) :
    ∃ (r : ℕ) (M : ℝ), 0 ≤ M ∧ ∀ w (L : ℝ), 0 ≤ L →
      ∀ a : EnergyInput (F w) (⌊L⌋₊+1), ∃ U : H →L[ℂ] H,
        (W w).AtTimeZero l a U ∧ ∀ P : H →L[ℂ] H, ‖P‖ ≤ 1 →
        ‖P * U‖ ≤ M*(1+L)^r := by
  obtain ⟨r,N,hn,h⟩ := SeparatedFields.bound W hc l hl
  refine ⟨r,N*2^r,by positivity,?_⟩
  intro w L hL a
  obtain ⟨U,hu,ht⟩ := h w _ a
  refine ⟨U,(W w).zero_of_tail l a U (N*(1+((⌊L⌋₊+1:ℕ):ℝ))^r) ht,?_⟩
  intro P hp
  refine (norm_mul_le _ _).trans ((mul_le_of_le_one_left (norm_nonneg _) hp).trans
    (hu.trans ?_))
  rw [mul_assoc, ← mul_pow]
  refine mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) ?_ r) hn
  push_cast
  linarith [Nat.floor_le hL]

#print axioms XuGap.equal_time_three_errors
#print axioms XuGap.SeparatedFields.compact_limit
#print axioms XuGap.SeparatedFields.polynomial

end XuGap

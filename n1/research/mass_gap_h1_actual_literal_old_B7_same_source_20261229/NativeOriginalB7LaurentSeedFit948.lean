import XuGap.NativeOriginalB7LaurentSeed948

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped BigOperators ComplexConjugate Classical SchwartzMap FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7PhysicalAnnulus947
set_option maxHeartbeats 2000000
set_option synthInstance.maxHeartbeats 250000
variable {I V : Type} [AddCommGroup V] [Module ℂ V]
  (A₀ : SiteData I V) (s : ℕ → ℝ) (P₀ : Separated I V)
  (k : ℤ) (h : AnnularShape) (v y : V)
  {N : ℕ} (out : Fin N → V) (c : ℕ → Momentum → Fin N → ℂ)

/-- Fixed finite common Laurent seed: the original uniform scaled
point error on the true annulus, multiplied by the fixed cutoff
shape, implies actual old fit for every separated probe. -/
theorem nativeSeedFit
    (intC : ∀ n j, Integrable (fun x => h.val.val x * c n x j))
    (intH : Integrable h.val.val)
    (fits : ∀ i, ∀ᶠ n in atTop, siteFits A₀ i (s n))
    (δ : I → ℕ → ℝ)
    (hδ : ∀ i, Tendsto (δ i) atTop (𝓝 0))
    (bound : ∀ i, ∀ᶠ n in atTop, ∀ x,
      ‖((s n : ℂ)^4 * (s n : ℂ)^k) *
        (h.val.val x * (siteResponse A₀ i (s n) v y x -
          ∑ j, c n x j * P₀.eval i (out j)))‖ ≤ δ i n * ‖h.val.val x‖) :
    ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
      ∀ i, Tendsto (fun n => nativePhysicalRead A₀ s n
        (familyCutoffJet (fun n => (s n : ℂ)) k h) v y i - P₀.eval i (Y n)) atTop (𝓝 0) := by
  let E := Submodule.span ℂ (Set.range out)
  let Y : ℕ → E := fun n => ⟨nativeSeedValue s k h out c n,nativeSeedValue_mem s k h out c n⟩
  letI : FiniteDimensional ℂ E := FiniteDimensional.span_of_finite _ (Set.finite_range out)
  refine ⟨E,inferInstance,Y,?_⟩
  intro i
  refine squeeze_zero_norm' ?_ (show Tendsto (fun n => δ i n * ∫ x, ‖h.val.val x‖) atTop (𝓝 0) from by
    simpa using (hδ i).mul_const (∫ x, ‖h.val.val x‖))
  · filter_upwards [fits i,bound i] with n hn hb
    change ‖nativePhysicalRead A₀ s n (familyCutoffJet (fun n => (s n : ℂ)) k h) v y i -
      P₀.eval i (nativeSeedValue s k h out c n)‖ ≤ δ i n * ∫ x, ‖h.val.val x‖
    rw [nativeSeedRead A₀ s k h v y n i hn,nativeSeedValue_read s P₀ k h out c intC n i]
    have iR := shape_integrable h.property (response_diff hn v y)
    have iC : Integrable (fun x => h.val.val x * ∑ j, c n x j * P₀.eval i (out j)) := by
      simp_rw [Finset.mul_sum]
      apply integrable_finset_sum
      intro j _
      simpa only [mul_assoc] using (intC n j).mul_const (P₀.eval i (out j))
    rw [←mul_sub,←integral_sub iR iC,←integral_const_mul]
    simp_rw [←mul_sub]
    apply le_trans (norm_integral_le_integral_norm _)
    rw [←integral_const_mul]
    apply integral_mono_of_nonneg
    · exact ae_of_all _ (fun _=>norm_nonneg _)
    · exact intH.norm.const_mul _
    · exact ae_of_all _ hb

#print axioms XuGap.NativeSchwartz.nativeSeedFit
end XuGap.NativeSchwartz

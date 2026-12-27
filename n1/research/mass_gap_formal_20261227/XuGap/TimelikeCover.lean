import XuGap.TimelikeAlgebra

/-!
# Strict estimates on the full shell by the same finite angular subdivision
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

theorem strict_sum {Y : Type*} [NormedAddCommGroup Y] [NormedSpace ℂ Y]
    {ι : Type*} [Fintype ι] {f : ι → ℝ → Y} {j : ℝ} (c : ι → ℂ)
    (h : ∀ i, Tendsto (fun E => ‖f i E‖ / E^j) (𝓝[>] 0) (𝓝 0)) :
    Tendsto (fun E => ‖∑ i, c i • f i E‖ / E^j) (𝓝[>] 0) (𝓝 0) := by
  have h' (i : ι) : Tendsto (fun E => ‖c i • f i E‖ / E^j) (𝓝[>] 0) (𝓝 0) := by
    simp_rw [norm_smul,mul_div_assoc]
    simpa only [mul_zero] using (h i).const_mul ‖c i‖
  have b := tendsto_finset_sum Finset.univ (fun i _ => h' i)
  rw [Finset.sum_const_zero] at b
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds b ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with E he
    change 0 < E at he
    positivity
  filter_upwards [self_mem_nhdsWithin] with E he
  change 0 < E at he
  rw [← Finset.sum_div]
  exact div_le_div_of_nonneg_right (norm_sum_le _ _) (by positivity)

variable [CompleteSpace H] {P : ℝ → H →L[ℂ] H} {Ω : H} {m n : ℕ} {s j : ℝ}
    {A : ℝ → SpinSlots m n →ₗ[ℂ] Momentum → H →L[ℂ] H} {χ : CompactTransfer}

omit [CompleteSpace H] in
theorem timelike_angular (a : ∀ E, 0 < E → E ≤ 1 → ∀ X, RegularBand (A E X))
    (ho : 0 ∉ tsupport χ.f)
    (h : ∀ (g : CompactTransfer), tsupport g.f ⊆ tsupport χ.f → ∀ z : ℂ,
      (∀ k ∈ tsupport g.f, ⟪k,nullChart z⟫_ℝ ≠ 0) →
      Tendsto (fun E => ‖P E (shellRead g.test (s*E) (A E (extremal m n z)) Ω)‖ / E^(j+1))
        (𝓝[>] 0) (𝓝 0))
    (X : SpinSlots m n) :
    Tendsto (fun E => ‖P E (shellRead χ.test (s*E) (A E X) Ω)‖ / E^(j+1))
      (𝓝[>] 0) (𝓝 0) := by
  obtain ⟨r,g,S,hg,he⟩ := angular_cover m n χ ho
  choose c hc using fun i => (S i).spans X
  have h' (i : Fin r) (l : Fin (m*n)) :=
    h (g i) (fun _ hk => (hg i hk).1) ((S i).z l)
      (fun k hk => Set.mem_iInter.mp (hg i hk).2 l)
  have hs := strict_sum (fun _ : Fin r => (1:ℂ)) fun i => strict_sum (c i) (h' i)
  refine hs.congr' ?_
  filter_upwards [self_mem_nhdsWithin,mem_nhdsWithin_of_mem_nhds (gt_mem_nhds zero_lt_one)]
    with E hE hE'
  have ha := a E hE (le_of_lt hE')
  rw [shellRead_pieces (ha X) (s*E) χ g he,← vacuumRead_apply,map_sum]
  simp only [one_smul]
  congr 2
  apply Finset.sum_congr rfl
  intro i _
  have e := congrArg (spinRead (A E) ha (g i) (s*E)) (hc i)
  rw [map_sum] at e
  simp only [map_smul] at e
  change _ = vacuumRead (P E) Ω (spinRead (A E) ha (g i) (s*E) X)
  rw [← e,map_sum]
  simp only [map_smul,vacuumRead_apply]
  rfl

theorem timelike_odd_angular (a : ∀ E, 0 < E → E ≤ 1 → ∀ X, RegularBand (A E X))
    (ho : 0 ∉ tsupport χ.f)
    (h : ∀ z : ℂ, Nonempty (TimelikeOdd P Ω j (fun E => A E (extremal m n z))))
    (X : SpinSlots m n) (s : ℝ) :
    Tendsto (fun E => ‖P E (shellRead χ.test (s*E) (A E X) Ω)‖ / E^(j+1))
      (𝓝[>] 0) (𝓝 0) := by
  apply timelike_angular a ho
  intro g _ z _
  obtain ⟨u⟩ := h z
  exact u.shell (fun E hE hE' => a E hE hE' _) _ _

theorem timelike_even_angular (a : ∀ E, 0 < E → E ≤ 1 → ∀ X, RegularBand (A E X))
    (ho : 0 ∉ tsupport χ.f)
    (h : ∀ z : ℂ, Nonempty (TimelikeEven P Ω j (unitNull z) (fun E => A E (extremal m n z))))
    (X : SpinSlots m n) (hs : 0 < s) :
    Tendsto (fun E => ‖P E (shellRead χ.test (s*E) (A E X) Ω)‖ / E^(j+1))
      (𝓝[>] 0) (𝓝 0) := by
  apply timelike_angular a ho
  intro g _ z hz
  obtain ⟨u⟩ := h z
  exact u.shell (fun E hE hE' => a E hE hE' _) g
    (fun k hk => unitNull_nonzero (hz k hk)) hs

#print axioms XuGap.strict_sum
#print axioms XuGap.timelike_angular
#print axioms XuGap.timelike_odd_angular
#print axioms XuGap.timelike_even_angular

end XuGap

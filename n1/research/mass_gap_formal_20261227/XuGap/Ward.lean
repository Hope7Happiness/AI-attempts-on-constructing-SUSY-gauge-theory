import XuGap.RealBand
import XuGap.Spectrum
import Mathlib.MeasureTheory.Integral.Bochner.Basic

/-!
# Energy compression and the last translation Ward identity

All operators used here are bounded compressions or maps with a
bounded-energy input. No norm of an uncompressed field is assumed.
-/

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace
namespace XuGap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {ι : Type*} [Fintype ι] [Nonempty ι]

/-- The largest compressed component norm at a given energy. -/
def magnitude (D : ι → ℝ → H →L[ℂ] H) (E : ℝ) : ℝ :=
  Finset.univ.sup' Finset.univ_nonempty (fun i => ‖D i E‖)

theorem le_magnitude (D : ι → ℝ → H →L[ℂ] H) (E : ℝ) (i : ι) :
    ‖D i E‖ ≤ magnitude D E :=
  Finset.le_sup' (fun i => ‖D i E‖) (Finset.mem_univ i)

theorem magnitude_nonneg (D : ι → ℝ → H →L[ℂ] H) (E : ℝ) :
    0 ≤ magnitude D E := by
  obtain ⟨i⟩ := ‹Nonempty ι›
  exact (norm_nonneg _).trans (le_magnitude D E i)

theorem magnitude_zero (D : ι → ℝ → H →L[ℂ] H) (E : ℝ)
    (h : magnitude D E = 0) : ∀ i, D i E = 0 := by
  intro i
  exact norm_eq_zero.mp (le_antisymm ((le_magnitude D E i).trans h.le) (norm_nonneg _))

theorem compress_contracts (P A : H →L[ℂ] H) (hp : ‖P‖ ≤ 1) :
    ‖P.comp (A.comp P)‖ ≤ ‖A‖ := by
  have ha : ‖A.comp P‖ ≤ ‖A‖ := calc
    _ ≤ ‖A‖ * ‖P‖ := A.opNorm_comp_le P
    _ ≤ ‖A‖ * 1 := mul_le_mul_of_nonneg_left hp (norm_nonneg _)
    _ = _ := mul_one _
  calc
    _ ≤ ‖P‖ * ‖A.comp P‖ := P.opNorm_comp_le _
    _ ≤ 1 * ‖A‖ := mul_le_mul hp ha (norm_nonneg _) zero_le_one
    _ = _ := one_mul _

theorem magnitude_mono (D : ι → ℝ → H →L[ℂ] H) (P : ℝ → H →L[ℂ] H)
    (hnorm : ∀ x, 0 < x → ‖P x‖ ≤ 1)
    (restrict : ∀ i x y, 0 < x → x ≤ y → D i x = (P x).comp ((D i y).comp (P x)))
    {x y : ℝ} (hx : 0 < x) (hxy : x ≤ y) :
    magnitude D x ≤ magnitude D y := by
  refine (Finset.sup'_le_iff Finset.univ_nonempty _).mpr ?_
  intro i _
  rw [restrict i x y hx hxy]
  exact (compress_contracts (P x) (D i y) (hnorm x hx)).trans (le_magnitude D y i)

omit [Nonempty ι] in
/-- Vanishing of the low part of a smeared charge, in weak integral form.
The two translated test vectors already include all input and output projections. -/
theorem low_charge_zero {X : Type*} [MeasurableSpace X] (ν : Measure X)
    (D : ι → H →L[ℂ] H) (L : H →L[ℂ] H) (f : ι → X → ℂ)
    (u v : X → H → H)
    (smear : ∀ a b : H, ⟪a, L b⟫_ℂ =
      ∫ x, ∑ i : ι, f i x * ⟪u x a, D i (v x b)⟫_ℂ ∂ν)
    (zero : ∀ i, D i = 0) : L = 0 := by
  apply ContinuousLinearMap.ext
  intro b
  change L b = 0
  apply inner_self_eq_zero (𝕜 := ℂ) |>.mp
  rw [smear]
  simp [zero]

/-- Only the transfer across a fixed positive separation is left. -/
theorem recover_charge (P : H →L[ℂ] H) (L : ℕ → H →L[ℂ] H)
    (low : ∀ n, P.comp (L n) = 0)
    (high : Tendsto (fun n => ‖L n - P.comp (L n)‖) atTop (𝓝 0)) :
    ∀ v, Tendsto (fun n => L n v) atTop (𝓝 0) := by
  have hn : Tendsto (fun n => ‖L n‖) atTop (𝓝 0) := by simpa [low] using high
  intro v
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  have hh := hn.mul_const ‖v‖
  rw [zero_mul] at hh
  exact squeeze_zero (fun n => norm_nonneg _) (fun n => (L n).le_opNorm v) hh

/-- Apply the Ward identity to every compact local word. The threshold
for the identity may depend on the word and on the test vector. -/
theorem cyclic_ward {α : Type*} (Ω : H) (u : α → H)
    (Astar : α → H →L[ℂ] H) (HP : H →L[ℂ] H)
    (L Lstar : ℕ → H →L[ℂ] H)
    (cyclic : Dense (↑(Submodule.span ℂ (Set.range u)) : Set H))
    (ward : ∀ i v, ∀ᶠ n in atTop,
      ⟪v, HP (u i)⟫_ℂ = ⟪Lstar n v, u i⟫_ℂ - ⟪Astar i v, L n Ω⟫_ℂ)
    (hL : ∀ v, Tendsto (fun n => L n v) atTop (𝓝 0))
    (hLstar : ∀ v, Tendsto (fun n => Lstar n v) atTop (𝓝 0)) :
    HP = 0 := by
  refine ContinuousLinearMap.ext_on cyclic ?_
  rintro _ ⟨i,rfl⟩
  change HP (u i) = 0
  let v := HP (u i)
  have h : Tendsto (fun n => ⟪Lstar n v, u i⟫_ℂ - ⟪Astar i v, L n Ω⟫_ℂ)
      atTop (𝓝 (⟪(0 : H), u i⟫_ℂ - ⟪Astar i v, (0 : H)⟫_ℂ)) :=
    ((hLstar v).inner tendsto_const_nhds).sub (tendsto_const_nhds.inner (hL Ω))
  have hh := h.congr' (Filter.EventuallyEq.symm (ward i v))
  simp only [inner_zero_left, inner_zero_right, sub_zero] at hh
  exact (inner_self_eq_zero (𝕜 := ℂ)).mp (tendsto_nhds_unique tendsto_const_nhds hh)

/-- The vacuum sector conclusion of Xu (1.3). -/
theorem vacuum_range (Ω : H) (P HP : H →L[ℂ] H) (fixes : P Ω = Ω)
    (unique : ∀ v, HP v = 0 → P v ∈ Submodule.span ℂ ({Ω} : Set H))
    (vanish : HP = 0) :
    LinearMap.range P.toLinearMap = Submodule.span ℂ ({Ω} : Set H) := by
  apply le_antisymm
  · rintro _ ⟨v,rfl⟩
    exact unique v (by simp [vanish])
  · exact (Submodule.span_singleton_le_iff_mem Ω _).mpr ⟨Ω, fixes⟩

#print axioms XuGap.le_magnitude
#print axioms XuGap.magnitude_nonneg
#print axioms XuGap.magnitude_zero
#print axioms XuGap.compress_contracts
#print axioms XuGap.magnitude_mono
#print axioms XuGap.low_charge_zero
#print axioms XuGap.recover_charge
#print axioms XuGap.cyclic_ward
#print axioms XuGap.vacuum_range

end XuGap

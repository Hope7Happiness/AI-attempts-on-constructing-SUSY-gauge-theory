import D4Bridge.ExponentialSpace

/-! Select at most n actual scalar comparisons before seeing any of the n radial functions. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical

variable {n : ℕ} {ι : Type}

def channelMix (c : Fin n → ℝ → ℂ) : (Fin n → ℂ) →ₗ[ℂ] ℝ → ℂ where
  toFun a t := ∑ j, c j t * a j
  map_add' a b := by
    funext t
    simp only [Pi.add_apply,mul_add,Finset.sum_add_distrib]
  map_smul' b a := by
    funext t
    simp only [Pi.smul_apply,smul_eq_mul,RingHom.id_apply,Finset.mul_sum,mul_left_comm]

theorem select_channels (f : ι → Fin n → ℂ) :
    ∃ S : Finset ι, S.card ≤ n ∧ ∀ c : Fin n → ℝ → ℂ,
      (∀ i ∈ S, exponentialTail (channelMix c (f i))) →
        ∀ i, exponentialTail (channelMix c (f i)) := by
  obtain ⟨κ,a,_,hs,hi⟩ := exists_linearIndependent' ℂ f
  have : Finite κ := Cardinal.mk_lt_aleph0_iff.mp
    (lt_of_le_of_lt hi.cardinalMk_le_finrank (Cardinal.nat_lt_aleph0 _))
  letI := Fintype.ofFinite κ
  have hc : Fintype.card κ ≤ n := by simpa using hi.fintype_card_le_finrank
  refine ⟨Finset.univ.image a,Finset.card_image_le.trans
    ((Finset.card_univ (α := κ)).le.trans hc),?_⟩
  intro c h i
  have h₀ : Submodule.span ℂ (Set.range (f ∘ a)) ≤ exponentialSpace.comap (channelMix c) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨j,rfl⟩
    exact h _ (Finset.mem_image_of_mem a (Finset.mem_univ j))
  rw [hs] at h₀
  exact h₀ (Submodule.subset_span (Set.mem_range_self (f := f) i))

#print axioms XuGap.NativeSchwartz.channelMix
#print axioms XuGap.NativeSchwartz.select_channels
end XuGap.NativeSchwartz

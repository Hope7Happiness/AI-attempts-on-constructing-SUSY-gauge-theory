import D4Bridge.GraphLimit
import D4Bridge.DecayingSpan

/-! Pointwise exponential rates on a complete graph yield a joint rate on an open patch. No continuity in the logarithmic radius is required. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
theorem exponential_countable {f : ℝ → ℂ} (h : exponentialTail f) :
    ∃ n : ℕ, ∀ t ≥ (n:ℝ), ‖f t‖ ≤ (n:ℝ) * Real.exp (-graphRadius n*t) := by
  obtain ⟨b,δ,hd,hb⟩ := h
  obtain ⟨t₀,ht⟩ := eventually_atTop.mp hb
  obtain ⟨n,hn⟩ := exists_nat_ge (max b (max t₀ (1/δ)))
  obtain ⟨h₁,h₂,h₃⟩ := (show b ≤ (n:ℝ) ∧ t₀ ≤ (n:ℝ) ∧ 1/δ ≤ (n:ℝ) by
    simpa only [max_le_iff] using hn)
  have ha : graphRadius n ≤ δ := by
    rw [graphRadius,div_le_iff₀ (by positivity : 0 < (n:ℝ)+1)]
    rw [div_le_iff₀ hd] at h₃
    nlinarith
  refine ⟨n,?_⟩
  intro t he
  have h₀ : 0 ≤ t := (Nat.cast_nonneg n).trans he
  refine (ht t (h₂.trans he)).trans (mul_le_mul h₁ ?_ (Real.exp_pos _).le (Nat.cast_nonneg _))
  exact Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right (neg_le_neg ha) h₀)

theorem exponential_open {X : Type} [TopologicalSpace X] [BaireSpace X] [Nonempty X]
    (T : ℝ → X → ℂ) (ht : ∀ t, 0 ≤ t → Continuous (T t))
    (hx : ∀ x, exponentialTail (fun t => T t x)) :
    ∃ n : ℕ, (interior {x | ∀ t ≥ (n:ℝ),
      ‖T t x‖ ≤ (n:ℝ) * Real.exp (-graphRadius n*t)}).Nonempty := by
  apply nonempty_interior_of_iUnion_of_closed
  · intro n
    simp only [Set.setOf_forall]
    exact isClosed_iInter fun t => isClosed_iInter fun h =>
      isClosed_le (ht t ((Nat.cast_nonneg n).trans h)).norm continuous_const
  · exact Set.eq_univ_of_forall fun x => Set.mem_iUnion.mpr (exponential_countable (hx x))

#print axioms XuGap.NativeSchwartz.exponential_countable
#print axioms XuGap.NativeSchwartz.exponential_open
end XuGap.NativeSchwartz

import ClusterSampled
import Mathlib.MeasureTheory.Function.AEEqOfIntegral

/-!
# Central projections of the original vacuum

A single test on the global vacuum would give only an average. Here the
same operator acts on every central projection of that vacuum.
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

variable {S E : Type} [MeasurableSpace S] {μ : Measure S} [IsFiniteMeasure μ]
    [NormedAddCommGroup E] [NormedSpace ℂ E]
    {ξ : Set S → E} {R : ℕ → ℕ → E →L[ℂ] E} {ρ : ℕ → ℕ → S → ℝ}

theorem cluster_central {R : E →L[ℂ] E} {ρ : S → ℝ} {c : ℝ}
    (hR : ‖R‖ ≤ c)
    (mass : ∀ s, MeasurableSet s → ‖ξ s‖^2 = μ.real s)
    (hi : Integrable (fun x => (ρ x)^2) μ)
    (split : ∀ s, MeasurableSet s → ∫ x in s, (ρ x)^2 ∂μ = ‖R (ξ s)‖^2) :
    ∀ᵐ x ∂μ, ρ x ≤ c := by
  have hc := (norm_nonneg R).trans hR
  have b : (fun x => (ρ x)^2) ≤ᵐ[μ] (fun _ => c^2) := by
    apply ae_le_of_forall_setIntegral_le hi (integrable_const _)
    intro s hs _
    rw [split s hs,setIntegral_const,smul_eq_mul,← mass s hs,mul_comm,← mul_pow]
    exact pow_le_pow_left₀ (norm_nonneg _) ((R.le_opNorm _).trans
      (mul_le_mul_of_nonneg_right hR (norm_nonneg _))) 2
  filter_upwards [b] with x hx
  exact (le_abs_self (ρ x)).trans ((sq_le_sq.mp hx).trans_eq (abs_of_nonneg hc))

variable {grid : ℕ → clusterSphere × ℝ} {B σ ε d T : ℝ} {k : ℕ}

def clusterAmbient (μ : Measure S) (ξ : Set S → E) (grid : ℕ → clusterSphere × ℝ)
    (R : ℕ → ℕ → E →L[ℂ] E) (ρ : ℕ → ℕ → S → ℝ) (B σ ε d T : ℝ) (k : ℕ) : Prop :=
  ∀ j n : ℕ, T < (grid j).2 → 6 * (n:ℝ) < (grid j).2 →
    ‖R j n‖ ≤ B * Real.exp (-(n:ℝ)) ^ (-(k:ℝ)) *
      Real.exp (-(grid j).2) ^ (d+1-σ-ε) ∧
    Integrable (fun x => (ρ j n x)^2) μ ∧
    ∀ s, MeasurableSet s → ∫ x in s, (ρ j n x)^2 ∂μ = ‖R j n (ξ s)‖^2

theorem cluster_common (mass : ∀ s, MeasurableSet s → ‖ξ s‖^2 = μ.real s)
    (h : clusterAmbient μ ξ grid R ρ B σ ε d T k) :
    ∀ᵐ x ∂μ, ∀ j n : ℕ, T < (grid j).2 → 6 * (n:ℝ) < (grid j).2 →
      ρ j n x ≤ B * Real.exp ((1-(d+2-σ-ε))*(grid j).2 + (k:ℝ)*n) := by
  apply ae_all_iff.mpr
  intro j
  apply ae_all_iff.mpr
  intro n
  by_cases h₁ : T < (grid j).2
  · by_cases h₂ : 6 * (n:ℝ) < (grid j).2
    · obtain ⟨hR,hi,hs⟩ := h j n h₁ h₂
      filter_upwards [cluster_central hR mass hi hs] with x hx
      intro _ _
      refine hx.trans_eq ?_
      rw [← Real.exp_mul,← Real.exp_mul,mul_assoc,← Real.exp_add]
      ring_nf
    exact Eventually.of_forall fun _ _ h' => (h₂ h').elim
  exact Eventually.of_forall fun _ h' => (h₁ h').elim

#print axioms XuGap.EnergyUnits.cluster_central
#print axioms XuGap.EnergyUnits.cluster_common

end EnergyUnits
end XuGap

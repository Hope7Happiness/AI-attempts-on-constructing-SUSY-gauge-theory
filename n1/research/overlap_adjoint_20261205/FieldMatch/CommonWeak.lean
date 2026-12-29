import CommonReflected

/-!
# Testing the heat residual by real matrix entries in a countable dense set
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
    [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {ξ : Set S → E} {grid : ℕ → clusterSphere × ℝ}

def commonTrial (u v : E) : ℝ := 2 * (⟪u,v⟫_ℂ).re - ‖u‖^2

theorem common_trial (u v : E) : commonTrial u v = ‖v‖^2 - ‖u-v‖^2 := by
  rw [commonTrial,norm_sub_sq (𝕜 := ℂ)]
  change 2 * (⟪u,v⟫_ℂ).re - ‖u‖^2 = ‖v‖^2 -
    (‖u‖^2 - 2 * (⟪u,v⟫_ℂ).re + ‖v‖^2)
  ring

theorem common_trial_limit {f : ℕ → E} {v : E} {c : ℝ}
    (hc : 0 ≤ c) (hf : v ∈ closure (Set.range f))
    (h : ∀ i, commonTrial (f i) v ≤ c^2) : ‖v‖ ≤ c := by
  have sub : Set.range f ⊆ {x | ‖v‖^2 - ‖x-v‖^2 ≤ c^2} := by
    rintro _ ⟨i,rfl⟩
    simpa only [common_trial] using h i
  have cl : IsClosed {x | ‖v‖^2 - ‖x-v‖^2 ≤ c^2} :=
    isClosed_le (by fun_prop) continuous_const
  have le : ‖v‖^2 - ‖v-v‖^2 ≤ c^2 := closure_minimal sub cl hf
  exact (sq_le_sq₀ (norm_nonneg _) hc).mp (by simpa using le)

theorem common_weak {R : E →L[ℂ] E} {f : S → ℝ} {c : ℝ} (hR : ‖R‖ ≤ c)
    (mass : ∀ s, MeasurableSet s → ‖ξ s‖^2 = μ.real s) (hi : Integrable f μ)
    (hs : ∀ s, MeasurableSet s → ∃ z : E,
      (∫ x in s, f x ∂μ) ≤ commonTrial z (R (ξ s))) :
    ∀ᵐ x ∂μ, f x ≤ c^2 := by
  apply ae_le_of_forall_setIntegral_le hi (integrable_const _)
  intro s h _
  obtain ⟨z,e⟩ := hs s h
  refine e.trans ?_
  rw [setIntegral_const,smul_eq_mul,← mass s h,mul_comm,← mul_pow,common_trial]
  exact (sub_le_self _ (sq_nonneg _)).trans (pow_le_pow_left₀ (norm_nonneg _)
    ((R.le_opNorm _).trans (mul_le_mul_of_nonneg_right hR (norm_nonneg _))) 2)

#print axioms XuGap.EnergyUnits.common_trial
#print axioms XuGap.EnergyUnits.common_trial_limit
#print axioms XuGap.EnergyUnits.common_weak

end EnergyUnits
end XuGap

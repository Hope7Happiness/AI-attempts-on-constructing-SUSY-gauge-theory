import D4Bridge.ThermalUndo
noncomputable section
open scoped InnerProductSpace Classical
namespace XuGap.NativeSchwartz
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  (J : JointSpectrum H)

/-- Raise a fixed actual polynomial graph order using only the SAME
joint physical spectral reader. -/
theorem actualWeightedBuffer_raise (m k : ℕ) (v : H) :
    J.damp k (weightedBuffer J (m+k) v) = weightedBuffer J m v := by
  apply damping_injective J m
  rw [← ContinuousLinearMap.mul_apply,← J.damp_add,
    ← ContinuousLinearMap.mul_apply,damp_weighted,
    ← ContinuousLinearMap.mul_apply,damp_weighted]

def actualRaiseWitness (k : ℕ) (D : H →L[ℂ] H) : H →L[ℂ] H :=
  J.damp k * D * J.damp k

theorem actualRaiseWitness_cost (k : ℕ) (D : H →L[ℂ] H) :
    ‖actualRaiseWitness J k D‖ ≤ ‖D‖ := by
  unfold actualRaiseWitness
  calc
    ‖J.damp k * D * J.damp k‖ ≤ ‖J.damp k * D‖ * ‖J.damp k‖ := norm_mul_le _ _
    _ ≤ ‖J.damp k * D‖ := mul_le_of_le_one_right (norm_nonneg _) (J.damp_cost k)
    _ ≤ ‖J.damp k‖ * ‖D‖ := norm_mul_le _ _
    _ ≤ ‖D‖ := mul_le_of_le_one_left (norm_nonneg _) (J.damp_cost k)

theorem actualRaiseWitness_read (m k : ℕ) (D : H →L[ℂ] H) (u v : H) :
    ⟪weightedBuffer J (m+k) u,
      actualRaiseWitness J k D (weightedBuffer J (m+k) v)⟫_ℂ =
    ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ := by
  unfold actualRaiseWitness
  simp only [ContinuousLinearMap.mul_apply]
  rw [← damp_inner,actualWeightedBuffer_raise,actualWeightedBuffer_raise]

/-- The common graph order can be selected before any scale-dependent
witnesses for a fixed finite roster. No larger bound on any original
witness, no modified heat time, and no new spectrum. -/
theorem actualFiniteCommonEnergyOrder {ι : Type} [Fintype ι] (m : ι → ℕ) :
    ∃ M : ℕ, ∀ i : ι, ∀ D : H →L[ℂ] H, ∃ D' : H →L[ℂ] H,
      ‖D'‖ ≤ ‖D‖ ∧ ∀ u v : H,
      ⟪weightedBuffer J M u,D' (weightedBuffer J M v)⟫_ℂ =
        ⟪weightedBuffer J (m i) u,D (weightedBuffer J (m i) v)⟫_ℂ := by
  refine ⟨Finset.univ.sup m,fun i D => ?_⟩
  have h : m i ≤ Finset.univ.sup m := Finset.le_sup (Finset.mem_univ i)
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le h
  refine ⟨actualRaiseWitness J k D,actualRaiseWitness_cost J k D,fun u v=>?_⟩
  rw [hk]
  exact actualRaiseWitness_read J (m i) k D u v

#print axioms XuGap.NativeSchwartz.actualWeightedBuffer_raise
#print axioms XuGap.NativeSchwartz.actualRaiseWitness_cost
#print axioms XuGap.NativeSchwartz.actualRaiseWitness_read
#print axioms XuGap.NativeSchwartz.actualFiniteCommonEnergyOrder
end XuGap.NativeSchwartz

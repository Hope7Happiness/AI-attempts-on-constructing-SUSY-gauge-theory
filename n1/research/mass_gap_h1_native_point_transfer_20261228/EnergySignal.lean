import D4Bridge.WordEnergy

/-! Compare residuals of buffered word readings even when their energy orders and rates differ. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}

variable {f g : H → H → ℝ → ℕ → ℂ} {m k : ℕ} {b δ : ℝ}

def energySignal (Z : ContinuumSector J Λ ι) (m : ℕ) (b δ : ℝ)
    (f : H → H → ℝ → ℕ → ℂ) : Prop :=
  ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H, ‖D‖ ≤ b * Real.exp (-δ*t) ∧
    ∀ u ∈ exteriorWords Z, ∀ v ∈ exteriorWords Z,
      Tendsto (f u v t) atTop (𝓝 ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ)

omit [CompleteSpace H] in
theorem buffer_promote (J : JointSpectrum H) (m k : ℕ) (u : H) :
    J.damp k (weightedBuffer J (m+k) u) = weightedBuffer J m u := by
  apply damping_injective J m
  rw [← ContinuousLinearMap.mul_apply,← J.damp_add,← ContinuousLinearMap.mul_apply,
    damp_weighted,← ContinuousLinearMap.mul_apply,damp_weighted]

theorem energySignal.raise (h : energySignal Z m b δ f) (k : ℕ) :
    energySignal Z (m+k) b δ f := by
  filter_upwards [h] with t e
  obtain ⟨D,hd,hm⟩ := e
  refine ⟨(J.damp k).comp (D.comp (J.damp k)),
    (compress_contracts _ _ (J.damp_cost k)).trans hd,?_⟩
  intro u hu v hv
  rw [ContinuousLinearMap.comp_apply,ContinuousLinearMap.comp_apply,
    ← damp_inner,buffer_promote,buffer_promote]
  exact hm u hu v hv

theorem energySignal.weaken (h : energySignal Z m b δ f) {r : ℝ} (e : r ≤ δ) :
    energySignal Z m |b| r f := by
  filter_upwards [h,eventually_ge_atTop 0] with t h₁ ht
  obtain ⟨D,hd,hm⟩ := h₁
  exact ⟨D,hd.trans (mul_le_mul (le_abs_self b)
    (Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right (neg_le_neg e) ht))
    (Real.exp_pos _).le (abs_nonneg _)),hm⟩

theorem energySignal.add {a : ℝ} (h : energySignal Z m b δ f) (e : energySignal Z m a δ g) :
    energySignal Z m (b+a) δ (f+g) := by
  filter_upwards [h,e] with t h₁ h₂
  obtain ⟨D,hd,hm⟩ := h₁
  obtain ⟨E,he,hk⟩ := h₂
  refine ⟨D+E,?_,?_⟩
  · rw [add_mul]
    exact (norm_add_le _ _).trans (add_le_add hd he)
  intro u hu v hv
  rw [ContinuousLinearMap.add_apply,inner_add_right]
  exact (hm u hu v hv).add (hk u hu v hv)

#print axioms XuGap.NativeSchwartz.energySignal
#print axioms XuGap.NativeSchwartz.buffer_promote
#print axioms XuGap.NativeSchwartz.energySignal.raise
#print axioms XuGap.NativeSchwartz.energySignal.weaken
#print axioms XuGap.NativeSchwartz.energySignal.add
end XuGap.NativeSchwartz

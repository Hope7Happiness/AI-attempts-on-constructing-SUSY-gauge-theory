import D4Bridge.EnergySignal

/-! The decaying signals form a vector subspace. A common energy order follows by increasing the two individual orders. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}

variable {f g : H → H → ℝ → ℕ → ℂ} {m k : ℕ} {b δ : ℝ}

theorem energySignal.scale (h : energySignal Z m b δ f) (c : ℂ) :
    energySignal Z m (‖c‖*b) δ (c • f) := by
  filter_upwards [h] with t he
  obtain ⟨D,hd,hm⟩ := he
  refine ⟨c • D,?_,?_⟩
  · rw [mul_assoc]
    exact (_root_.norm_smul_le c D).trans (mul_le_mul_of_nonneg_left hd (norm_nonneg _))
  intro u hu v hv
  rw [ContinuousLinearMap.smul_apply,inner_smul_right]
  exact tendsto_const_nhds.mul (hm u hu v hv)

def energySignals (Z : ContinuumSector J Λ ι) : Submodule ℂ (H → H → ℝ → ℕ → ℂ) where
  carrier := {f | ∃ (m : ℕ) (b δ : ℝ), 0 < δ ∧ energySignal Z m b δ f}
  zero_mem' := by
    refine ⟨0,0,1,one_pos,Eventually.of_forall fun t => ⟨0,by simp,?_⟩⟩
    intro u _ v _
    simp
    exact tendsto_const_nhds
  add_mem' := by
    rintro f g ⟨m,b,δ,hd,h⟩ ⟨k,a,r,hr,e⟩
    have h₁ := (h.raise k).weaken (min_le_left δ r)
    have h₂ := (e.raise m).weaken (min_le_right δ r)
    rw [Nat.add_comm k m] at h₂
    exact ⟨m+k,|b|+|a|,min δ r,lt_min hd hr,h₁.add h₂⟩
  smul_mem' := by
    rintro c f ⟨m,b,δ,hd,h⟩
    exact ⟨m,‖c‖*b,δ,hd,h.scale c⟩

theorem signal_word {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} (C : MultipletChart Z F)
    (X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ) (K : ℝ → V) :
    (fun u v t j => X (J.buffered u) (J.buffered v) t j -
      C.point (K t) (J.buffered u) (J.buffered v)) ∈ energySignals Z ↔ wordEnergy C X K := by
  rfl

#print axioms XuGap.NativeSchwartz.energySignal.scale
#print axioms XuGap.NativeSchwartz.energySignals
#print axioms XuGap.NativeSchwartz.signal_word
end XuGap.NativeSchwartz

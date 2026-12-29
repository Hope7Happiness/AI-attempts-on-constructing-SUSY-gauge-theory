import D4Bridge.ThermalResidual

/-! The same short-distance remainder on individual buffered words recovers the original cut estimate, in both directions. The input bounds a single operator per separation and tests its entries only on individual words. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}


variable {M : ℝ → ℝ → H →L[ℂ] H} {K : ℝ → V}
variable {X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ}
def wordEnergy (C : MultipletChart Z F)
    (X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ) (K : ℝ → V) : Prop :=
  ∃ (m : ℕ) (b δ : ℝ), 0 < δ ∧ ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
    ‖D‖ ≤ b * Real.exp (-δ*t) ∧ ∀ u ∈ exteriorWords Z, ∀ v ∈ exteriorWords Z,
      Tendsto (fun j => X (J.buffered u) (J.buffered v) t j -
        C.point (K t) (J.buffered u) (J.buffered v)) atTop
          (𝓝 ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ)

theorem energy_cut (a : AnnularCuts J M)
    (e : ∀ u v t, matched (X u v t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ))
    (h : wordEnergy C X K) : CutRemainder C M K := by
  obtain ⟨m,b,δ,hd,h⟩ := h
  refine ⟨m,b,δ,hd,?_⟩
  filter_upwards [h,eventually_ge_atTop 0] with t he hp
  obtain ⟨D,hm,hw⟩ := he
  obtain ⟨P,hP⟩ := residual_heat a C K hp
  have eq : P = heatSandwich (weightedBuffer J m) D := by
    apply total_heat (S := exteriorWords Z) (T := exteriorWords Z) (exterior_dense Z)
      (exterior_dense Z)
    intro u hu v hv
    rw [heat_entry]
    exact tendsto_nhds_unique (hP u v)
      ((measured_match (thermal_match C K e t u v) _).mp (hw u hu v hv))
  rw [eq] at hP
  intro n
  rw [JointSpectrum.dampedCut,lowered_heat (a.residual hp) hP _ (by positivity)]
  exact (compress_contracts _ _ (J.cut_band _).contraction).trans hm

theorem energy_word (a : AnnularCuts J M)
    (e : ∀ u v t, matched (X u v t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ))
    (h : CutRemainder C M K) : wordEnergy C X K := by
  obtain ⟨m,b,δ,hd,h⟩ := h
  refine ⟨m,b,δ,hd,?_⟩
  filter_upwards [h,eventually_ge_atTop 0] with t he hp
  obtain ⟨D,hm,hw⟩ := (CoherentSlice.kernel_iff (a.residual hp)).mp he
  refine ⟨D,hm,fun u _ v _ => (measured_match (thermal_match C K e t u v) _).mpr ?_⟩
  simpa only [heat_entry] using heat_restore hw u v

theorem word_energy_iff (a : AnnularCuts J M)
    (e : ∀ u v t, matched (X u v t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ)) :
    wordEnergy C X K ↔ CutRemainder C M K :=
  ⟨energy_cut a e,energy_word a e⟩

#print axioms XuGap.NativeSchwartz.wordEnergy
#print axioms XuGap.NativeSchwartz.energy_cut
#print axioms XuGap.NativeSchwartz.energy_word
#print axioms XuGap.NativeSchwartz.word_energy_iff
end XuGap.NativeSchwartz

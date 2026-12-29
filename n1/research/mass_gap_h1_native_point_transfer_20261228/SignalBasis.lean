import D4Bridge.ReadingTiers

/-! Reconstruct locally integrable coefficients as fixed linear combinations of the original selected readings on a common tail. The zero-dimensional case is included. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {ι : Type} {n : ℕ}

def integrableSignals : Submodule ℂ (ℝ → ℂ) where
  carrier := {f | ∀ T : ℝ, 0 ≤ T → IntervalIntegrable f volume 0 T}
  zero_mem' := fun _ _ => (continuous_const (y := (0:ℂ))).intervalIntegrable _ _
  add_mem' := fun ha hb t ht => (ha t ht).add (hb t ht)
  smul_mem' := fun c _ ha t ht => (ha t ht).smul c

theorem signal_coordinates (Q : (Fin n → ℂ) →ₗ[ℂ] ℝ → ℂ) :
    Q = channelMix (fun j => Q (Pi.single j 1)) := by
  apply LinearMap.ext
  intro a
  funext t
  have ha : a = ∑ j : Fin n, a j • (Pi.single j 1 : Fin n → ℂ) := by
    funext i
    simp [Finset.sum_apply,Pi.single_apply]
  conv_lhs => rw [ha,map_sum]
  simp only [channelMix,map_smul,Finset.sum_apply,Pi.smul_apply,smul_eq_mul,
    LinearMap.coe_mk,AddHom.coe_mk]
  exact Finset.sum_congr rfl (fun _ _ => mul_comm _ _)

theorem interpolated_signals {f : ι → Fin n → ℂ} {r : ι → ℕ} (a : ReadingPlan f r)
    (g : ι → ℝ → ℂ)
    (h : ∀ i : a.rows, ∃ p ∈ integrableSignals, g (a.pick i) =ᶠ[atTop] p) :
    ∃ c : Fin n → ℝ → ℂ, (∀ j, c j ∈ integrableSignals) ∧
      ∀ i, interpolateReadings a g (f i) - channelMix c (f i) ∈ errorTier (r i) := by
  choose p hp e using h
  let V : (Fin n → ℂ) →ₗ[ℂ] ℝ → ℂ := (Finsupp.linearCombination ℂ p).comp a.coord
  have hv (x) : V x ∈ integrableSignals := by
    have hg : LinearMap.range (Finsupp.linearCombination ℂ p) ≤ integrableSignals := by
      rw [Finsupp.range_linearCombination]
      apply Submodule.span_le.mpr
      rintro _ ⟨j,rfl⟩
      exact hp j
    exact hg ⟨a.coord x,rfl⟩
  refine ⟨fun j => V (Pi.single j 1),fun _ => hv _,?_⟩
  rw [← signal_coordinates V]
  apply interpolation_transfer a g error_tier_mono V
  intro j
  have he : V (f (a.pick j)) = p j := by
    unfold V
    rw [a.source,LinearMap.comp_apply,a.single,Finsupp.linearCombination_single]
    exact one_smul _ _
  rw [he]
  exact zero_at_tail ((e j).mono fun t ht => sub_eq_zero.mpr ht) _

#print axioms XuGap.NativeSchwartz.integrableSignals
#print axioms XuGap.NativeSchwartz.signal_coordinates
#print axioms XuGap.NativeSchwartz.interpolated_signals
end XuGap.NativeSchwartz

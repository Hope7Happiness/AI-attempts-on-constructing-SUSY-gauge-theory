import D4Bridge.PanelPart
import D4Bridge.LinearRepair

/-! Passing a common finite part through a finite panel whose values approach a moving subspace representative. No bound on the representative is used. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {S I V : Type} [AddCommGroup V] [Module ℂ V] {P₀ : Separated I V}

theorem panel_eventual [Fintype S] (c : FinitePart) {Q : Submodule ℂ (S → ℂ)} {b : ℝ → S → ℂ}
    (hb : ∀ᶠ t in atTop, b t ∈ Q) : (fun i => c.value (fun t => b t i)) ∈ Q := by
  rw [subspace_test]
  intro f hf
  rw [← part_combination]
  exact c.limit (tendsto_const_nhds.congr' (hb.mono fun t ht => (hf _ ht).symm))

theorem panel_limit [Fintype S] (c : FinitePart) {Q : Submodule ℂ (S → ℂ)}
    {a b : ℝ → S → ℂ} (hb : ∀ᶠ t in atTop, b t ∈ Q)
    (e : ∀ i, Tendsto (fun t => a t i - b t i) atTop (𝓝 0)) :
    (fun i => c.value (fun t => a t i)) ∈ Q := by
  have h : (fun i => c.value (fun t => a t i)) = fun i => c.value (fun t => b t i) := by
    funext i
    rw [← sub_eq_zero,← map_sub]
    exact c.limit (e i)
  rw [h]
  exact panel_eventual c hb

theorem extend_reading (P₀ : Separated I V) (W : Submodule ℂ V) [FiniteDimensional ℂ W]
    (m : V →ₗ[ℂ] ℂ) :
    ∃ f : (sensors W P₀.eval → ℂ) →ₗ[ℂ] ℂ, ∀ x ∈ W, f (panel P₀ (sensors W P₀.eval) x) = m x := by
  obtain ⟨a,ha⟩ := sensor_repair W P₀.eval
  refine ⟨m.comp a,fun x hx => ?_⟩
  have h : x - a (panel P₀ (sensors W P₀.eval) x) = 0 :=
    P₀.detects fun i => ((ha x hx).2 i).trans (map_zero _).symm
  exact congrArg m (sub_eq_zero.mp h).symm

#print axioms XuGap.NativeSchwartz.panel_eventual
#print axioms XuGap.NativeSchwartz.panel_limit
#print axioms XuGap.NativeSchwartz.extend_reading
end XuGap.NativeSchwartz

import XuGap.SpinRay
import Mathlib.Topology.Instances.ENNReal.Lemmas

noncomputable section
open scoped Classical
namespace XuGap.NativeOriginalSpectatorSupports947

variable {T : Type*} (support : T → Set Momentum)

/-- The original exterior tests have pairwise separate fixed compact
supports, all a positive distance from the central origin. Empty words
and zero-supported factors are allowed. The witness radius depends
solely on tests, not the original homogeneous field labels. -/
def admitted (n : ℕ) (f : Fin n → T) : Prop :=
  (∀ j, IsCompact (support (f j))) ∧
  (∀ j k, j ≠ k → Disjoint (support (f j)) (support (f k))) ∧
  ∃ ρ : ℝ, 0 < ρ ∧ ∀ j z, z ∈ support (f j) → ρ ≤ ‖z‖

/-- Compact supports avoiding zero provide a positive finite common
radius. The proof uses the open complement of the finite union, not
a new quantitative analytic hypothesis. -/
theorem admitted_of_compact {n : ℕ} (f : Fin n → T)
    (hc : ∀ j, IsCompact (support (f j)))
    (hd : ∀ j k, j ≠ k → Disjoint (support (f j)) (support (f k)))
    (h0 : ∀ j, (0 : Momentum) ∉ support (f j)) :
    admitted support n f := by
  refine ⟨hc,hd,?_⟩
  have hClosed : IsClosed (⋃ j : Fin n, support (f j)) :=
    isClosed_iUnion_of_finite (fun j => (hc j).isClosed)
  have hz : (0 : Momentum) ∈ (⋃ j : Fin n, support (f j))ᶜ := by
    simp only [Set.mem_compl_iff,Set.mem_iUnion,not_exists]
    exact h0
  obtain ⟨ρ,hρ,hball⟩ := Metric.isOpen_iff.mp hClosed.isOpen_compl _ hz
  refine ⟨ρ,hρ,fun j z hj=>?_⟩
  by_contra hn
  have hmem : z ∈ Metric.ball (0 : Momentum) ρ := by
    simpa [Metric.mem_ball,dist_zero_right] using lt_of_not_ge hn
  have hnmem := hball hmem
  exact hnmem (Set.mem_iUnion.mpr ⟨j,hj⟩)

def radius (n : ℕ) (f : Fin n → T) : ℝ :=
  if h : admitted support n f then min 1 (Classical.choose h.2.2) else 1

theorem radius_pos {n : ℕ} {f : Fin n → T} (h : admitted support n f) :
    0 < radius support n f := by
  rw [radius,dif_pos h]
  exact lt_min (by norm_num) (Classical.choose_spec h.2.2).1

theorem radius_le_support {n : ℕ} {f : Fin n → T}
    (h : admitted support n f) (j : Fin n) (z : Momentum)
    (hz : z ∈ support (f j)) : radius support n f ≤ ‖z‖ := by
  rw [radius,dif_pos h]
  exact (min_le_right _ _).trans ((Classical.choose_spec h.2.2).2 j z hz)

#print axioms XuGap.NativeOriginalSpectatorSupports947.admitted_of_compact
#print axioms XuGap.NativeOriginalSpectatorSupports947.radius_pos
#print axioms XuGap.NativeOriginalSpectatorSupports947.radius_le_support
end XuGap.NativeOriginalSpectatorSupports947

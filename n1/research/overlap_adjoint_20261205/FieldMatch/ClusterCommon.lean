import ClusterCentral

/-!
# One full-measure set before choosing any of the fibre Hilbert spaces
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

variable {I : Type} [Countable I] {grid : ℕ → clusterSphere × ℝ}
    {B σ ε d T : I → ℝ} {k : I → ℕ}
    {R₀ : I → ℕ → ℕ → E →L[ℂ] E} {ρ₀ : I → ℕ → ℕ → S → ℝ}

theorem cluster_simultaneous (mass : ∀ s, MeasurableSet s → ‖ξ s‖^2 = μ.real s)
    (h : ∀ i, clusterAmbient μ ξ grid (R₀ i) (ρ₀ i) (B i) (σ i) (ε i) (d i) (T i) (k i)) :
    ∀ᵐ x ∂μ, ∀ i, ∀ j n : ℕ, T i < (grid j).2 → 6 * (n:ℝ) < (grid j).2 →
      ρ₀ i j n x ≤ B i * Real.exp ((1-(d i+2-σ i-ε i))*(grid j).2 + (k i:ℝ)*n) :=
  ae_all_iff.mpr fun i => cluster_common mass (h i)

theorem cluster_common_bound
    (mass : ∀ s, MeasurableSet s → ‖ξ s‖^2 = μ.real s)
    (h : ∀ i, ∃ (R : ℕ → ℕ → E →L[ℂ] E) (B σ ε d : ℝ) (k : ℕ),
      0 ≤ B ∧ σ+ε < d+2 ∧ clusterAmbient μ ξ grid R (ρ₀ i) B σ ε d (T i) k) :
    ∀ᵐ x ∂μ, ∀ i, ∃ (B β : ℝ) (k : ℕ), 0 ≤ B ∧ 0 < β ∧
      ∀ j n : ℕ, T i < (grid j).2 → 6 * (n:ℝ) < (grid j).2 →
        ρ₀ i j n x ≤ B * Real.exp ((1-β)*(grid j).2 + (k:ℝ)*n) := by
  choose R B σ ε d k hb he ha using h
  filter_upwards [cluster_simultaneous mass ha] with x hx
  exact fun i => ⟨_,_,_,hb i,by linarith [he i],hx i⟩

#print axioms XuGap.EnergyUnits.cluster_simultaneous
#print axioms XuGap.EnergyUnits.cluster_common_bound

end EnergyUnits
end XuGap

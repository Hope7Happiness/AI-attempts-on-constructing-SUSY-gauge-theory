import CommonWeak

/-!
# A single conull condition stated entirely on real scalar observations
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

variable {d : CommonPairs} {T : commonIndex d → ℝ}
    {entries : commonIndex d → ℕ → ℕ → ℕ → S → ℝ}

def commonAmbient (μ : Measure S) (ξ : Set S → E) (grid : ℕ → clusterSphere × ℝ)
    (T : ℝ) (entries : ℕ → ℕ → ℕ → S → ℝ) : Prop :=
  ∃ (B σ ε r : ℝ) (k : ℕ), 0 ≤ B ∧ σ+ε < r+2 ∧
    ∀ j n : ℕ, T < (grid j).2 → 6 * (n:ℝ) < (grid j).2 →
      ∃ R : E →L[ℂ] E,
        ‖R‖ ≤ B * Real.exp (-(n:ℝ)) ^ (-(k:ℝ)) * Real.exp (-(grid j).2) ^ (r+1-σ-ε) ∧
        ∀ l : ℕ, Integrable (entries j n l) μ ∧
          ∀ s, MeasurableSet s → ∃ z : E,
            (∫ x in s, entries j n l x ∂μ) = commonTrial z (R (ξ s))

def commonBounds (grid : ℕ → clusterSphere × ℝ) (T : ℝ) (entries : ℕ → ℕ → ℕ → ℝ) : Prop :=
  ∃ (B β : ℝ) (k : ℕ), 0 ≤ B ∧ 0 < β ∧
    ∀ j n : ℕ, T < (grid j).2 → 6 * (n:ℝ) < (grid j).2 →
      ∀ l, entries j n l ≤ (B * Real.exp ((1-β)*(grid j).2 + (k:ℝ)*n))^2

theorem common_central {T : ℝ} {f : ℕ → ℕ → ℕ → S → ℝ}
    (mass : ∀ s, MeasurableSet s → ‖ξ s‖^2 = μ.real s)
    (h : commonAmbient μ ξ grid T f) :
    ∀ᵐ x ∂μ, commonBounds grid T (fun j n l => f j n l x) := by
  obtain ⟨B,σ,ε,r,k,hB,hσ,h⟩ := h
  have point (j n l : ℕ) : ∀ᵐ x ∂μ, T < (grid j).2 → 6 * (n:ℝ) < (grid j).2 →
      f j n l x ≤ (B * Real.exp ((1-(r+2-σ-ε))*(grid j).2 + (k:ℝ)*n))^2 := by
    by_cases ht : T < (grid j).2
    · by_cases hn : 6 * (n:ℝ) < (grid j).2
      · obtain ⟨R,hr,e⟩ := h j n ht hn
        obtain ⟨hi,hm⟩ := e l
        refine (common_weak hr mass hi (fun s hs => ?_)).mono ?_
        · obtain ⟨z,hz⟩ := hm s hs
          exact ⟨z,hz.le⟩
        intro x hx _ _
        refine hx.trans_eq ?_
        rw [← Real.exp_mul,← Real.exp_mul,mul_assoc,← Real.exp_add]
        ring_nf
      exact Eventually.of_forall fun _ _ h' => (hn h').elim
    exact Eventually.of_forall fun _ h' => (ht h').elim
  filter_upwards [ae_all_iff.mpr (fun j => ae_all_iff.mpr (fun n =>
    ae_all_iff.mpr (point j n)))] with x hx
  exact ⟨B,r+2-σ-ε,k,hB,by linarith,fun j n hj hn l => hx j n l hj hn⟩

def commonSector (d : CommonPairs) (grid : ℕ → clusterSphere × ℝ)
    (T : commonIndex d → ℝ) (entries : commonIndex d → ℕ → ℕ → ℕ → S → ℝ) (x : S) : Prop :=
  ∀ i, commonBounds grid (T i) (fun j n l => entries i j n l x)

theorem common_sectors (mass : ∀ s, MeasurableSet s → ‖ξ s‖^2 = μ.real s)
    (h : ∀ i, commonAmbient μ ξ grid (T i) (entries i)) :
    ∀ᵐ x ∂μ, commonSector d grid T entries x :=
  ae_all_iff.mpr fun i => common_central mass (h i)

#print axioms XuGap.EnergyUnits.common_central
#print axioms XuGap.EnergyUnits.common_sectors

end EnergyUnits
end XuGap

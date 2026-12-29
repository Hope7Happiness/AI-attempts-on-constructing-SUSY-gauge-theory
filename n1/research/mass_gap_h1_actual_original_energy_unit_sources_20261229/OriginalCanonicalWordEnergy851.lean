import XuGap.OriginalCanonicalCoefficientTable851
import XuGap.NativeOriginalWordEnergySurface947

noncomputable section
open Filter Topology MeasureTheory Set Metric
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
open NativeSchwartz
attribute [local instance] sphere_compact angularHilbert_finite angularProbability_prob
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    (C:MultipletChart Z F)

theorem originalCanonicalWordEnergy {q d k m:ℕ}
    (out:Fin k→V) (coeff:OriginalCoeffIndex d q k→ℝ→ℂ)
    (w:V→ₗ[ℂ]SlotSpace q) (a b:V) (ω:UnitSphere₃) (hw:ω.val 0=0) (δ Bnd:ℝ)
    (hWord:∀ᶠ t in atTop,∃ D:H→L[ℂ]H,‖D‖≤Bnd*Real.exp (-δ*t) ∧
        ∀ u∈exteriorWords Z,∀ v∈exteriorWords Z,
          Tendsto (fun j=>fullLineObservation C (actual_half_sites_distinct hw) a b t
            (J.buffered u) (J.buffered v) j -
            C.point (∑ j:OriginalCoeffIndex d q k,coeff j t • indexedMonomial d j.1 ω •
            w a j.2.1 • w b j.2.2.1 • out j.2.2.2) (J.buffered u) (J.buffered v))
              atTop (𝓝 ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ)) :
    ∀ᶠ t in atTop,∃ D:H→L[ℂ]H,‖D‖≤Bnd*Real.exp (-δ*t) ∧
        ∀ u∈exteriorWords Z,∀ v∈exteriorWords Z,
          Tendsto (fun j=>fullLineObservation C (actual_half_sites_distinct hw) a b t
            (J.buffered u) (J.buffered v) j -
            C.point (((originalCoefficientTable out coeff).extend w).value a b (sphereInput d ω) t)
              (J.buffered u) (J.buffered v))
              atTop (𝓝 ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ) := by
  simp_rw [originalCoefficientTable_read]
  exact hWord

#print axioms XuGap.originalCanonicalWordEnergy
end XuGap

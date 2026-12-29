import XuGap.OriginalCanonicalCoefficientTable851
import XuGap.ActualTaggedOriginalEnergyUnit851

noncomputable section
open Filter Topology MeasureTheory Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact angularHilbert_finite angularProbability_prob
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    (C:MultipletChart Z F)

theorem originalCanonicalEnergyRaw {q d k m:ℕ}
    (out:Fin k→V) (coeff:OriginalCoeffIndex d q k→ℝ→ℂ)
    (w:V→ₗ[ℂ]SlotSpace q) (a b:V) (ω:UnitSphere₃) (δ Bnd:ℝ)
    (read:ℝ→J.resolution.smooth→J.resolution.smooth→ℂ)
    (hEnergy:∀ᶠ t in atTop,∃ D:H→L[ℂ]H,‖D‖≤Bnd*Real.exp (-δ*t) ∧
        ∀ c,0<c→∀ u v:H,
          read t ((J.input c).includeBand u) ((J.input c).includeBand v) =
          C.point (∑ j:OriginalCoeffIndex d q k,coeff j t • indexedMonomial d j.1 ω •
            w a j.2.1 • w b j.2.2.1 • out j.2.2.2)
              ((J.input c).includeBand u) ((J.input c).includeBand v) +
            ⟪J.powerCut m c u,D (J.powerCut m c v)⟫_ℂ) :
    ∀ᶠ t in atTop,∃ D:H→L[ℂ]H,‖D‖≤Bnd*Real.exp (-δ*t) ∧
        ∀ c,0<c→∀ u v:H,
          read t ((J.input c).includeBand u) ((J.input c).includeBand v) =
          C.point (((originalCoefficientTable out coeff).extend w).value a b (sphereInput d ω) t)
              ((J.input c).includeBand u) ((J.input c).includeBand v) +
            ⟪J.powerCut m c u,D (J.powerCut m c v)⟫_ℂ := by
  simp_rw [originalCoefficientTable_read]
  exact hEnergy

#print axioms XuGap.originalCanonicalEnergyRaw
end XuGap

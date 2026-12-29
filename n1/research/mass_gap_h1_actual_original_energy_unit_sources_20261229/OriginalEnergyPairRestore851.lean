import XuGap.OriginalEnergyMatrixRestore851
import XuGap.LineWords
import XuGap.ActualFaithfulScalarAnchors

/-! The original analytic boundary reader is evaluated on the same
physical ordered pair as the actual chart, at half-unit directions.
The local coefficient is the original table value, not a second fit. -/
noncomputable section
open Filter Topology
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
section Generic
variable {V τ H Λ ι : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {S : JointSpectrum H}
    {Z : ContinuumSector S Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)

theorem originalEnergy_pair_restore
    (x : Spatial) (a b : V) (K : ℝ → V)
    (read : ℝ → S.resolution.smooth → S.resolution.smooth → ℂ)
    (hRead : ∀ t c, 0 < c → ∀ u v : H,
      ⟪u,C.linePair physicalUnit x (-x) a b (Real.exp (-t)) c v⟫_ℂ =
        read t ((S.input c).includeBand u) ((S.input c).includeBand v))
    {m : ℕ} {B δ : ℝ}
    (hE : ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
      ‖D‖ ≤ B * Real.exp (-δ*t) ∧
      ∀ c, 0 < c → ∀ u v : H,
        read t ((S.input c).includeBand u) ((S.input c).includeBand v) =
          C.point (K t) ((S.input c).includeBand u) ((S.input c).includeBand v) +
          ⟪S.powerCut m c u, D (S.powerCut m c v)⟫_ℂ) :
    ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
      ‖D‖ ≤ B * Real.exp (-δ*t) ∧
      ∀ c, 0 < c →
        C.linePair physicalUnit x (-x) a b (Real.exp (-t)) c =
          C.full (K t) c + S.restore m D c :=
  originalEnergy_matrix_restore S C
    (fun c t => C.linePair physicalUnit x (-x) a b (Real.exp t) c) K read hRead hE
end Generic

variable {H W L : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L]
  {S : JointSpectrum H} (Z : ContinuumSector S L (Bool×W))
  (K : ActualOperators8Labels Z.fields) (A : ActualFreeFZAnchors Z.fields)
  (R : OriginalRealCompactTest → Bool → W →ₗ[ℂ] Module.End ℂ S.resolution.smooth)
  (read : ∀ f p w,R f p w=(Z.fields.smear (p,w) f.val).act)
  (hTag : ∀ i,Z.fields.parity i=i.1)

/-- Direct source specialization to the same literal chart as A2,
without an arbitrary independent pair map or normalizer. -/
def actualTagged_originalEnergy_pair_restore :=
  @originalEnergy_pair_restore
    (ActualFaithfulFieldSpace Z.fields K A) OriginalRealCompactTest H L (Bool×W)
    _ _ _ _ _ _ _ S Z (actualFaithfulPointMultiplet Z.fields K A)
    (actualFaithfulChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read))

#print axioms XuGap.originalEnergy_pair_restore
#print axioms XuGap.actualTagged_originalEnergy_pair_restore
end XuGap

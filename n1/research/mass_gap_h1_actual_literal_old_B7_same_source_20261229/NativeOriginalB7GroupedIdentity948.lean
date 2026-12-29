import XuGap.NativeOriginalB7GroupedBasis948
import XuGap.NativeOriginalB7WilsonRegroupIdentity947

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact angularHilbert_finite
variable {V τ H Λ ι I : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F} [MeasurableSpace Λ]
    {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R) (W : PointRotation (F.rightHook.q (spinUnit 1)))
    {d q k : ℕ} (K : OrbitalLift (cartesianModes d) B)
    (out : Fin k → V) (w : V →ₗ[ℂ] SlotSpace q)
    (c : OriginalCoeffIndex d q k → ℝ → ℂ)
    (hCov : ∀ t, (fun j => c j t) ∈ nativeCovariantCoordinates P W K out w)
    (P₀ : Separated I V) (fp : FinitePart) (s l : V)

include P₀ in
/-- The regrouped table has the literal original finite part, using
the same separating physical probes and no change of radial germ. -/
theorem nativeGroupedCoefficientTable_collision :
    ((nativeGroupedCoefficientTable P W K out w c hCov).extend w).collision fp s =
      ((originalCoefficientTable out c).extend w).collision fp s := by
  exact nativeWilsonCollision_same P₀ fp _ _ s
    (nativeGroupedCoefficientTable_value P W K out w c hCov (1,0) s s)

/-- Preserve the actual physical scalar source, unit and nonzero
certificate, rather than asserting a separate grouped Wilson identity. -/
def nativeGroupedWilsonIdentity
    (X : WilsonIdentity R ((originalCoefficientTable out c).extend w) fp s l) :
    WilsonIdentity R ((nativeGroupedCoefficientTable P W K out w c hCov).extend w) fp s l :=
  nativeWilsonIdentity_same P₀ fp _ _ s X
    (fun t => (nativeGroupedCoefficientTable_value P W K out w c hCov (1,0) s s t).symm)

#print axioms XuGap.nativeGroupedCoefficientTable_collision
#print axioms XuGap.nativeGroupedWilsonIdentity
end XuGap

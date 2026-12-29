import XuGap.OriginalAngularCollisionMoments851
import XuGap.MomentExpansion
import XuGap.AngleMatch
import XuGap.OrderedCurl
import XuGap.ActualTaggedScalarSource

/-! Original separated exterior Ward tests and original Euclidean
scalar error produce the exact ordered angular displacement and
finite part on the same tagged A2 chart. No independently assumed
CollisionList, OrderedOPE, angular derivative of R, or angular
primitive is chosen. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact
set_option maxHeartbeats 1000000
section General
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    {P : PointParity R} (Y : SpecialTensor R) (s : V)
variable {I : Type} (P₀ : Separated I V) (A₀ : SiteData I V)
variable {G : SphereFlows PlanePair} {ρ : SphereLaw}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [IsProbabilityMeasure ρ.μ]
    (A : AngleModes ρ G E) (N : ModePolynomial A) (O : WilsonTable E V)
    (Q : Submodule ℂ V) (mem : CollisionSpace Y s Q)
    (axes : G.coordinate)
    (raw : ∀ (v w : V), v ∈ Q → w ∈ Q → ∀ k : I, ∃ C δ : ℝ,
      0 ≤ C ∧ 0 < δ ∧ ∀ᶠ t in atTop, ∀ᵐ ω : UnitSphere₃ ∂ρ.μ,
        ‖A₀.obs k (relativeSite t ω.val) v w -
          P₀.eval k (O.value v w (1,A.eval ω) t)‖ ≤ C * Real.exp (-δ*t))

def originalAngular_orderedFromRaw : OrderedOPE Y A O P₀ A₀.angular s :=
  CollisionList.ordered axes
    (originalAngular_collisionMoments Y s Q P₀ A₀ A O N mem raw)

variable {l : V} (src : ScalarSource C s l) (T₀ : SeparatedTests P P₀ A₀)

include src T₀ in
theorem originalAngular_displacementFromRaw
    {u : WeylPair} (hu : spinRay u 0=1) (fp : FinitePart) (ω : UnitSphere₃) :
    let e := originalAngular_orderedFromRaw C Y s P₀ A₀ A N O Q mem axes raw
    (e.current u).word.part fp (A.eval ω) =
      F.nullD u ((A.column e.vector).N.linear fp (A.eval ω)
        (A.column e.vector).test (A.column e.vector).reads (conj u)) +
      F.rightHook.q (oppositeColumn u) ((e.primitive u).word.part fp (A.eval ω)) := by
  let e := originalAngular_orderedFromRaw C Y s P₀ A₀ A N O Q mem axes raw
  exact T₀.ward.local_displacement A Y src hu
    (T₀.translation G ρ) e.vector (e.current u) (e.primitive u) fp ω
end General

#print axioms XuGap.originalAngular_orderedFromRaw
#print axioms XuGap.originalAngular_displacementFromRaw
end XuGap

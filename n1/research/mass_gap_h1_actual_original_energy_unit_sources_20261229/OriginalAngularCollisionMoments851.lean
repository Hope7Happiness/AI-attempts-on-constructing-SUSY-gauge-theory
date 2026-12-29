import XuGap.OriginalAngularPowerError851
import XuGap.CollisionWindow

/-! From the original fixed finite actual field window and original
Euclidean AE scalar remainder, construct exactly the collision moments
used by the official angular displacement proof. This uses the actual
finite field membership and all physical pair orders, not an independently
assumed CollisionList or a fitted angular derivative. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (Y : SpecialTensor R) (s : V) (Q : Submodule ℂ V)
variable {I : Type} (P₀ : Separated I V) (A₀ : SiteData I V)
variable {G : SphereFlows PlanePair} {ρ : SphereLaw}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (A : AngleModes ρ G E) (O : WilsonTable E V)

theorem originalAngular_collisionPowerError [IsProbabilityMeasure ρ.μ]
    (mem : CollisionSpace Y s Q)
    (raw : ∀ (v w : V), v ∈ Q → w ∈ Q → ∀ k : I, ∃ C δ : ℝ,
      0 ≤ C ∧ 0 < δ ∧ ∀ᶠ t in atTop, ∀ᵐ ω : UnitSphere₃ ∂ρ.μ,
        ‖A₀.obs k (relativeSite t ω.val) v w -
          P₀.eval k (O.value v w (1,A.eval ω) t)‖ ≤ C * Real.exp (-δ*t)) :
    CollisionList Y s (SiteData.powerError P₀ A₀ A O) := by
  apply mem.list.map
  intro b v w h
  exact originalAngular_powerError A P₀ A₀ O b v w (raw v w h.1 h.2)

variable [FiniteDimensional ℂ E]
theorem originalAngular_collisionMoments [IsProbabilityMeasure ρ.μ]
    (N : ModePolynomial A) (mem : CollisionSpace Y s Q)
    (raw : ∀ (v w : V), v ∈ Q → w ∈ Q → ∀ k : I, ∃ C δ : ℝ,
      0 ≤ C ∧ 0 < δ ∧ ∀ᶠ t in atTop, ∀ᵐ ω : UnitSphere₃ ∂ρ.μ,
        ‖A₀.obs k (relativeSite t ω.val) v w -
          P₀.eval k (O.value v w (1,A.eval ω) t)‖ ≤ C * Real.exp (-δ*t)) :
    CollisionList Y s (SiteData.moments P₀ A₀ N O) :=
  CollisionList.moments N (originalAngular_collisionPowerError Y s Q P₀ A₀ A O mem raw)

#print axioms XuGap.originalAngular_collisionPowerError
#print axioms XuGap.originalAngular_collisionMoments
end XuGap

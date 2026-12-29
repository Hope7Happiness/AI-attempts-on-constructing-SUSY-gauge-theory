import XuGap.NativeOriginalB7DottedDecomposition947
import XuGap.NativeOriginalB7MeanWord947
import XuGap.NativeOriginalB7Collision947
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} (Y : SpecialTensor R)
    (p₀ : ∀ i j, C.HasParity false (F.J i j))
attribute [local instance] sphere_compact
variable {α : Type} {ρ : SphereLaw} {flows : SphereFlows α}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [Fintype α] {A : AngleModes ρ flows E}
    {I : Type} {P₀ : Separated I V} {L : I → ℝ → SpherePair V}
    {O : WilsonTable E V} {s one : V} {fp : FinitePart}
variable (d : OrderedOPE Y A O P₀ L s)
variable {P : PointParity R} {W : PointRotation (F.rightHook.q (spinUnit 1))}
    {K₀ : OrbitalLift A B} (H₀ : WilsonAction P W K₀ O)
    (h : R.Weights) {D : LeftCasimir P W} (D₀ : DottedContent D)
variable (X : ChiralProduct P W s one d.average.word fp)
variable {E₁ E₂ : Type} [NormedAddCommGroup E₁] [InnerProductSpace ℂ E₁]
    [FiniteDimensional ℂ E₁] [NormedAddCommGroup E₂] [InnerProductSpace ℂ E₂]
    [FiniteDimensional ℂ E₂]
variable (Δ : AngularExpansion UnitSphere₃ E₁ E₂) (ω : UnitSphere₃)
variable (G : GradientOPE C s (halfSite ω) P₀ E₂)

/-- Final original collision before choosing rays. The newer
physical gradient is definitionally the SAME old B1 gradient,
with one actual primitive and exact common ordered mean. -/
def nativeOriginalB7FromOrdered :
    CommonCollision (nativeOriginalOldSpinMultiplet Y p₀)
      (G.data h D₀ X Δ ω) fp one (C.mean s) :=
  nativeOriginalB7Collision G (D₀.spin h) ω Y p₀ (X.root h D₀)
    (nativeOriginalMeanExpansion Y p₀ d H₀ X.scalar)
    (nativeOriginalB7DottedDecomposition Y p₀ h D₀ X)

omit [FiniteDimensional ℂ E₁] [FiniteDimensional ℂ E₂] in
theorem nativeOriginalB7FromOrdered_words (u : WeylPair) :
    (nativeOriginalB7FromOrdered Y p₀ d H₀ h D₀ X Δ ω G).U.word (conj u) =
      fun i => (d.component u i).word :=
  nativeOriginalMeanExpansion_words Y p₀ d H₀ X.scalar u

#print axioms XuGap.nativeOriginalB7FromOrdered
#print axioms XuGap.nativeOriginalB7FromOrdered_words
end XuGap

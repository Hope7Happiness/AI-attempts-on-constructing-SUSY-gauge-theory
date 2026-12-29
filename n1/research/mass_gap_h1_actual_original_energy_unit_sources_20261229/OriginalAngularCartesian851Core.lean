import XuGap.OriginalAngularDisplacement851
import XuGap.CartesianTable
import XuGap.SlotTable

/-! Bind the concrete finite Cartesian angular modes, original signed
exterior Ward tests, and same unshifted scalar to the literal tagged
A2 chart. The original raw Euclidean remainder supplies all collision
moments; no independently assumed angular word or derivative. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact angularHilbert_finite angularProbability_prob
set_option maxHeartbeats 1000000
section General
variable {V τ H Λ ι : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F) {s l : V}
    (src : ScalarSource C s l)
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (Y : SpecialTensor R) (P : PointParity R)

def originalAngular_cartesianFromRaw
    {I : Type} (P₀ : Separated I V) (A₀ : SiteData I V)
    {tb : TensorBasis V} {d q : ℕ} (T : TensorWindow tb q)
    (O : SlotTable (AngularHilbert d) V q)
    (mem : CollisionSpace Y s (LinearMap.range T.restore))
    (sums : SiteSum P₀ A₀)
    (undotted : ∀ i,SiteWard P₀ A₀ (F.Q i) P.sign)
    (dotted : ∀ i,SiteWard P₀ A₀ (F.bar i) P.sign)
    (position : A₀.positionLaw (fun j => F.vectorEnd (euclidAxis j)))
    (raw : ∀ (v w : V), v∈LinearMap.range T.restore → w∈LinearMap.range T.restore →
      ∀ k : I, ∃ C δ : ℝ, 0 ≤ C ∧ 0 < δ ∧ ∀ᶠ t in atTop,
      ∀ᵐ ω : UnitSphere₃ ∂angularProbability,
        ‖A₀.obs k (relativeSite t ω.val) v w -
          P₀.eval k ((O.extend T.read).value v w (1,(cartesianModes d).eval ω) t)‖ ≤
          C * Real.exp (-δ*t)) :=
  letI : IsProbabilityMeasure uniformAngle.μ := angularProbability_prob
  fun {u : WeylPair} (hu : spinRay u 0 = 1) (fp : FinitePart) (ω : UnitSphere₃) =>
  originalAngular_displacementFromRaw C Y s P₀ A₀ (cartesianModes d)
    (cartesianTable d) (O.extend T.read) (LinearMap.range T.restore) mem
    euclideanFlows_axes raw src (⟨sums,undotted,dotted,position⟩ : SeparatedTests P P₀ A₀)
    hu fp ω
end General

#print axioms XuGap.originalAngular_cartesianFromRaw
end XuGap

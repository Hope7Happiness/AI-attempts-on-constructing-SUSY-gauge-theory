import D4Bridge.EnergySurface
import D4Bridge.SparseGap

/-! Consistency of the scalar response rows also characterizes a common table with individual exterior-word energy bounds. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped InnerProductSpace ComplexConjugate ENNReal Classical


variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {B₀ : TensorBasis V} {R : PointLorentz C B}
    {P : PointParity R} {Y : SpecialTensor R}
open scoped TensorProduct
variable {l : V}
variable {d n : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V}
    {D : LocalShapes V d n} {s : V}

variable {q : SignalRow n → Prop} {c : Fin n → ℝ → ℂ}

theorem word_sparse (T : CapLift Z.action) (src : ScalarSource C s l) :
    sparseReadings (physicalRows D P B₀ Y s P₀ A₀) ↔
      ∃ f : Fin n → ℝ → ℂ, channelTests P B₀ Y s P₀ (shapeTable D f) ∧
        observedMoments Y s P₀ A₀ (shapeTable D f) ∧
        surfaceProbes (wordEnergy C) Y (cartesianModes d) (shapeTable D f) s := by
  rw [physical_criterion T src]
  exact exists_congr fun _ => and_congr_right fun _ => and_congr_right fun _ =>
    (probes_iff T src P).trans (energy_surface T src P).symm

#print axioms XuGap.NativeSchwartz.word_sparse
end XuGap.NativeSchwartz

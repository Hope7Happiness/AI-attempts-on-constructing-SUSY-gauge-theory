import D4Bridge.SurfaceSignals
import D4Bridge.MeasuredRows

/-! A common coefficient curve exists exactly when sparse linear relations respect the precision of each physical observation. -/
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

def physicalRows (D : LocalShapes V d n) (P : PointParity R) (K : TensorBasis V)
    (Y : SpecialTensor R) (s : V) (P₀ : Separated I V) (A₀ : SiteData I V) :=
  spinSignalRows D P K Y s P₀ ∪ angleRows D Y s P₀ A₀ ∪ radialRows D Y s

theorem usable_physical (T : CapLift Z.action) (src : ScalarSource C s l) :
    ∀ x ∈ physicalRows D P B₀ Y s P₀ A₀, usableRow x := by
  rw [physicalRows,reading_union,reading_union]
  refine ⟨⟨usable_spin,?_⟩,usable_surfaces T src P⟩
  rw [all_angles]
  exact fun _ _ _ _ _ _ => usable_angular _ _ _ _ _ _ _ _

theorem physical_criterion (T : CapLift Z.action) (src : ScalarSource C s l) :
    sparseReadings (physicalRows D P B₀ Y s P₀ A₀) ↔
      ∃ f : Fin n → ℝ → ℂ, channelTests P B₀ Y s P₀ (shapeTable D f) ∧
        observedMoments Y s P₀ A₀ (shapeTable D f) ∧
        surfaceProbes (observedError C) Y (cartesianModes d) (shapeTable D f) s := by
  rw [reading_criterion (usable_physical T src)]
  refine exists_congr fun f => ?_
  rw [physicalRows,reading_union,reading_union,fits_spin,fits_angles]
  constructor
  · rintro ⟨hi,⟨h₁,h₂⟩,h₃⟩
    exact ⟨h₁,h₂,(fits_surfaces T src P hi).mp h₃⟩
  · rintro ⟨h₁,h₂,h₃⟩
    have hi : ∀ j, f j ∈ integrableSignals := fun j => h₃.1 j
    exact ⟨hi,⟨h₁,h₂⟩,(fits_surfaces T src P hi).mpr h₃⟩

#print axioms XuGap.NativeSchwartz.physicalRows
#print axioms XuGap.NativeSchwartz.usable_physical
#print axioms XuGap.NativeSchwartz.physical_criterion
end XuGap.NativeSchwartz

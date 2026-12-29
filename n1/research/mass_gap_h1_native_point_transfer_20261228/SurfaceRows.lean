import D4Bridge.ShapeSurface
import D4Bridge.SurfaceProbes

/-! Physical surface measurements indexed by the same transverse kinematics and arbitrary smooth vector pairs. -/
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

def gradientReading (D : LocalShapes V d n) (C : MultipletChart Z F)
    (s : V) (ω : UnitSphere₃) (i : Fin 2) :=
  let v := F.oneForm (spaceVector (halfSite ω)) (spinUnit i)
  radialRow C true (shapeN D ω s v) (measuredN C (halfSite ω) s v)

def currentReading (D : LocalShapes V d n) (C : MultipletChart Z F)
    (s : V) (ω : UnitSphere₃) (u : WeylPair) :=
  let a := F.rayCurrent u
  radialRow C false (shapeCurrent D ω s a) (measuredCurrent C (halfSite ω) s a)

def primitiveReading (D : LocalShapes V d n) (Y : SpecialTensor R)
    (s : V) (ω : UnitSphere₃) (u : WeylPair) :=
  let a := F.rayCurrent u
  let v := F.oneForm (spaceVector (halfSite ω)) (conj u)
  let w := Y.primitive u (halfSite ω)
  radialRow C true (shapeM D ω s a v w) (measuredM C (halfSite ω) s a v w)

def radialRows (D : LocalShapes V d n) (Y : SpecialTensor R) (s : V) : Set (SignalRow n) :=
  {x | ∃ ω : UnitSphere₃, ω.val 0 = 0 ∧
    ((∃ i u v, x = gradientReading D C s ω i u v) ∨
      ∃ a, spinRay a 0 = 1 ∧ ⟪ω.val,spinRay a⟫_ℝ = 0 ∧
        ((∃ u v, x = currentReading D C s ω a u v) ∨
          ∃ u v, x = primitiveReading D Y s ω a u v))}

theorem all_surfaces : (∀ x ∈ radialRows D Y s, q x) ↔
    (∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ i u v, q (gradientReading D C s ω i u v)) ∧
    (∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ a, spinRay a 0 = 1 → ⟪ω.val,spinRay a⟫_ℝ = 0 →
      ∀ u v, q (currentReading D C s ω a u v)) ∧
    (∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ a, spinRay a 0 = 1 → ⟪ω.val,spinRay a⟫_ℝ = 0 →
      ∀ u v, q (primitiveReading D Y s ω a u v)) := by
  constructor
  · intro h
    exact ⟨fun ω hw i u v => h _ ⟨ω, hw, .inl ⟨i,u,v,rfl⟩⟩,
      fun ω hw a ha hp u v => h _ ⟨ω,hw,.inr ⟨a,ha,hp,.inl ⟨u,v,rfl⟩⟩⟩,
      fun ω hw a ha hp u v => h _ ⟨ω,hw,.inr ⟨a,ha,hp,.inr ⟨u,v,rfl⟩⟩⟩⟩
  · rintro ⟨h₁,h₂,h₃⟩ _ ⟨ω,hw,⟨i,u,v,rfl⟩|⟨a,ha,hp,⟨u,v,rfl⟩|⟨u,v,rfl⟩⟩⟩
    · exact h₁ ω hw i u v
    · exact h₂ ω hw a ha hp u v
    · exact h₃ ω hw a ha hp u v

#print axioms XuGap.NativeSchwartz.gradientReading
#print axioms XuGap.NativeSchwartz.currentReading
#print axioms XuGap.NativeSchwartz.primitiveReading
#print axioms XuGap.NativeSchwartz.radialRows
#print axioms XuGap.NativeSchwartz.all_surfaces
end XuGap.NativeSchwartz

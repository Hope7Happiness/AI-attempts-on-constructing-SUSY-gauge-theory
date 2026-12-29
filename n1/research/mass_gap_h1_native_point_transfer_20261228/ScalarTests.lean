import D4Bridge.SiteObstruction
import D4Bridge.PartTests

/-! Ordinary compatibility with prescribed subtractions uses at most one more scalar limit than the length of the table. The full prescription is the top subspace. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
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
variable {c : FinitePart} {l : V}
variable {m d : ℕ} {A : TensorWindow B₀ m}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V}
    {O : WilsonTable (AngularHilbert d) V} {s : V}

def consistent (U D : Submodule ℂ (ℝ → ℂ)) (c₀ : FinitePart) : Prop :=
  ∀ f ∈ U, ∀ d ∈ D, ∀ z, Tendsto (fun t => f t - d t) atTop (𝓝 z) →
    c₀.value d + z = 0

theorem consistent_iff (e : observedMoments Y s P₀ A₀ O) (l : V) (v : ℂ)
    (D : Submodule ℂ (ℝ → ℂ)) (c₀ : FinitePart) :
    consistent (testedSpace F P₀ A₀ O s l v) D c₀ ↔
    ∃ c, follows D c₀ c ∧ siteRelation F P₀ A₀ c s l v := by
  simp only [consistent,tested_iff e,extension_iff]

theorem consistent_fixed (e : observedMoments Y s P₀ A₀ O) (l : V) (v : ℂ) (c : FinitePart) :
    consistent (testedSpace F P₀ A₀ O s l v) ⊤ c ↔ siteRelation F P₀ A₀ c s l v := by
  rw [tested_iff e]
  constructor
  · intro h f hf
    simpa using h f hf f (Submodule.mem_top) 0 (by simp)
  · exact fun h => (extension_iff c _ _).mp ⟨c,fun _ _ => rfl,h⟩

omit [MeasurableSpace Λ] in
theorem scalar_tests (F : PointMultiplet Z.fields.susy V τ) (P₀ : Separated I V)
    (A₀ : SiteData I V) (O : WilsonTable (AngularHilbert d) V) (s l : V) (v : ℂ)
    (D : Submodule ℂ (ℝ → ℂ)) :
    ∃ r ≤ O.n + 1, ∃ f d : Fin r → (ℝ → ℂ), ∃ z : Fin r → ℂ,
      (∀ i, f i ∈ testedSpace F P₀ A₀ O s l v ∧ d i ∈ D ∧
        Tendsto (fun t => f i t - d i t) atTop (𝓝 (z i))) ∧
      ∀ c₀, consistent (testedSpace F P₀ A₀ O s l v) D c₀ ↔
        ∀ i, c₀.value (d i) + z i = 0 := by
  let U := testedSpace F P₀ A₀ O s l v
  have h : FiniteDimensional ℂ U ∧ Module.finrank ℂ U ≤
      Fintype.card (meanSensors P₀ O s l) := obstruction_bound _ _
  haveI := h.1
  obtain ⟨r,hr,f,b,z,hz,he⟩ := finite_tests D U
  rw [Fintype.card_coe] at h
  exact ⟨r,hr.trans (h.2.trans (mean_count P₀ O s l)),f,b,z,hz,
    fun c₀ => (extension_iff c₀ D U).symm.trans (he c₀)⟩

#print axioms XuGap.NativeSchwartz.consistent
#print axioms XuGap.NativeSchwartz.consistent_iff
#print axioms XuGap.NativeSchwartz.consistent_fixed
#print axioms XuGap.NativeSchwartz.scalar_tests
end XuGap.NativeSchwartz

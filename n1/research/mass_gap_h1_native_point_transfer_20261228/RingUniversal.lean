import D4Bridge.RingPanel
import D4Bridge.UniversalPart

/-! The operator statement on the local collision is equivalent to its separated readings. The identity coefficient can be any prescribed scalar. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V} {c : FinitePart} {ξ : ℂ}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} {Y : SpecialTensor R} {d : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
attribute [local instance] mean_finite
variable {O : WilsonTable (AngularHilbert d) V}

theorem ring_reading_iff (e : observedMoments Y s P₀ A₀ O) (c : FinitePart) (l : V) (ξ : ℂ) :
    ringReading F P₀ A₀ c s l ξ ↔
    O.collision c s - ξ • l ∈ LinearMap.range (F.rightHook.q (spinUnit 1)) := by
  simp only [ringReading,site_part e]
  constructor
  · rintro ⟨y,h⟩
    refine ⟨y,P₀.detects ?_⟩
    intro i
    rw [map_sub,map_smul,smul_eq_mul,h]
  · rintro ⟨y,h⟩
    exact ⟨y,fun i => by rw [h,map_sub,map_smul,smul_eq_mul]⟩

omit [MeasurableSpace Λ] in
theorem collision_residue (O : WilsonTable (AngularHilbert d) V) (s l : V) (b : ℝ → ℂ)
    (c : FinitePart) (f : V →ₗ[ℂ] ℂ) :
    c.value (fun t => f (O.value s s (1,0) t - b t • l)) =
      f (O.collision c s - c.value b • l) := by
  have h : (fun t => f (O.value s s (1,0) t - b t • l)) =
      (fun t => f (O.value s s (1,0) t)) - f l • b := by
    funext t
    rw [map_sub,map_smul,Pi.sub_apply,Pi.smul_apply,smul_eq_mul,smul_eq_mul,mul_comm]
  rw [h,map_sub,map_smul,map_sub,map_smul,smul_eq_mul,smul_eq_mul,tested_collision,mul_comm]

omit [MeasurableSpace Λ] in
theorem range_retract (Q : Submodule ℂ V) :
    ∃ L : Module.End ℂ V, (∀ v, L v ∈ Q) ∧ ∀ v ∈ Q, L v = v := by
  obtain ⟨u,hu⟩ := (LinearMap.id : Module.End ℂ Q).exists_extend
  refine ⟨Q.subtype.comp u,fun v => (u v).property,fun v hv => ?_⟩
  exact congrArg Subtype.val (LinearMap.congr_fun hu ⟨v,hv⟩)

#print axioms XuGap.NativeSchwartz.ring_reading_iff
#print axioms XuGap.NativeSchwartz.collision_residue
#print axioms XuGap.NativeSchwartz.range_retract
end XuGap.NativeSchwartz

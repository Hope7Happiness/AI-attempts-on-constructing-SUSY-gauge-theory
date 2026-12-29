import D4Bridge.RingUniversal

/-! All finite parts force a single asymptotic representative for every separated detector. Its charge image lies in the span of the mean coefficients and the identity. -/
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

def movingRing (F : PointMultiplet Z.fields.susy V τ) (P₀ : Separated I V)
    (A₀ : SiteData I V) (s l : V) (b : ℝ → ℂ) (W : Submodule ℂ V) : Prop :=
  ∃ y : ℝ → V, (∀ᶠ t in atTop, F.rightHook.q (spinUnit 1) (y t) ∈ W) ∧
    ∀ i, Tendsto (fun t => siteAverage A₀ s i t - b t * P₀.eval i l -
      P₀.eval i (F.rightHook.q (spinUnit 1) (y t))) atTop (𝓝 0)

theorem ring_reconstruct (e : observedMoments Y s P₀ A₀ O) {b : ℝ → ℂ}
    (h : ∀ c : FinitePart, ringReading F P₀ A₀ c s l (c.value b)) :
    movingRing F P₀ A₀ s l b (meanSpan O s l) := by
  let q := F.rightHook.q (spinUnit 1)
  let Q := meanSpan O s l ⊓ LinearMap.range q
  let v (t : ℝ) := O.value s s (1,0) t - b t • l
  obtain ⟨L,hL,hfix⟩ := range_retract Q
  have hr (t : ℝ) : L (v t) ∈ LinearMap.range q := (hL _).2
  choose y hy using hr
  refine ⟨y,?_,?_⟩
  · apply Eventually.of_forall
    intro t
    change q (y t) ∈ meanSpan O s l
    rw [hy]
    exact (hL _).1
  intro i
  apply universal_limit.mp
  intro c
  have hq : O.collision c s - c.value b • l ∈ Q :=
    ⟨mean_span_sub _ _ _ _ _,(ring_reading_iff e c l _).mp (h c)⟩
  have ha : (fun t => siteAverage A₀ s i t - b t * P₀.eval i l -
      P₀.eval i (F.rightHook.q (spinUnit 1) (y t))) =
      siteAverage A₀ s i - P₀.eval i l • b - (fun t => (P₀.eval i).comp L (v t)) := by
    funext t
    rw [show F.rightHook.q (spinUnit 1) (y t) = _ from hy t]
    simp only [LinearMap.comp_apply,Pi.sub_apply,Pi.smul_apply,smul_eq_mul,mul_comm (b t)]
  rw [ha,map_sub,map_sub,site_part e,map_smul,smul_eq_mul,
    collision_residue O s l b c ((P₀.eval i).comp L),LinearMap.comp_apply,hfix _ hq,
    map_sub,map_smul,smul_eq_mul,mul_comm (c.value b),sub_self]

theorem ring_criterion (e : observedMoments Y s P₀ A₀ O) (l : V) (b : ℝ → ℂ) :
    ringFit F P₀ A₀ s l b (meanSpan O s l) ↔
      ∀ c : FinitePart, ringReading F P₀ A₀ c s l (c.value b) := by
  refine ⟨fun g => ring_fit_reading e le_rfl g,fun h => ?_⟩
  obtain ⟨y,hy,he⟩ := ring_reconstruct e h
  exact ⟨y,hy,fun i _ => he i⟩

#print axioms XuGap.NativeSchwartz.movingRing
#print axioms XuGap.NativeSchwartz.ring_reconstruct
#print axioms XuGap.NativeSchwartz.ring_criterion
end XuGap.NativeSchwartz

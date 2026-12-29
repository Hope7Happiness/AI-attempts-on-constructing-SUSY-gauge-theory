import D4Bridge.RingReadings
import D4Bridge.PanelLimits
import D4Bridge.MeanSensors

/-! Finite detector readings for a moving identity coefficient and a moving charge correction. Only the latter image has to lie eventually in a fixed finite span. -/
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

def ringFit (F : PointMultiplet Z.fields.susy V τ) (P₀ : Separated I V)
    (A₀ : SiteData I V) (s l : V) (b : ℝ → ℂ) (W : Submodule ℂ V)
    [FiniteDimensional ℂ W] : Prop :=
  ∃ y : ℝ → V, (∀ᶠ t in atTop, F.rightHook.q (spinUnit 1) (y t) ∈ W) ∧
    ∀ i ∈ sensors W P₀.eval,
      Tendsto (fun t => siteAverage A₀ s i t - b t * P₀.eval i l -
        P₀.eval i (F.rightHook.q (spinUnit 1) (y t))) atTop (𝓝 0)

theorem mean_span_sub (O : WilsonTable (AngularHilbert d) V) (c : FinitePart)
    (s l : V) (z : ℂ) : O.collision c s - z • l ∈ meanSpan O s l := by
  apply Submodule.sub_mem
  · apply Submodule.sum_mem
    intro j _
    apply Submodule.smul_mem
    exact Submodule.subset_span (Set.mem_range_self (f := meanList O s l) (some j))
  · apply Submodule.smul_mem
    exact Submodule.subset_span (Set.mem_range_self (f := meanList O s l) none)

theorem ring_fit_reading (e : observedMoments Y s P₀ A₀ O)
    {W : Submodule ℂ V} [FiniteDimensional ℂ W] (inc : meanSpan O s l ≤ W)
    {b : ℝ → ℂ} (g : ringFit F P₀ A₀ s l b W) (c : FinitePart) :
    ringReading F P₀ A₀ c s l (c.value b) := by
  let q := F.rightHook.q (spinUnit 1)
  let S := sensors W P₀.eval
  let z := O.collision c s - c.value b • l
  have hz : z ∈ W := inc (mean_span_sub _ _ _ _ _)
  obtain ⟨y,hy,he⟩ := g
  let a (t : ℝ) (i : S) := siteAverage A₀ s i.val t - P₀.eval i.val l * b t
  have eq : panel P₀ S z = fun i => c.value (fun t => a t i) := by
    funext i
    change P₀.eval i.val (O.collision c s - c.value b • l) =
      c.value (siteAverage A₀ s i.val - P₀.eval i.val l • b)
    rw [map_sub,map_smul,smul_eq_mul,map_sub,map_smul,smul_eq_mul,site_part e,mul_comm (c.value b)]
  have mem : z ∈ LinearMap.range q := by
    apply (panel_mem (P₀ := P₀) hz).mpr
    rw [eq]
    apply panel_limit c (b := fun t => panel P₀ S (q (y t)))
    · filter_upwards [hy] with t ht
      exact ⟨_,⟨ht,y t,rfl⟩,rfl⟩
    · intro i
      dsimp only [a]
      simp_rw [mul_comm (P₀.eval i.val l)]
      exact he i.val i.property
  obtain ⟨x,hx⟩ := mem
  refine ⟨x,fun i => ?_⟩
  rw [site_part e,show F.rightHook.q (spinUnit 1) x = _ from hx]
  simp only [z,map_sub,map_smul,smul_eq_mul]

#print axioms XuGap.NativeSchwartz.ringFit
#print axioms XuGap.NativeSchwartz.mean_span_sub
#print axioms XuGap.NativeSchwartz.ring_fit_reading
end XuGap.NativeSchwartz

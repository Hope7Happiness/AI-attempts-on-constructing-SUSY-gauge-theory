import D4Bridge.VacuumPanel

/-! One calibrated vacuum comparison at nonzero separation. The two fields are never replaced by their local product at the comparison step. -/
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

def vacuumFit (C : MultipletChart Z F) (P₀ : Separated I V) (A₀ : SiteData I V)
    (O : WilsonTable (AngularHilbert d) V) (s l : V) : Prop :=
  ∃ f, readsVacuum C P₀ O s l f ∧ ∃ x : Spatial, x ≠ 0 ∧ ∃ j : ℝ → ℕ,
    Tendsto (fun t => readAverage P₀ A₀ O s l f t -
      movingObservation C x false false s s Z.fields.vacuum Z.fields.vacuum t (j t))
      atTop (𝓝 0)

theorem comparison_iff (e : observedMoments Y s P₀ A₀ O) (a : ScalarSource C s l) :
    vacuumFit C P₀ A₀ O s l ↔
      ∀ c : FinitePart, C.mean (O.collision c s) = (C.mean s)^2 := by
  constructor
  · rintro ⟨f,hf,x,hx,j,hj⟩ c
    simp only [moving_vacuum a hx] at hj
    have hm : c.value (readAverage P₀ A₀ O s l f - fun _ => (C.mean s)^2) = 0 := c.limit hj
    rw [map_sub,read_average_part e hf,c.limit tendsto_const_nhds] at hm
    exact sub_eq_zero.mp hm
  · intro h
    obtain ⟨f,hf⟩ := vacuum_calibration C P₀ O s l
    obtain ⟨x,hx⟩ := exists_ne (0:Spatial)
    refine ⟨f,hf,x,hx,fun _ => 0,?_⟩
    simp only [moving_vacuum a hx]
    apply (vanishing_parts (f := readAverage P₀ A₀ O s l f) (g := fun _ => (C.mean s)^2)).mp
    intro c
    rw [read_average_part e hf,h c,c.limit tendsto_const_nhds]

theorem compare_single (e : observedMoments Y s P₀ A₀ O) (a : ScalarSource C s l)
    {i : I} (vac : P₀.eval i = C.mean) (hm : vacuumMatch C A₀ s i) :
    vacuumFit C P₀ A₀ O s l := by
  apply (comparison_iff e a).mpr
  intro c
  rw [← vac,← site_part e,c.limit (compared_mean a hm),vac]

#print axioms XuGap.NativeSchwartz.vacuumFit
#print axioms XuGap.NativeSchwartz.comparison_iff
#print axioms XuGap.NativeSchwartz.compare_single
end XuGap.NativeSchwartz

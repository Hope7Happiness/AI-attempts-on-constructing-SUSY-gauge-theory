import D4Bridge.VacuumComparison

/-! The scalar coefficient is determined by the measured chiral pair. Convergence of a varying coefficient follows from a single comparison and the finite detector test. -/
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

theorem ring_mean (e : observedMoments Y s P₀ A₀ O) (a : ScalarSource C s l)
    (g : ringReading F P₀ A₀ c s l ξ) : C.mean (O.collision c s) = ξ := by
  obtain ⟨y,hy⟩ := (ring_reading_iff e c l ξ).mp g
  have hm := congrArg C.mean hy
  rw [vacuum_charge,map_sub,map_smul,a.one_mean,smul_eq_mul,mul_one] at hm
  exact sub_eq_zero.mp hm.symm

theorem coefficient_limit_iff (e : observedMoments Y s P₀ A₀ O) (a : ScalarSource C s l)
    {W : Submodule ℂ V} [FiniteDimensional ℂ W] (inc : meanSpan O s l ≤ W)
    {b : ℝ → ℂ} (g : ringFit F P₀ A₀ s l b W) :
    vacuumFit C P₀ A₀ O s l ↔ Tendsto b atTop (𝓝 ((C.mean s)^2)) := by
  rw [comparison_iff e a,← universal_limit]
  exact forall_congr' fun c => by rw [ring_mean e a (ring_fit_reading e inc g c)]

theorem measured_relation (e : observedMoments Y s P₀ A₀ O) (a : ScalarSource C s l)
    {W : Submodule ℂ V} [FiniteDimensional ℂ W] (inc : meanSpan O s l ≤ W)
    {b : ℝ → ℂ} (g : ringFit F P₀ A₀ s l b W) (hm : vacuumFit C P₀ A₀ O s l) :
    Tendsto b atTop (𝓝 ((C.mean s)^2)) ∧
      ∀ c, siteRelation F P₀ A₀ c s l (C.mean s) := by
  have k := (coefficient_limit_iff e a inc g).mp hm
  refine ⟨k,fun c => ?_⟩
  have r := ring_fit_reading e inc g c
  rw [c.limit k] at r
  exact r

theorem strict_root (e : observedMoments Y s P₀ A₀ O) (a : ScalarSource C s l)
    (g : ringReading F P₀ A₀ c s l ξ) (hm : vacuumFit C P₀ A₀ O s l)
    (nz : ξ ≠ 0) :
    ξ = (C.mean s)^2 ∧ C.mean s ≠ 0 ∧ siteRelation F P₀ A₀ c s l (C.mean s) := by
  have h := (ring_mean e a g).symm.trans ((comparison_iff e a).mp hm c)
  refine ⟨h,fun z => nz (by rw [h,z]; simp),?_⟩
  rw [h] at g
  exact g

#print axioms XuGap.NativeSchwartz.ring_mean
#print axioms XuGap.NativeSchwartz.coefficient_limit_iff
#print axioms XuGap.NativeSchwartz.measured_relation
#print axioms XuGap.NativeSchwartz.strict_root
end XuGap.NativeSchwartz

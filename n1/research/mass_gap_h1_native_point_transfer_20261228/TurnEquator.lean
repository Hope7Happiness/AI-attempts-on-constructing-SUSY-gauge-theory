import D4Bridge.PlaneVacuum

/-! One allowed plane family reaches the equator from every point. It suffices to change the sign of the time coordinate. -/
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

variable {P : PointParity R} {K : TensorBasis V} {u : WeylPair} {ω : UnitSphere₃}

theorem turn_equator (r : RestAxes B u) (w : Momentum) :
    ∃ t : ℝ, r.turn t w 0 = 0 := by
  let f := fun t : ℝ => Real.cos t * (r.isom w 0) + Real.sin t * (r.isom w 3)
  have e (t : ℝ) : r.turn t w 0 = f t := by
    rw [← r.isom_time (r.turn t w),r.turn_axes]
    rfl
  have h : Continuous f := by unfold f; fun_prop
  have a : f 0 = w 0 := by simp [f,r.isom_time]
  have b : f Real.pi = -w 0 := by simp [f,r.isom_time]
  have k : (0:ℝ) ∈ f '' Icc 0 Real.pi := by
    rcases le_total 0 (w 0) with hx|hx
    · apply intermediate_value_Icc' Real.pi_pos.le h.continuousOn
      rw [a,b]
      exact ⟨neg_nonpos.mpr hx,hx⟩
    apply intermediate_value_Icc Real.pi_pos.le h.continuousOn
    rw [a,b]
    exact ⟨hx,neg_nonneg.mpr hx⟩
  obtain ⟨t,_,ht⟩ := k
  exact ⟨t,(e t).trans ht⟩

theorem reach_equator (P : PointParity R) (K : TensorBasis V) (r : RestAxes B u)
    (ω : UnitSphere₃) :
    ∃ t : ℝ, ∃ L : Momentum ≃ₗᵢ[ℝ] Momentum, allowedTurn P K (L,r.fieldTurn R K r.rot t) ∧
      (sphereTurn L ω).val 0 = 0 := by
  obtain ⟨t,ht⟩ := turn_equator r (Z.action.axesOfTime r.rot r.time ω.val)
  exact ⟨t,_,Or.inr (Or.inl ⟨u,r,r.rot,r.time,t,rfl⟩),ht⟩

#print axioms XuGap.NativeSchwartz.turn_equator
#print axioms XuGap.NativeSchwartz.reach_equator
end XuGap.NativeSchwartz

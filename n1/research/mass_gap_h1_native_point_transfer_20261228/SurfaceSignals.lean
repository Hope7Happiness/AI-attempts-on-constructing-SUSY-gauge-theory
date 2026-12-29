import D4Bridge.SurfaceRows

/-! The original spacetime observations have locally integrable representatives. Exact fitting at the assigned precision is equivalent to the three moving matrix tests. -/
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

theorem usable_surfaces (T : CapLift Z.action) (src : ScalarSource C s l) (P : PointParity R) :
    ∀ x ∈ radialRows D Y s, usableRow x := by
  rw [all_surfaces]
  refine ⟨?_,?_,?_⟩
  · intro ω hw i
    have e := F.oneForm_odd (spaceVector (halfSite ω)) (spinUnit i)
    exact usable_radial C true _ (C.annular_N src.scalar.1 e (halfSite_ne hw))
      (measured_N_match C src.scalar.1 e (halfSite_ne hw))
  · intro ω hw u _ _
    exact usable_radial C false _ (C.annular_current (halfSite_ne hw) src.scalar.1 u)
      (measured_current_match C src.scalar.1 (F.current_odd u) (halfSite_ne hw))
  · intro ω hw u hu hp
    have a := Y.motion T src P.axial (B.rest hu) (halfSite_normal hw hp)
    exact usable_radial C true _ (C.annular_M a (halfSite_ne hw))
      (measured_M_match C a.scalar a.current a.velocity a.primitive (halfSite_ne hw))

theorem fits_surfaces (T : CapLift Z.action) (src : ScalarSource C s l) (P : PointParity R)
    (hi : ∀ j, c j ∈ integrableSignals) :
    (∀ x ∈ radialRows D Y s, fitsRow c x) ↔
      surfaceProbes (observedError C) Y (cartesianModes d) (shapeTable D c) s := by
  have hc : (shapeTable D c).integrable := fun j => hi j
  rw [all_surfaces, surfaceProbes, and_iff_right hc]
  refine and_congr ?_ (and_congr ?_ ?_)
  · refine forall_congr' fun ω => forall_congr' fun hw => forall_congr' fun i => ?_
    have e := F.oneForm_odd (spaceVector (halfSite ω)) (spinUnit i)
    exact fits_radial C true _ (measured_N_match C src.scalar.1 e (halfSite_ne hw)) c
      (shape_N D ω s _ c)
  · refine forall_congr' fun ω => forall_congr' fun hw => forall_congr' fun u =>
      forall_congr' fun _ => forall_congr' fun _ => ?_
    exact fits_radial C false _
      (measured_current_match C src.scalar.1 (F.current_odd u) (halfSite_ne hw)) c
      (shape_current D ω s _ c)
  · refine forall_congr' fun ω => forall_congr' fun hw => forall_congr' fun u =>
      forall_congr' fun hu => forall_congr' fun hp => ?_
    have a := Y.motion T src P.axial (B.rest hu) (halfSite_normal hw hp)
    exact fits_radial C true _
      (measured_M_match C a.scalar a.current a.velocity a.primitive (halfSite_ne hw)) c
      (shape_M D ω s _ _ _ c)

#print axioms XuGap.NativeSchwartz.usable_surfaces
#print axioms XuGap.NativeSchwartz.fits_surfaces
end XuGap.NativeSchwartz

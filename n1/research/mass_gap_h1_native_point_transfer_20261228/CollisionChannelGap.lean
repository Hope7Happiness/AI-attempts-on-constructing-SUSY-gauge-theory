import D4Bridge.PairCovariance
import D4Bridge.ProjectedSurface
import D4Bridge.SlotMeasurementGap

/-! A Wilson table on the physical fields, with covariance defect tests on actual simultaneous collision orbits only. -/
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
    [MeasurableSpace Λ] {B : SpinKinematics Z.action}
variable {d : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V}
    {O : WilsonTable (AngularHilbert d) V} {s : V}
variable {l : V} {c : FinitePart}
variable [IsTopologicalGroup Λ] [BorelSpace Λ] [LocallyCompactSpace Λ] [SecondCountableTopology Λ]

theorem gap_from_collision_channels {κ : ℝ}
    (det : slotDetection C) (cover : pointLabels C) (h : orbitReadings C B)
    (k : C.realTests) (hk : κ ≠ 0) (charge : weakNormalization C κ)
    (T₀ : SeparatedTests (orbitFrame det cover h).2.1 P₀ A₀)
    {scale : ℕ → ℝ} (pos : ∀ n, 0 < scale n) (hs : Tendsto scale atTop (𝓝 0))
    (fit : partnerFit F P₀ A₀ scale) (stress : physicalAnnularLaw F κ (orbitBasis det cover h) P₀ A₀ scale)
    (cov : channelTests (orbitFrame det cover h).2.1 (orbitBasis det cover h)
        (orbitFrame det cover h).2.2.1 s P₀ O)
    (X : WilsonIdentity (orbitFrame det cover h).1 O c s l)
    (err : observedMoments (orbitFrame det cover h).2.2.1 s P₀ A₀ O)
    (surface : SurfaceRemainders (orbitFrame det cover h).2.2.1 (cartesianModes d) O s) :
    ∃ e : ℝ, 0 < e ∧ Z.fields.susy.P 0 Z.fields.vacuum = 0 ∧
      (∀ i, Z.fields.susy.Q i Z.fields.vacuum = 0 ∧ Z.fields.susy.bar i Z.fields.vacuum = 0) ∧
      J.HP e = 0 ∧
      (∀ v : H, J.cut e v = ⟪(Z.fields.vacuum : H),v⟫_ℂ • (Z.fields.vacuum : H)) ∧
      LinearMap.range (J.cut e).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum : H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p = 0 ∨ (0 ≤ p.1 ∧ e^2 ≤ p.1^2 - ‖p.2‖^2) := by
  let U := orbitFrame det cover h
  obtain ⟨m,A,ha⟩ := (orbitBasis det cover h).collision_window U.2.2.1 s
  obtain ⟨p,hp,he⟩ := collision_retract U.2.2.1 s U.2.2.2 (frame_polynomial det cover h)
  have a := projected_list O ha hp
  exact gap_from_slot_measurements (A := A) (O := projectedSlots O A p)
    det cover h k hk charge T₀ pos hs fit stress
    (projected_defects U.2.2.2 A hp he cov) (projected_identity a.scalar X)
    (projected_moments a err) (projected_surface a surface)

#print axioms XuGap.NativeSchwartz.gap_from_collision_channels
end XuGap.NativeSchwartz

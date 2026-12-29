import D4Bridge.EnergyRows

/-! Gap criteria using the original exterior words at fixed positive heat time. A scalar bound applies to their span. A bounded remainder operator can be checked on individual pairs. -/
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
    [MeasurableSpace Λ] {B : SpinKinematics Z.action}
variable {d : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V}
    {O : WilsonTable (AngularHilbert d) V} {s : V}
variable {l : V} {c : FinitePart}
variable [IsTopologicalGroup Λ] [BorelSpace Λ] [LocallyCompactSpace Λ] [SecondCountableTopology Λ]

theorem gap_from_buffered_span_tests {κ : ℝ}
    (det : slotDetection C) (cover : pointLabels C) (h : orbitReadings C B)
    (k : C.realTests) (hk : κ ≠ 0) (charge : weakNormalization C κ)
    (T₀ : SeparatedTests (orbitFrame det cover h).2.1 P₀ A₀)
    {scale : ℕ → ℝ} (pos : ∀ n, 0 < scale n) (hs : Tendsto scale atTop (𝓝 0))
    (fit : partnerFit F P₀ A₀ scale) (stress : physicalAnnularLaw F κ (orbitBasis det cover h) P₀ A₀ scale)
    (cov : channelTests (orbitFrame det cover h).2.1 (orbitBasis det cover h)
        (orbitFrame det cover h).2.2.1 s P₀ O)
    (sc : PointScalar F s) (unit : ScalarIdentity F l) (hn : C.normalizedUnit l)
    (ne : C.mean s ≠ 0) (rel : siteRelation F P₀ A₀ c s l (C.mean s))
    (err : observedMoments (orbitFrame det cover h).2.2.1 s P₀ A₀ O)
    (surface : surfaceProbes (bufferedError C (exteriorSpan Z)) (orbitFrame det cover h).2.2.1 (cartesianModes d) O s) :
    ∃ e : ℝ, 0 < e ∧ Z.fields.susy.P 0 Z.fields.vacuum = 0 ∧
      (∀ i, Z.fields.susy.Q i Z.fields.vacuum = 0 ∧ Z.fields.susy.bar i Z.fields.vacuum = 0) ∧
      J.HP e = 0 ∧
      (∀ v : H, J.cut e v = ⟪(Z.fields.vacuum : H),v⟫_ℂ • (Z.fields.vacuum : H)) ∧
      LinearMap.range (J.cut e).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum : H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p = 0 ∨ (0 ≤ p.1 ∧ e^2 ≤ p.1^2 - ‖p.2‖^2) := by
  obtain ⟨T⟩ := cap_exists B
  let a := orbitFrame det cover h
  have src := source_reading a.2.1 a.2.2.1 det sc unit hn
  exact gap_from_physical_identity det cover h k hk charge T₀ pos hs fit stress cov sc unit hn ne
    rel err ((thermal_surface T src a.2.1 (exterior_dense Z)).mp surface)

theorem gap_from_exterior_word_tests {κ : ℝ}
    (det : slotDetection C) (cover : pointLabels C) (h : orbitReadings C B)
    (k : C.realTests) (hk : κ ≠ 0) (charge : weakNormalization C κ)
    (T₀ : SeparatedTests (orbitFrame det cover h).2.1 P₀ A₀)
    {scale : ℕ → ℝ} (pos : ∀ n, 0 < scale n) (hs : Tendsto scale atTop (𝓝 0))
    (fit : partnerFit F P₀ A₀ scale) (stress : physicalAnnularLaw F κ (orbitBasis det cover h) P₀ A₀ scale)
    (cov : channelTests (orbitFrame det cover h).2.1 (orbitBasis det cover h)
        (orbitFrame det cover h).2.2.1 s P₀ O)
    (sc : PointScalar F s) (unit : ScalarIdentity F l) (hn : C.normalizedUnit l)
    (ne : C.mean s ≠ 0) (rel : siteRelation F P₀ A₀ c s l (C.mean s))
    (err : observedMoments (orbitFrame det cover h).2.2.1 s P₀ A₀ O)
    (surface : surfaceProbes (wordEnergy C) (orbitFrame det cover h).2.2.1 (cartesianModes d) O s) :
    ∃ e : ℝ, 0 < e ∧ Z.fields.susy.P 0 Z.fields.vacuum = 0 ∧
      (∀ i, Z.fields.susy.Q i Z.fields.vacuum = 0 ∧ Z.fields.susy.bar i Z.fields.vacuum = 0) ∧
      J.HP e = 0 ∧
      (∀ v : H, J.cut e v = ⟪(Z.fields.vacuum : H),v⟫_ℂ • (Z.fields.vacuum : H)) ∧
      LinearMap.range (J.cut e).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum : H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p = 0 ∨ (0 ≤ p.1 ∧ e^2 ≤ p.1^2 - ‖p.2‖^2) := by
  obtain ⟨T⟩ := cap_exists B
  let a := orbitFrame det cover h
  have src := source_reading a.2.1 a.2.2.1 det sc unit hn
  exact gap_from_physical_identity det cover h k hk charge T₀ pos hs fit stress cov sc unit hn ne
    rel err ((energy_surface T src a.2.1).mp surface)

theorem gap_from_exterior_word_limits {κ : ℝ}
    (det : slotDetection C) (cover : pointLabels C) (h : orbitReadings C B)
    (k : C.realTests) (hk : κ ≠ 0) (charge : weakNormalization C κ)
    (T₀ : SeparatedTests (orbitFrame det cover h).2.1 P₀ A₀)
    {scale : ℕ → ℝ} (pos : ∀ n, 0 < scale n) (hs : Tendsto scale atTop (𝓝 0))
    (fit : partnerFit F P₀ A₀ scale) (stress : physicalAnnularLaw F κ (orbitBasis det cover h) P₀ A₀ scale)
    (cov : channelTests (orbitFrame det cover h).2.1 (orbitBasis det cover h)
        (orbitFrame det cover h).2.2.1 s P₀ O)
    (sc : PointScalar F s) (unit : ScalarIdentity F l) (hn : C.normalizedUnit l)
    (ne : C.mean s ≠ 0)
    {D : Submodule ℂ (ℝ → ℂ)} (rel : consistent (testedSpace F P₀ A₀ O s l (C.mean s)) D c)
    (err : observedMoments (orbitFrame det cover h).2.2.1 s P₀ A₀ O)
    (surface : surfaceProbes (wordEnergy C) (orbitFrame det cover h).2.2.1 (cartesianModes d) O s) :
    ∃ e : ℝ, 0 < e ∧ Z.fields.susy.P 0 Z.fields.vacuum = 0 ∧
      (∀ i, Z.fields.susy.Q i Z.fields.vacuum = 0 ∧ Z.fields.susy.bar i Z.fields.vacuum = 0) ∧
      J.HP e = 0 ∧
      (∀ v : H, J.cut e v = ⟪(Z.fields.vacuum : H),v⟫_ℂ • (Z.fields.vacuum : H)) ∧
      LinearMap.range (J.cut e).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum : H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p = 0 ∨ (0 ≤ p.1 ∧ e^2 ≤ p.1^2 - ‖p.2‖^2) := by
  obtain ⟨T⟩ := cap_exists B
  let a := orbitFrame det cover h
  have src := source_reading a.2.1 a.2.2.1 det sc unit hn
  exact gap_from_prescribed_limits det cover h k hk charge T₀ pos hs fit stress cov sc unit hn ne
    rel err ((energy_surface T src a.2.1).mp surface)

#print axioms XuGap.NativeSchwartz.gap_from_buffered_span_tests
#print axioms XuGap.NativeSchwartz.gap_from_exterior_word_tests
#print axioms XuGap.NativeSchwartz.gap_from_exterior_word_limits
end XuGap.NativeSchwartz

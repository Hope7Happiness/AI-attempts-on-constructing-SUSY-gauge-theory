import D4Bridge.ProductRows
import D4Bridge.RootGap

/-! Gap criteria for the original ordered products. The vacuum comparison and integrable representatives are derived from their measurements. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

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
attribute [local instance] mean_finite
variable [IsTopologicalGroup Λ] [BorelSpace Λ] [LocallyCompactSpace Λ] [SecondCountableTopology Λ]

theorem gap_from_ordered_products {κ : ℝ}
    (det : slotDetection C) (cover : pointLabels C) (h : orbitReadings C B)
    (k : C.realTests) (hk : κ ≠ 0) (charge : weakNormalization C κ)
    (T₀ : SeparatedTests (orbitFrame det cover h).2.1 P₀ A₀)
    {scale : ℕ → ℝ} (pos : ∀ n, 0 < scale n) (hs : Tendsto scale atTop (𝓝 0))
    (fit : partnerFit F P₀ A₀ scale) (stress : physicalAnnularLaw F κ (orbitBasis det cover h) P₀ A₀ scale)
    (cov : channelTests (orbitFrame det cover h).2.1 (orbitBasis det cover h)
        (orbitFrame det cover h).2.2.1 s P₀ O)
    (sc : PointScalar F s) (unit : ScalarIdentity F l) (hn : C.normalizedUnit l)
    {ξ : ℂ} (ne : ξ ≠ 0) (rel : ringReading F P₀ A₀ c s l ξ)
    (err : observedMoments (orbitFrame det cover h).2.2.1 s P₀ A₀ O)
    (products : sampledProducts (orbitFrame det cover h).2.2.1 (cartesianModes d) O s) :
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
  have vac := ordered_vacuum a.2.2.2 src (fixed_source a.2.1 a.2.2.1 det sc) cov products err
  have tests := product_rows T src cov products err
  obtain ⟨_,nz,hg⟩ := strict_root err src rel vac ne
  exact gap_from_sparse_tests (D := O.op) det cover h k hk charge T₀ pos hs fit stress sc unit hn
    nz hg tests

theorem gap_from_ordered_ring {κ : ℝ}
    (det : slotDetection C) (cover : pointLabels C) (h : orbitReadings C B)
    (k : C.realTests) (hk : κ ≠ 0) (charge : weakNormalization C κ)
    (T₀ : SeparatedTests (orbitFrame det cover h).2.1 P₀ A₀)
    {scale : ℕ → ℝ} (pos : ∀ n, 0 < scale n) (hs : Tendsto scale atTop (𝓝 0))
    (fit : partnerFit F P₀ A₀ scale) (stress : physicalAnnularLaw F κ (orbitBasis det cover h) P₀ A₀ scale)
    (cov : channelTests (orbitFrame det cover h).2.1 (orbitBasis det cover h)
        (orbitFrame det cover h).2.2.1 s P₀ O)
    (sc : PointScalar F s) (unit : ScalarIdentity F l) (hn : C.normalizedUnit l)
    {b : ℝ → ℂ} (rel : ringFit F P₀ A₀ s l b (meanSpan O s l))
    (ne : C.mean s ≠ 0 ∨ ¬ Tendsto b atTop (𝓝 0))
    (err : observedMoments (orbitFrame det cover h).2.2.1 s P₀ A₀ O)
    (products : sampledProducts (orbitFrame det cover h).2.2.1 (cartesianModes d) O s) :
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
  have vac := ordered_vacuum a.2.2.2 src (fixed_source a.2.1 a.2.2.1 det sc) cov products err
  have tests := product_rows T src cov products err
  obtain ⟨lim,hall⟩ := measured_relation err src le_rfl rel vac
  have nz : C.mean s ≠ 0 := by
    intro hx
    rw [hx] at lim
    exact ne.elim (fun h => h hx) (fun h => h (by simpa using lim))
  obtain ⟨c₀⟩ := FinitePart.exists_extension
  have hg := hall c₀
  exact gap_from_sparse_tests (D := O.op) det cover h k hk charge T₀ pos hs fit stress sc unit hn
    nz hg tests

#print axioms XuGap.NativeSchwartz.gap_from_ordered_products
#print axioms XuGap.NativeSchwartz.gap_from_ordered_ring
end XuGap.NativeSchwartz

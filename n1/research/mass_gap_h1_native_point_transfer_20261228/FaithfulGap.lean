import D4Bridge.MeasuredOrbit
import D4Bridge.FaithfulAnchors
import D4Bridge.ProductGap

/-! Conditional implication on the actual label quotient. The scalar and identity are distinct roles in the same system of compact measurements. The alternatives keep the fixed prescription separate from a moving correction. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}

variable (Z : ContinuumSector J Λ ι) (K : ActualOperators8Labels Z.fields)
    (A : ActualFreeFZAnchors Z.fields) (L : ActualFreeLabelClosure Z.fields)
local notation "CT" => actualFaithfulChart Z K A L
local notation "FT" => actualFaithfulPointMultiplet Z.fields K A
local notation "VT" => ActualFaithfulFieldSpace Z.fields K A
variable [MeasurableSpace Λ] (B : SpinKinematics Z.action)
    {κ : ℝ} {M : ActualFaithfulFieldSpace Z.fields K A →ₛₗ[starRingEnd ℂ] ActualFaithfulFieldSpace Z.fields K A}
    (norm : ActualNormalizedChart (actualFaithfulChart Z K A L) κ M)
    (hc : B.chargeLaw) (hd : labelDiagonals Z B) (ht : labelTransforms Z A B)
variable {d : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
attribute [local instance] mean_finite
variable [IsTopologicalGroup Λ] [BorelSpace Λ] [LocallyCompactSpace Λ] [SecondCountableTopology Λ]

local notation "det₁" => faithful_detect Z K A L norm
local notation "cover₁" => faithful_cover Z K A L
local notation "orbit₁" => calibrated_orbits Z K A L B norm hc hd ht
local notation "data₁" => orbitFrame (det₁) (cover₁) (orbit₁)
local notation "basis₁" => orbitBasis (det₁) (cover₁) (orbit₁)

theorem gap_from_faithful_labels
    (i j : ι) (hi : Z.fields.parity i = false) (hj : Z.fields.parity j = false)
    (hi₀ : ∀ f : OriginalRealCompactTest, (Z.fields.smear i f.val).act = (A.fz f).scalar)
    (hj₀ : ∀ f : OriginalRealCompactTest, (Z.fields.smear j f.val).act = (∫ x, f.val x) • 1)
    {I : Type} {P₀ : Separated I (VT)} {A₀ : SiteData I (VT)}
    {O : WilsonTable (AngularHilbert d) (VT)}
    (T₀ : SeparatedTests (data₁).2.1 P₀ A₀)
    {scale : ℕ → ℝ} (pos : ∀ n, 0 < scale n) (hs : Tendsto scale atTop (𝓝 0))
    (fit : partnerFit (FT) P₀ A₀ scale)
    (stress : physicalAnnularLaw (FT) κ (basis₁) P₀ A₀ scale)
    (cov : channelTests (data₁).2.1 (basis₁) (data₁).2.2.1
      (actualFaithfulLabel Z K A i) P₀ O)
    (rel : (∃ (c : FinitePart) (ξ : ℂ), ξ ≠ 0 ∧ ringReading (FT) P₀ A₀ c
        (actualFaithfulLabel Z K A i) (actualFaithfulLabel Z K A j) ξ) ∨
      ∃ b : ℝ → ℂ, ringFit (FT) P₀ A₀ (actualFaithfulLabel Z K A i)
        (actualFaithfulLabel Z K A j) b
        (meanSpan O (actualFaithfulLabel Z K A i) (actualFaithfulLabel Z K A j)) ∧
        ((Z.fields.form i).read 0 Z.fields.vacuum Z.fields.vacuum ≠ 0 ∨
          ¬ Tendsto b atTop (𝓝 0)))
    (err : observedMoments (data₁).2.2.1 (actualFaithfulLabel Z K A i) P₀ A₀ O)
    (products : sampledProducts (data₁).2.2.1 (cartesianModes d) O
      (actualFaithfulLabel Z K A i)) :
    ∃ e : ℝ, 0 < e ∧ Z.fields.susy.P 0 Z.fields.vacuum = 0 ∧
      (∀ i, Z.fields.susy.Q i Z.fields.vacuum = 0 ∧ Z.fields.susy.bar i Z.fields.vacuum = 0) ∧
      J.HP e = 0 ∧
      (∀ v : H, J.cut e v = ⟪(Z.fields.vacuum : H),v⟫_ℂ • (Z.fields.vacuum : H)) ∧
      LinearMap.range (J.cut e).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum : H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p = 0 ∨ (0 ≤ p.1 ∧ e^2 ≤ p.1^2 - ‖p.2‖^2) := by

  let D := ActualFreeScalarAnchors.fromLabels Z A i j hi hj hi₀ hj₀
  have sc : PointScalar (FT) (actualFaithfulLabel Z K A i) := faithful_scalar Z K A D
  have one : ScalarIdentity (FT) (actualFaithfulLabel Z K A j) := faithful_one Z K A D
  have mass : (CT).normalizedUnit (actualFaithfulLabel Z K A j) := faithful_mass Z K A L D
  have hw := measured_limit Z K A L B norm hc hd ht
  rcases rel with ⟨c,ξ,ne,h⟩ | ⟨b,h,ne⟩
  · exact gap_from_ordered_products (det₁) (cover₁) (orbit₁) norm.real norm.nonzero hw
      T₀ pos hs fit stress cov sc one mass ne h err products
  rw [← faithful_vacuum Z K A L i] at ne
  exact gap_from_ordered_ring (det₁) (cover₁) (orbit₁) norm.real norm.nonzero hw
    T₀ pos hs fit stress cov sc one mass h ne err products

#print axioms XuGap.NativeSchwartz.gap_from_faithful_labels
end XuGap.NativeSchwartz

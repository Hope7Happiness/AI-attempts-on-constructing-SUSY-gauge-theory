import D4Bridge.TaggedCalibration
import D4Bridge.FaithfulGap

/-! The common tagged application at κ = 2. The current, left charges, physical stress blocks and test responses all belong to the input sector. No independent chart or charge limit occurs among the premises. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H W Λ : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [AddCommGroup W] [Module ℂ W] [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    (Z : ContinuumSector J Λ (Bool × W))
    (K : ActualOperators8Labels Z.fields) (A : ActualFreeFZAnchors Z.fields)
    (R : OriginalRealCompactTest → Bool → W →ₗ[ℂ] Module.End ℂ J.resolution.smooth)
    (read : ∀ f p w, R f p w = (Z.fields.smear (p,w) f.val).act)
    (tag : ∀ i, Z.fields.parity i = i.1)
    (detect : ∀ w : W, (∀ f p, R f p w = 0) → w = 0)
    (even : ∀ w : W, ∃ u : W, ∀ f, R f false u = R f false w ∧ R f true u = 0)
    (q bar : Fin 2 → Module.End ℂ W)
    (hq : ∀ i p w, K.qLabel i (p,w) = (!p,q i w))
    (hb : ∀ i p w, K.barLabel i (p,w) = (!p,bar i w))
    (j₀ : Fin 2 → Fin 2 → W)
    (hj : ∀ i j, A.J i j = Finsupp.single (false,j₀ i j) 1)
    (je : ∀ i j f, R f true (j₀ i j) = 0)
    (U : SpinStress W)
    (M : W →ₛₗ[starRingEnd ℂ] W)
    (hM : ∀ p w, Z.fields.conjugate (p,w) = (p,M w))

local notation "LC" => ActualFreeLabelClosure.fromTagged Z.fields tag R read
local notation "CT" => actualFaithfulChart Z K A (LC)
local notation "FT" => actualFaithfulPointMultiplet Z.fields K A
local notation "VT" => ActualFaithfulFieldSpace Z.fields K A
variable [MeasurableSpace Λ] (B : SpinKinematics Z.action)
    (hc : B.chargeLaw) (hd : labelDiagonals Z B) (ht : labelTransforms Z A B)
variable {d : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
attribute [local instance] mean_finite
variable [IsTopologicalGroup Λ] [BorelSpace Λ] [LocallyCompactSpace Λ] [SecondCountableTopology Λ]

local notation "det₂" => tagged_detect Z K A R read tag
local notation "cover₂" => faithful_cover Z K A (LC)
local notation "orbit₂" => tagged_orbits Z K A R read tag B hc hd ht
local notation "data₂" => orbitFrame (det₂) (cover₂) (orbit₂)
local notation "basis₂" => orbitBasis (det₂) (cover₂) (orbit₂)

include detect even hq hb hj je hM in
theorem gap_from_tagged_products
    (blocks : ActualCommonFullStressBlocks (fun i => descentPhase • q i)
      (fun i => descentPhase • bar i) (actualCommonClassDeriv q bar) j₀ U (κ := 2))
    (ward : ActualOriginalStressWard (Z := Z) (fun j => (false,upperStress U j 0)))
    (i j : W)
    (scalar : ∀ f, R f false i = (A.fz f).scalar)
    (one : ∀ f, R f false j = (∫ x, f.val x) • 1)
    {I : Type} {P₀ : Separated I (VT)} {A₀ : SiteData I (VT)}
    {O : WilsonTable (AngularHilbert d) (VT)}
    (T₀ : SeparatedTests (data₂).2.1 P₀ A₀)
    {scale : ℕ → ℝ} (pos : ∀ n, 0 < scale n) (hs : Tendsto scale atTop (𝓝 0))
    (fit : partnerFit (FT) P₀ A₀ scale)
    (stress : physicalAnnularLaw (FT) 2 (basis₂) P₀ A₀ scale)
    (cov : channelTests (data₂).2.1 (basis₂) (data₂).2.2.1
      (actualFaithfulLabel Z K A (false,i)) P₀ O)
    (rel : (∃ (c : FinitePart) (ξ : ℂ), ξ ≠ 0 ∧ ringReading (FT) P₀ A₀ c
        (actualFaithfulLabel Z K A (false,i)) (actualFaithfulLabel Z K A (false,j)) ξ) ∨
      ∃ b : ℝ → ℂ, ringFit (FT) P₀ A₀ (actualFaithfulLabel Z K A (false,i))
        (actualFaithfulLabel Z K A (false,j)) b
        (meanSpan O (actualFaithfulLabel Z K A (false,i)) (actualFaithfulLabel Z K A (false,j))) ∧
        ((Z.fields.form (false,i)).read 0 Z.fields.vacuum Z.fields.vacuum ≠ 0 ∨
          ¬ Tendsto b atTop (𝓝 0)))
    (err : observedMoments (data₂).2.2.1 (actualFaithfulLabel Z K A (false,i)) P₀ A₀ O)
    (products : sampledProducts (data₂).2.2.1 (cartesianModes d) O
      (actualFaithfulLabel Z K A (false,i))) :
    ∃ e : ℝ, 0 < e ∧ Z.fields.susy.P 0 Z.fields.vacuum = 0 ∧
      (∀ i, Z.fields.susy.Q i Z.fields.vacuum = 0 ∧ Z.fields.susy.bar i Z.fields.vacuum = 0) ∧
      J.HP e = 0 ∧
      (∀ v : H, J.cut e v = ⟪(Z.fields.vacuum : H),v⟫_ℂ • (Z.fields.vacuum : H)) ∧
      LinearMap.range (J.cut e).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum : H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p = 0 ∨ (0 ≤ p.1 ∧ e^2 ≤ p.1^2 - ‖p.2‖^2) := by

  obtain ⟨e,he⟩ := calibration_from_tags Z K A R read tag detect even q bar hq hb
    j₀ hj je U M hM blocks ward
  exact gap_from_faithful_labels Z K A (LC) B he hc hd ht
    (false,i) (false,j) (tag _) (tag _)
    (fun f => (read f false i).symm.trans (scalar f))
    (fun f => (read f false j).symm.trans (one f))
    T₀ pos hs fit stress cov rel err products

#print axioms XuGap.NativeSchwartz.gap_from_tagged_products
end XuGap.NativeSchwartz

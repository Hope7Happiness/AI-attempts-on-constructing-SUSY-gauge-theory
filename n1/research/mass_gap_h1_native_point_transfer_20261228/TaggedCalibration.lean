import D4Bridge.TestSplit
import D4Bridge.MeasuredOrbit

/-! Recover the common normalization at the original phase from a single even representative, measured component equations and the ordinary fixed-margin Ward law. -/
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

include detect even hq hb hj je hM in
theorem calibration_from_tags
    (blocks : ActualCommonFullStressBlocks (fun i => descentPhase • q i)
      (fun i => descentPhase • bar i) (actualCommonClassDeriv q bar) j₀ U (κ := 2))
    (ward : ActualOriginalStressWard (Z := Z) (fun j => (false,upperStress U j 0))) :
    ∃ e : (VT) →ₛₗ[starRingEnd ℂ] (VT), ActualNormalizedChart (CT) 2 e := by
  obtain ⟨π,hπ,_⟩ := projection_exists_unique R detect even
  have hje : ∀ i j, π false (j₀ i j) = j₀ i j :=
    fun i j => (projection_even R detect hπ _).mpr (je i j)
  exact ⟨_,actualTaggedCommonNormalizedChart Z K A R read tag π
    (projection_split R detect hπ) hπ detect q bar hq hb j₀ hj hje U M hM blocks ward⟩

include read tag in
theorem tagged_detect : slotDetection (CT) :=
  detect_of_real_tests (actualFaithfulChart_realTests Z K A (LC))
    (actualFaithfulChart_allTests Z K A (LC))

variable [MeasurableSpace Λ] (B : SpinKinematics Z.action)
    (hc : B.chargeLaw) (hd : labelDiagonals Z B) (ht : labelTransforms Z A B)

include hc hd ht in
theorem tagged_orbits : orbitReadings (CT) B :=
  ⟨fun p v => (LC).parity p (actualFaithfulRep Z K A v),hc,
    (diagonal_labels (faithful_cover Z K A (LC))).mpr hd,
    (faithful_transforms Z K A (LC) B).mpr ht⟩

#print axioms XuGap.NativeSchwartz.calibration_from_tags
#print axioms XuGap.NativeSchwartz.tagged_detect
#print axioms XuGap.NativeSchwartz.tagged_orbits
end XuGap.NativeSchwartz

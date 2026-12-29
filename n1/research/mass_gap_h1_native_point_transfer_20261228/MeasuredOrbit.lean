import D4Bridge.LabelTransforms
import D4Bridge.LabelOrbits
import D4Bridge.CurrentCalibration

/-! Use the calibrated stress and the parity of its own labels in the orbit reconstruction. The limit in the normalization is for this same chart. -/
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

omit [MeasurableSpace Λ] in
include norm in
theorem faithful_detect : slotDetection (CT) :=
  detect_of_real_tests norm.real norm.all

include norm hc hd ht in
theorem calibrated_orbits : orbitReadings (CT) B :=
  ⟨norm.labelParity,hc,(diagonal_labels (faithful_cover Z K A L)).mpr hd,
    (faithful_transforms Z K A L B).mpr ht⟩

variable [IsTopologicalGroup Λ] [BorelSpace Λ] [LocallyCompactSpace Λ] [SecondCountableTopology Λ]

include norm hc hd ht in
theorem measured_limit : weakNormalization (CT) κ :=
  calibrated_current norm (faithful_cover Z K A L) (calibrated_orbits Z K A L B norm hc hd ht)

#print axioms XuGap.NativeSchwartz.faithful_detect
#print axioms XuGap.NativeSchwartz.calibrated_orbits
#print axioms XuGap.NativeSchwartz.measured_limit
end XuGap.NativeSchwartz

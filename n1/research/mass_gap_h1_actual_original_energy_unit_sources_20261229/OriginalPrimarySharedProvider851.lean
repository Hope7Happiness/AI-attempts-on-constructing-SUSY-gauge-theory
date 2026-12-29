import XuGap.ActualOriginalPrimarySeparatedTests851
import XuGap.OriginalSharedAngularWordEnergy851FromTests

/-! A typed shared B6 source from the literal primary Euclidean
separated functions and the actual full buffered physical words.
It constructs OrderedOPE, SurfaceRemainders, ProbeWard, and
AngularTranslation on precisely one original table and chart. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap
open NativeOriginalSpectatorWord947 NativeOriginalSpectatorRead947 NativeOriginalSpectatorSupports947
open NativeOriginalFreeSpectator947 NativeSchwartz
attribute [local instance] sphere_compact angularHilbert_finite angularProbability_prob
set_option maxHeartbeats 1200000
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    (C:MultipletChart Z F)
    [MeasurableSpace Λ] {B:SpinKinematics Z.action} {R:PointLorentz C B}
    (Y:SpecialTensor R) (P:PointParity R) (s:V)
local notation "ad" => admitted actualProfileSupport
local notation "GW" => ActualWord ad P
local notation "ρ" => wordRadius ad (NativeOriginalSpectatorSupports947.radius actualProfileSupport)
local notation "Q" => originalCharge (F:=F)
variable (one:ActualWord (admitted actualProfileSupport) P→V→ₗ[ℂ]ℂ) (two:ActualWord (admitted actualProfileSupport) P→SitePair→PairValue V)
    (detects:∀ v w,(∀ g,one g v=one g w)→v=w)
    (smooth:∀ g x,primaryOriginalSeparated g x→∀ a b,
      DifferentiableAt ℝ (fun y=>two g y a b) x)
    (wardOne:∀ b j g (p:Bool) v,P.sign v=(if p then -v else v)→
      originalOneWardResidual P.sign (admitted actualProfileSupport) (originalCharge (F:=F) b j) (originalCharge_odd P b j) one g v=0)
    (wardTwo:∀ b j g x,primaryOriginalSeparated g x→∀ (p t:Bool) v w,
      P.sign v=(if p then -v else v)→P.sign w=(if t then -w else w)→
      originalTwoWardResidual P.sign (admitted actualProfileSupport) (originalCharge (F:=F) b j) (originalCharge_odd P b j) two g x v w=0)
    (position:∀ g x,primaryOriginalSeparated g x→∀ a b j,
      fderiv ℝ (fun y=>two g y a b) x (euclidAxis j,0)=
        (if j=0 then Complex.I else 1)*two g x (F.vectorEnd (euclidAxis j) a) b ∧
      fderiv ℝ (fun y=>two g y a b) x (0,euclidAxis j)=
        (if j=0 then Complex.I else 1)*two g x a (F.vectorEnd (euclidAxis j) b))

local notation "oneF" => actualOriginalReflectedOne one
local notation "twoF" => actualOriginalReflectedTwo two
local notation "detF" => actualOriginalReflectedOne_detects one detects
local notation "smoothF" => actualOriginalReflectedTwo_smooth two smooth
local notation "hr" => fun g : GW => NativeOriginalSpectatorSupports947.radius_pos actualProfileSupport (Word.safe g)
local notation "Pₑ" => freeProbeEval oneF detF
local notation "Aₑ" => freeProbeSiteData ρ hr twoF smoothF
local notation "Tₑ" => actualOriginalPrimarySeparatedTests P one two detects smooth wardOne wardTwo position

include wardOne wardTwo position in
theorem originalPrimarySharedProvider
    {tb:TensorBasis V} {q d k m:ℕ} (W:TensorWindow tb q)
    (mem:CollisionSpace Y s (LinearMap.range W.restore))
    (out:Fin k→V) (coeff:OriginalCoeffIndex d q k→ℝ→ℂ)
    (hc:∀ j,Continuous (coeff j)) {δ:ℝ} (hδ:0<δ)
    (raw:∀ a b:V,a∈LinearMap.range W.restore→b∈LinearMap.range W.restore→
      ∀ g:GW,∃ M:ℝ,0≤M ∧ ∀ᶠ t in atTop,∀ ω:UnitSphere₃,
      ‖twoF g (relativeSite t ω.val) a b-oneF g
        (∑ j:OriginalCoeffIndex d q k,coeff j t • indexedMonomial d j.1 ω •
          W.read a j.2.1 • W.read b j.2.2.1 • out j.2.2.2)‖≤M*Real.exp (-δ*t))
    (Bnd:UnitSphere₃→V→V→ℝ)
    (hWord:∀ ω:UnitSphere₃,∀ hw:ω.val 0=0,∀ a b:V,
      a∈LinearMap.range W.restore→b∈LinearMap.range W.restore→
      ∀ᶠ t in atTop,∃ D:H→L[ℂ]H,‖D‖≤Bnd ω a b*Real.exp (-δ*t) ∧
        ∀ u∈exteriorWords Z,∀ v∈exteriorWords Z,
          Tendsto (fun j=>fullLineObservation C (actual_half_sites_distinct hw) a b t
            (J.buffered u) (J.buffered v) j -
            C.point (∑ j:OriginalCoeffIndex d q k,coeff j t • indexedMonomial d j.1 ω •
            W.read a j.2.1 • W.read b j.2.2.1 • out j.2.2.2) (J.buffered u) (J.buffered v))
              atTop (𝓝 ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ)) :
    let O := (originalCoefficientTable out coeff).extend W.read
    OrderedOPE Y (cartesianModes d) O Pₑ (Aₑ).angular s ∧
    SurfaceRemainders Y (cartesianModes d) O s ∧
    Nonempty (ProbeWard P Pₑ (Aₑ).angular) ∧
    AngularTranslation uniformAngle euclideanFlows F (Aₑ).angular := by
  letI : IsProbabilityMeasure uniformAngle.μ := angularProbability_prob
  let O:=originalCoefficientTable out coeff
  refine ⟨originalAngular_orderedFromRaw C Y s Pₑ Aₑ (cartesianModes d)
    (cartesianTable d) (O.extend W.read) _ mem euclideanFlows_axes ?_,?_,⟨(Tₑ).ward⟩,
    (Tₑ).translation euclideanFlows uniformAngle⟩
  · intro a b ha hb i
    exact originalCanonicalFreeRaw ρ hr oneF twoF detF smoothF out coeff W.read a b hδ
      (raw a b ha hb) i
  · exact surface_of_originalWordEnergy C Y s W O mem
      (originalCoefficientTable_integrable out coeff W.read hc) hδ Bnd
      (fun ω hw a b ha hb=>originalCanonicalWordEnergy C out coeff W.read a b ω hw δ (Bnd ω a b)
        (hWord ω hw a b ha hb))

#print axioms XuGap.originalPrimarySharedProvider
end XuGap

import XuGap.OriginalCanonicalFreeRaw851
import XuGap.OriginalCanonicalEnergyRaw851
import XuGap.OriginalAngularCartesian851Core
import XuGap.ActualTaggedOriginalEnergyUnit851

/-! One finite canonical original coordinate array is the source of
both actual exterior angular Ward and all-cut physical radial words.
Exterior support radius and finite-index Ward transfer are constructed,
not independently chosen data. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
open NativeOriginalFreeSpectator947
attribute [local instance] sphere_compact angularHilbert_finite angularProbability_prob
set_option maxHeartbeats 1200000

section General
variable {V τ H Λ ι G : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (Y : SpecialTensor R) (P : PointParity R)
    {s l : V} (src : ScalarSource C s l) (cap : CapLift Z.action)

variable (r:G→ℝ) (hr:∀ g,0<r g)
variable (one:G→V→ₗ[ℂ]ℂ) (two:G→SitePair→PairValue V)
    (detects:∀ v w,(∀ g,one g v=one g w)→v=w)
    (smooth:∀ g x,separatedAt (r g) x→∀ v w,
      DifferentiableAt ℝ (fun y=>two g y v w) x)
local notation "Pₑ" => freeProbeEval one detects
local notation "Aₑ" => freeProbeSiteData r hr two smooth

def originalShared_angularEnergyFromTests
    (tests:SeparatedTests P Pₑ Aₑ)
    {tb:TensorBasis V} {q d k m:ℕ} (W:TensorWindow tb q)
    (mem:CollisionSpace Y s (LinearMap.range W.restore))
    (out:Fin k→V) (coeff:OriginalCoeffIndex d q k→ℝ→ℂ)
    (hc:∀ j,Continuous (coeff j))
    {δ:ℝ} (hδ:0<δ)
    (raw:∀ a b:V,a∈LinearMap.range W.restore→b∈LinearMap.range W.restore→
      ∀ g:G,∃ C:ℝ,0≤C ∧ ∀ᶠ t in atTop,∀ ω:UnitSphere₃,
      ‖two g (relativeSite t ω.val) a b-one g
        (∑ j:OriginalCoeffIndex d q k,coeff j t • indexedMonomial d j.1 ω •
          W.read a j.2.1 • W.read b j.2.2.1 • out j.2.2.2)‖≤C*Real.exp (-δ*t))
    (Bnd:UnitSphere₃→V→V→ℝ)
    (read:UnitSphere₃→V→V→ℝ→J.resolution.smooth→J.resolution.smooth→ℂ)
    (hlim:∀ ω:UnitSphere₃,ω.val 0=0→∀ a b:V,
      a∈LinearMap.range W.restore→b∈LinearMap.range W.restore→
      ∀ t (u v:J.resolution.smooth),Tendsto (fun n:ℕ=>
        ⟪(u:H),C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) a b
          (Real.exp (-t)) n (v:H)⟫_ℂ) atTop (𝓝 (read ω a b t u v)))
    (hEnergy:∀ ω:UnitSphere₃,ω.val 0=0→∀ a b:V,
      a∈LinearMap.range W.restore→b∈LinearMap.range W.restore→
      ∀ᶠ t in atTop,∃ D:H→L[ℂ]H,‖D‖≤Bnd ω a b*Real.exp (-δ*t) ∧
        ∀ c,0<c→∀ u v:H,
          read ω a b t ((J.input c).includeBand u) ((J.input c).includeBand v) =
          C.point (∑ j:OriginalCoeffIndex d q k,coeff j t • indexedMonomial d j.1 ω •
            W.read a j.2.1 • W.read b j.2.2.1 • out j.2.2.2)
              ((J.input c).includeBand u) ((J.input c).includeBand v) +
            ⟪J.powerCut m c u,D (J.powerCut m c v)⟫_ℂ) :=
  let O := originalCoefficientTable out coeff
  let hRaw := fun (a b:V) (ha:a∈LinearMap.range W.restore) (hb:b∈LinearMap.range W.restore)
      (i:ProbeIndex G) => originalCanonicalFreeRaw r hr one two detects smooth
        out coeff W.read a b hδ (raw a b ha hb) i
  let hEn := fun (ω:UnitSphere₃) (hω:ω.val 0=0) (a b:V)
      (ha:a∈LinearMap.range W.restore) (hb:b∈LinearMap.range W.restore) =>
        originalCanonicalEnergyRaw C out coeff W.read a b ω δ (Bnd ω a b)
          (read ω a b) (hEnergy ω hω a b ha hb)
  fun {ω:UnitSphere₃} {u:WeylPair} (hw:ω.val 0=0) (hu:spinRay u 0=1)
      (hp:⟪ω.val,spinRay u⟫_ℝ=0) (fp:FinitePart) {c:ℝ} (hc₀:0<c) =>
    And.intro
      (originalAngular_cartesianFromRaw C src Y P Pₑ Aₑ W O mem
        tests.sums tests.undotted tests.dotted tests.position hRaw hu fp ω)
      (originalEnergy_fullUnitWords_fromSource C Y P src cap W O mem
        (originalCoefficientTable_integrable out coeff W.read hc) hδ Bnd read hlim hEn hw hu hp fp hc₀)
end General
#print axioms XuGap.originalShared_angularEnergyFromTests
end XuGap

import XuGap.NativeOriginalB7GroupedBasis948
import XuGap.NativeOriginalWordEnergySurface947
import XuGap.OriginalCanonicalFreeRaw851
import XuGap.OriginalAngularCartesian851Core

/-! The grouped Wilson table is the same original physical expansion:
the original exterior and buffered words are reused literally. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
open NativeOriginalFreeSpectator947 NativeSchwartz
attribute [local instance] sphere_compact angularHilbert_finite angularProbability_prob
set_option maxHeartbeats 1400000

variable {V τ H Λ ι G : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (Y : SpecialTensor R) (P : PointParity R)
    (A : PointRotation (F.rightHook.q (spinUnit 1)))
    {s : V} (r:G→ℝ) (hr:∀ g,0<r g)
    (one:G→V→ₗ[ℂ]ℂ) (two:G→SitePair→PairValue V)
    (detects:∀ v w,(∀ g,one g v=one g w)→v=w)
    (smooth:∀ g x,separatedAt (r g) x→∀ v w,
      DifferentiableAt ℝ (fun y=>two g y v w) x)
local notation "Pₑ" => freeProbeEval one detects
local notation "Aₑ" => freeProbeSiteData r hr two smooth

theorem nativeOriginalB7_groupedWordSurface
    {tb:TensorBasis V} {q d k m:ℕ} (W:TensorWindow tb q)
    (K : OrbitalLift (cartesianModes d) B)
    (mem:CollisionSpace Y s (LinearMap.range W.restore))
    (out:Fin k→V) (coeff:OriginalCoeffIndex d q k→ℝ→ℂ)
    (hc:∀ j,Continuous (coeff j))
    (hCov : ∀ t, (fun j => coeff j t) ∈ nativeCovariantCoordinates P A K out W.read)
    {δ:ℝ} (hδ:0<δ)
    (raw:∀ a b:V,a∈LinearMap.range W.restore→b∈LinearMap.range W.restore→
      ∀ g:G,∃ C:ℝ,0≤C ∧ ∀ᶠ t in atTop,∀ ω:UnitSphere₃,
      ‖two g (relativeSite t ω.val) a b-one g
        (∑ j:OriginalCoeffIndex d q k,coeff j t • indexedMonomial d j.1 ω •
          W.read a j.2.1 • W.read b j.2.2.1 • out j.2.2.2)‖≤C*Real.exp (-δ*t))
    (Bnd:UnitSphere₃→V→V→ℝ)
    (hWord : ∀ ω : UnitSphere₃, ∀ hw : ω.val 0 = 0, ∀ a b : V,
      a ∈ LinearMap.range W.restore → b ∈ LinearMap.range W.restore →
      ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
        ‖D‖ ≤ Bnd ω a b * Real.exp (-δ*t) ∧
        ∀ u ∈ exteriorWords Z, ∀ v ∈ exteriorWords Z,
          Tendsto (fun j => fullLineObservation C
            (actual_half_sites_distinct hw) a b t (J.buffered u) (J.buffered v) j -
            C.point (((originalCoefficientTable out coeff).extend W.read).value a b (1,(cartesianModes d).eval ω) t)
              (J.buffered u) (J.buffered v)) atTop
          (𝓝 ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ)) :
    let O := nativeGroupedCoefficientTable P A K out W.read coeff hCov
    OrderedOPE Y (cartesianModes d) (O.extend W.read) Pₑ (Aₑ).angular s ∧
      SurfaceRemainders Y (cartesianModes d) (O.extend W.read) s ∧
      WilsonAction P A K (O.extend W.read) := by
  letI : IsProbabilityMeasure uniformAngle.μ := angularProbability_prob
  let O := nativeGroupedCoefficientTable P A K out W.read coeff hCov
  have same := nativeGroupedCoefficientTable_value P A K out W.read coeff hCov
  have hInt : (O.extend W.read).integrable := by
    intro i t ht
    exact (nativeGroupedCoefficientTable_continuous P A K out W.read coeff hCov hc i).intervalIntegrable 0 t
  refine ⟨originalAngular_orderedFromRaw C Y s Pₑ Aₑ (cartesianModes d)
      (cartesianTable d) (O.extend W.read) (LinearMap.range W.restore)
      mem euclideanFlows_axes ?_, ?_, nativeGroupedCoefficientTable_action P A K out W.read coeff hCov⟩
  · intro a b ha hb i
    simpa only [O,same, sphereInput] using originalCanonicalFreeRaw r hr one two detects smooth
      out coeff W.read a b hδ (raw a b ha hb) i
  · apply surface_of_originalWordEnergy C Y s W O mem hInt hδ Bnd (m := m)
    simpa only [O,same] using hWord

#print axioms XuGap.nativeOriginalB7_groupedWordSurface
end XuGap

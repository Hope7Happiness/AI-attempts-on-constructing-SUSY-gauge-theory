import XuGap.ActualFaithfulSurfaceAdapter851
import XuGap.OriginalEnergyPairCoherence851
import XuGap.ActualTaggedScalarSource

/-! Actual original Energy/Operators smooth boundary table gives all
three surface words on ONE literal A2 chart. The (P) all-cut operator
remainder and coherence are outputs, not new independent assumptions.
The Euclidean analytic read limit and Energy weighted scalar expansion
are the named primary H1 source hypotheses. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
set_option maxHeartbeats 1000000
section General
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (Y : SpecialTensor R) (s : V)

theorem surface_of_originalEnergy
    {tb : TensorBasis V} {q d m : ℕ}
    (W : TensorWindow tb q) (O : SlotTable (AngularHilbert d) V q)
    (mem : CollisionSpace Y s (LinearMap.range W.restore))
    (hInt : (O.extend W.read).integrable)
    {δ : ℝ} (hδ : 0 < δ) (Bnd : UnitSphere₃ → V → V → ℝ)
    (read : UnitSphere₃ → V → V → ℝ → J.resolution.smooth → J.resolution.smooth → ℂ)
    (hlim : ∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ a b : V,
      a ∈ LinearMap.range W.restore → b ∈ LinearMap.range W.restore →
      ∀ t (u v : J.resolution.smooth), Tendsto (fun n : ℕ =>
        ⟪(u:H), C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) a b
          (Real.exp (-t)) n (v:H)⟫_ℂ)
        atTop (𝓝 (read ω a b t u v)))
    (hEnergy : ∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ a b : V,
      a ∈ LinearMap.range W.restore → b ∈ LinearMap.range W.restore →
      ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
        ‖D‖ ≤ Bnd ω a b * Real.exp (-δ*t) ∧
        ∀ c, 0 < c → ∀ u v : H,
          read ω a b t ((J.input c).includeBand u) ((J.input c).includeBand v) =
            C.point ((O.extend W.read).value a b (1,(cartesianModes d).eval ω) t)
              ((J.input c).includeBand u) ((J.input c).includeBand v) +
            ⟪J.powerCut m c u,D (J.powerCut m c v)⟫_ℂ) :
    SurfaceRemainders Y (cartesianModes d) (O.extend W.read) s := by
  apply surface_of_orderedPairs C Y s W O mem hInt hδ Bnd
  intro ω hw a b ha hb
  exact originalEnergy_pair_restore_fromCutLimit J C
    (halfSite ω) a b (fun t => (O.extend W.read).value a b (1,(cartesianModes d).eval ω) t)
    (read ω a b) (fun t => originalEnergy_line_pair_coherent C (halfSite_ne hw) a b t)
    (hlim ω hw a b ha hb) (hEnergy ω hw a b ha hb)
end General

variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] [MeasurableSpace L]
  {S:JointSpectrum H} (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (R:OriginalRealCompactTest→Bool→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (read:∀ f p w,R f p w=(Z.fields.smear (p,w) f.val).act)
  (hTag:∀ i,Z.fields.parity i=i.1)
  (B₀:ActualFreeScalarAnchors Z A)
variable {B : SpinKinematics Z.action}
  {P₀ : PointLorentz (actualFaithfulChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read)) B}
  (Y : SpecialTensor P₀)

/-- Specialize the whole physical source bridge to the exact A2 chart,
actual unshifted scalar and original angular finite table. -/
def actualTagged_surface_of_originalEnergy :=
  @surface_of_originalEnergy
    (ActualFaithfulFieldSpace Z.fields K A) OriginalRealCompactTest
    _ _ H _ _ _ L (Bool×W) _ _ S Z (actualFaithfulPointMultiplet Z.fields K A)
    (C := actualFaithfulChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read))
    (Y := Y) (s := actualFaithfulScalar Z K A B₀)

#print axioms XuGap.surface_of_originalEnergy
#print axioms XuGap.actualTagged_surface_of_originalEnergy
end XuGap

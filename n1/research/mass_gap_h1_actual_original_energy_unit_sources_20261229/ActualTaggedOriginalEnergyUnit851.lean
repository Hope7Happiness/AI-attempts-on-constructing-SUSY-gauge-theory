import XuGap.ActualOriginalEnergySurface851
import XuGap.OriginalEnergyFullUnitWords851

/-! The actual original energy/ordered boundary data, on the same A2
chart and the same scalar source, now supply the full unit-radius
identity directly. All three physical words are constructed, with no
independent all-cut hpair or separate choices of hInv, C or scalar. -/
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
    (Y : SpecialTensor R) (P : PointParity R)
    {s l : V} (src : ScalarSource C s l) (T : CapLift Z.action)

def originalEnergy_fullUnitWords_fromSource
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
            ⟪J.powerCut m c u,D (J.powerCut m c v)⟫_ℂ) :=
  fun {ω : UnitSphere₃} {u : WeylPair}
    (hw : ω.val 0=0) (hu : spinRay u 0=1) (hp : ⟪ω.val,spinRay u⟫_ℝ=0)
    (fp : FinitePart) {c : ℝ} (hc : 0<c) =>
    originalEnergy_fullUnitWords C Y P (cartesianModes d) (O.extend W.read)
      src T (surface_of_originalEnergy C Y s W O mem hInt hδ Bnd read hlim hEnergy)
      hw hu hp fp hc
end General

variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] [MeasurableSpace L]
  {S:JointSpectrum H} (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (R:OriginalRealCompactTest→Bool→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (read:∀ f p w,R f p w=(Z.fields.smear (p,w) f.val).act)
  (hTag:∀ i,Z.fields.parity i=i.1)
  (π:Bool→Module.End ℂ W)
  (hSum:∀ w,π false w+π true w=w)
  (hProj:∀ f p t w,R f t (π p w)=if p=t then R f t w else 0)
  (detect:∀ w:W,(∀ f t,R f t w=0)→w=0)
  (B₀:ActualFreeScalarAnchors Z A) (s:W)
  (hs:B₀.scalar=Finsupp.single (false,s) 1) (hse:π false s=s)
  (a:L→*Module.End ℂ W)
  (hMix:∀ g p w,(Z.mix g (p,w)).sum (fun j c=>c • j.2)=a g w)
  (hParity:∀ g p w j,j∈(Z.mix g (p,w)).support→j.1=p)
  (hInvariant:∀ g,a g s=s)
variable {B : SpinKinematics Z.action}
  {P₀ : PointLorentz (actualFaithfulChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read)) B}
  (Y : SpecialTensor P₀) (P:PointParity P₀) (T:CapLift Z.action)

def actualTagged_fullUnitWords_fromOriginalEnergy :=
  @originalEnergy_fullUnitWords_fromSource
    (ActualFaithfulFieldSpace Z.fields K A) OriginalRealCompactTest
    _ _ H _ _ _ L (Bool×W) _ _ S Z (actualFaithfulPointMultiplet Z.fields K A)
    (C := actualFaithfulChart Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read))
    (Y := Y) (P := P) (s := actualFaithfulScalar Z K A B₀)
    (l := actualFaithfulOne Z K A B₀)
    (src := actualTaggedScalarSource Z K A (ActualFreeLabelClosure.fromTagged Z.fields hTag R read)
      R read hTag π hSum hProj detect B₀ s hs hse a hMix hParity hInvariant)
    (T := T)

#print axioms XuGap.originalEnergy_fullUnitWords_fromSource
#print axioms XuGap.actualTagged_fullUnitWords_fromOriginalEnergy
end XuGap

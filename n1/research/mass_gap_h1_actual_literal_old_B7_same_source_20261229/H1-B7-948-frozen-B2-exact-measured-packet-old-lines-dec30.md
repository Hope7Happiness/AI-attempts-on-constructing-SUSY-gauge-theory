# Frozen B2 exact local old lines, original measured packet

Criterion version1.0 weight6 B2: “Construct B7 common collision and both oriented WilsonAlong separated sources, not assumed lines.” Named A2,A3,B1 (A1 transitive). Author recommends local grade1 only conditional on those declared original source contracts and verified root replay/independent frozen review; no U1 or unconditional H1. The actual mathematical measured Ward and Laurent sources, scalar finite part and compact field registration have independent peer approvals (u10,d01,u13,b1) and are derived from the original named analytic data, not new arbitrary B2-local hypotheses. Prior full original graph #1443 replay and 948 grouped source strict as exact durable notes. Final typed packet factorization below avoids huge specialization of the old common chart. This is a compositional exact Lean source proof, not one gigantic single declaration, and no uncompiled wrapper is counted.

Named sources: A1 same common faithful identity-augmented E, P₀/A₀ actual original reflected Euclidean free-probe words and actual selected physical C, chart spin action, actual group chosen SL2C universal cover so matrix faithful. A2 exact same actual F/Q/bar/FZ tensor normalized κ=+2, physical coordinate and generator, parity spin central hCent and common action. Actual local all-center original Symmetry Eq1/2 v and all separated W with central profile→0 yields ordinary compact rotation moment for same U=fzStress F κ. Formal Wick time x0=-original x4 and original standard lower Pauli gives exact nativeMeasuredMomentG=i·tb.axis, primary all-center ward mathematical source; 948 exact measured stress contraction uses actual orig annularMeasurement, literal c=−2iκ≠0, no independent phase. Primary Expansion Eq2 arbitrary fixed varpi for each k,pair and true annulus, error exponent >0 after r^(4+k); one common fixed finite output roster, exact typed nativeSeedFit produces old Laurent fit for every i. Unit Taylor and common graded order accounted independently. Actual full SiteWard and position from B1 original common free provider; A₀.angular is precisely the same L supplying B1 OrderedOPE. Packet builder construction nativeMeasuredReferencePacket uses same A₀/P₀, radial r, actual SiteWard and TensorLaw, inputs actual Cartesian Ward+finite fit just described. packet.shell.eval v i=P₀.eval i v rfl; packet.shell.move=W.move rfl; packet.point = actual nativeMeasuredPointComplete rfl. Packet's Dotted and point are definitions from shell, not independent guesses. Cartan exact from physicalFamilyRotationTests.M, rotation=tb.axis rfl. All rows use same actual compact spin frame: primary Symmetry and Operators actual D(1,U⁻¹) giving hQ,hBar,hJ,hX,hXs,hTensor,hPure (U13 independent accepted). No assumed rotation shell per u; original Reference947 pulls one φ and one shell by true compact frame and derives Cartan via nativeOriginalRayShellFromReference_cartan. B1 actual grouped common OrderedOPE, SurfaceRemainders and WilsonAction use same O (GroupWordSurface948 strict), exact hCov via original K20 common array and native Window.action (not projection). All source physical weighted words and raw exterior Euclidean reads share same original finite array. A3 same normalized scalar s, unit one, v≠0; Ring Thm2 finite part Φ0=ξ1+qY and selected mean gives ξ=v², same actual P₀ and fp; exact nativeGroupedWilsonIdentity preserves same physical scalar relation because grouped original coordinate constant mode is literally equal. Frame/tensor law are actual A1/A2 fields, not another V or separate Ward premise. B2 local source hypotheses are exactly these named primary physical source properties, reviewed separately from the formal adapters. All exact positional pairing inputs use that same C and A, same Y and actual field labels.

Final consumer nativeOriginalB7LinesFromReferencePacket Q chooses actual W=Q.point and Dotted=Q.dotted, not independent PointRotation and DottedContent; grouped O/O′ exact finite constant-mode equality transports X, then original FromReference947 and FromSurface947. Inspect original FromSurface947 (replayed root): fix spatial unit w then obtain actual gradient basis from original surface and X.source, choose one G₀, χ and a=originalB7FromOrdered before introducing u. Produce both j WilsonAlong columns at same n=G₀.order and same K=G₀.data. Only then introduce every normalized u orthogonal to w in a.rays. Use actual trace from original surface, X.sheet/mean, same ray source from the one G₀ basis, M word/order from exact original radial input, exact a.U.word(conj u)=ray.mean.U from same original table; actual shell transported by compact frame. CommonCollision is one witness for all ray directions (each TensorCollisionRay carries original WilsonAlong all c and fp fixed before u; no chosen per-cut witness). Thus B2 original graded lines constructed, not assumed. Packet consumer passes exact original statement through unchanged; it is not the weaker q-closed limit. Actual builder and consumer share definitionally equal point W, source eval/move, Cartesian Ward/finite fit and physical moment; B3 already strict consumer of precisely named original B2 lines. Independent local grade audits requested; no GitHub/scoring write by author.

Final author strict3 + strict4 + strict1 = 8 reports below. The earlier enormous direct-specialization draft was stopped after packet factoring, not counted, no reliance on it. Exact sources:

## NativeOriginalB7ReferencePacket948
```
426aed585b566ac1b4e4b31494099a3a0cd016c7e4f36718ecbc897326f47060  NativeOriginalB7ReferencePacket948.lean
2059 NativeOriginalB7ReferencePacket948.lean
import XuGap.NativeOriginalB7MeasuredShellComplete948
import XuGap.NativeOriginalB7ReferenceRegroup948

noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace Classical SchwartzMap FourierTransform
namespace XuGap
open NativeSchwartz NativeOriginalB7PhysicalAnnulus947 NativeOriginalB7ShellQuotient947
set_option maxHeartbeats 1700000
set_option synthInstance.maxHeartbeats 250000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} (P : PointParity R) (tb : TensorBasis V)
variable {T W I : Type} [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]

/-- A single reference shell has one point rotation and one dotted
content, determined rather than chosen independently. -/
structure NativeMeasuredReferencePacket (tests : RotationTests T)
    (φ : T →ₗ[ℂ] V →ₗ[ℂ] W) where
  shell : RotationShell F.fields tests φ I
  law : TensorLaw P tb
  cartan : ∀ i j, tests.M i j = if i=j then leftEigen i else 0
  rotation : shell.rotation = tb.axis diagonalRate

variable {P tb} {tests : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W}
    (Q : NativeMeasuredReferencePacket (I:=I) P tb tests φ)

def NativeMeasuredReferencePacket.point : PointRotation (F.rightHook.q (spinUnit 1)) :=
  nativeOriginalReferencePointRotation Q.shell

def NativeMeasuredReferencePacket.dotted :=
  nativeOriginalReferenceDottedContent Q.shell Q.law Q.rotation

theorem NativeMeasuredReferencePacket.point_act :
    Q.point.act = tb.axis diagonalRate := Q.rotation

#print axioms XuGap.NativeMeasuredReferencePacket.point
#print axioms XuGap.NativeMeasuredReferencePacket.dotted
#print axioms XuGap.NativeMeasuredReferencePacket.point_act
end XuGap
```

## NativeOriginalB7MeasuredReferencePacket948
```
05860016811ba41221e78796818d0c76da546cfdb6d975e40c9395c10ccc3253  NativeOriginalB7MeasuredReferencePacket948.lean
3537 NativeOriginalB7MeasuredReferencePacket948.lean
import XuGap.NativeOriginalB7ReferencePacket948

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate Classical SchwartzMap FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7PhysicalAnnulus947 NativeOriginalB7ShellQuotient947
set_option maxHeartbeats 1500000
set_option synthInstance.maxHeartbeats 250000
variable {V τ H Λ ι I : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R) (A₀ : SiteData I V) (P₀ : Separated I V)
variable (s : ℕ → ℝ) (pos : ∀ n,0<s n)
local instance packetShapeAdd : AddCommGroup AnnularShape :=
  Submodule.addCommGroup (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance packetShapeMod : Module ℂ AnnularShape :=
  Submodule.module (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance packetFamilyAdd : AddCommGroup (PhysicalShapeFamily s) :=
  Submodule.addCommGroup (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
local instance packetFamilyMod : Module ℂ (PhysicalShapeFamily s) :=
  Submodule.module (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
variable (d : A₀.positionLaw (fun j=>F.vectorEnd (euclidAxis j)))
    (hs : Tendsto s atTop (𝓝 0))
    (W : SiteWard P₀ A₀ (F.bar 1) P.sign)
    (tb : TensorBasis V) (κ : ℝ) (hk : κ≠0)
    (ward : ∀ O i, ∀ᶠ n in atTop,
      nativeMeasuredMomentG (annularMeasurement A₀ s O) (fzStress F κ) n i =
        P₀.eval i (Complex.I • tb.axis diagonalRate O))
    (fit : ∀ k : ℤ, ∀ (h : AnnularShape) (v y : V),
      ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
        ∀ i, Tendsto (fun n => nativePhysicalRead A₀ s n
          (familyCutoffJet (fun n => (s n : ℂ)) k h) v y i - P₀.eval i (Y n)) atTop (𝓝 0))
/-- Construct the sole measured packet from actual primary Cartesian
rotation and finite seed fit. The packet is not an extra B2 input. -/
def nativeMeasuredReferencePacket (law : TensorLaw P tb) :
    NativeMeasuredReferencePacket (I:=I) P tb (physicalFamilyRotationTests s pos)
      (shellPhi F.fields (physicalFamilyRotationTests s pos)) where
  shell := nativeMeasuredShellComplete P A₀ P₀ s pos d hs W tb κ hk ward fit
  law := law
  cartan := nativeMeasuredCartan s pos
  rotation := rfl

theorem nativeMeasuredReferencePacket_eval (law : TensorLaw P tb) (i : I) (v : V) :
    (nativeMeasuredReferencePacket P A₀ P₀ s pos d hs W tb κ hk ward fit law).shell.eval v i =
      P₀.eval i v := rfl

theorem nativeMeasuredReferencePacket_move (law : TensorLaw P tb) :
    (nativeMeasuredReferencePacket P A₀ P₀ s pos d hs W tb κ hk ward fit law).shell.move =
      W.move := rfl

theorem nativeMeasuredReferencePacket_point (law : TensorLaw P tb) :
    (nativeMeasuredReferencePacket P A₀ P₀ s pos d hs W tb κ hk ward fit law).point =
      nativeMeasuredPointComplete P A₀ P₀ s pos d hs W tb κ hk ward fit := rfl

#print axioms XuGap.NativeSchwartz.nativeMeasuredReferencePacket_eval
#print axioms XuGap.NativeSchwartz.nativeMeasuredReferencePacket_move
#print axioms XuGap.NativeSchwartz.nativeMeasuredReferencePacket_point
#print axioms XuGap.NativeSchwartz.nativeMeasuredReferencePacket
end XuGap.NativeSchwartz
```

## NativeOriginalB7LinesFromReferencePacket948
```
d35749cd6dafea7e440724e976ff19109bc3ccbf1e636f460900f09f1430b35e  NativeOriginalB7LinesFromReferencePacket948.lean
4186 NativeOriginalB7LinesFromReferencePacket948.lean
import XuGap.NativeOriginalB7ReferencePacket948
import XuGap.NativeOriginalB7WilsonRegroupIdentity947

noncomputable section
open MeasureTheory Filter Topology
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} (Y : SpecialTensor R)
    (p₀ : ∀ i j,C.HasParity false (F.J i j))
attribute [local instance] sphere_compact
variable {α : Type} {ρ : SphereLaw} {flows : SphereFlows α}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [Fintype α] {A : AngleModes ρ flows E}
    {I : Type} {P₀ : Separated I V} {L : I → ℝ → SpherePair V}
    {O O' : WilsonTable E V} {s one : V} {fp : FinitePart}
variable (d : OrderedOPE Y A O P₀ L s)
variable {P : PointParity R} {B₀ : TensorBasis V}
variable {E' W' I' : Type} [AddCommGroup E'] [Module ℂ E'] [AddCommGroup W'] [Module ℂ W']
    {T : RotationTests E'} {φ : E' →ₗ[ℂ] V →ₗ[ℂ] W'}
    (Q : NativeMeasuredReferencePacket (I:=I') P B₀ T φ)
variable (probe : ProbeWard P P₀ L) {K₀ : OrbitalLift A B} (H₀ : WilsonAction P Q.point K₀ O)
    (tr : AngularTranslation ρ flows F L)
    (cap : CapLift Z.action) (h : R.Weights)
variable (X : WilsonIdentity R O' fp s one)
    (same : ∀ t, O'.value s s (1,0) t = O.value s s (1,0) t) (surface : SurfaceRemainders Y A O s)
variable (p : (nativeOriginalOldSpinMultiplet Y p₀).tensorFields)
    (faithful : Function.Injective B.matrix) (hCent : R.act B.central=P.sign)
/- The same actual original compact dotted frame acts on the whole
common labelled field space. The defining spin matrix is the frame
inverse of the frame with columns conj u and oppositeColumn u. Actual charge/current/
scalar/anchored tensor covariance reads below give all ten old slots
and their exact derivative covariance by the mixed bracket; hPure
is the same original finite tensor table. No measured Ward per ray. -/
variable (frame : ∀ u : WeylPair,∀ _hu : spinRay u 0=1,V ≃ₗ[ℂ] V)
    (hQ : ∀ u hu i v,frame u hu (F.Q i v)=F.Q i (frame u hu v))
    (hBar : ∀ u hu z v,frame u hu (F.rightHook.q z v)=
      F.rightHook.q (nativeInverseDottedFrame u z) (frame u hu v))
    (hJ : ∀ u hu i z,frame u hu (F.rightHook.j i z)=
      F.rightHook.j i (nativeInverseDottedFrame u z))
    (hX : ∀ u hu,frame u hu F.X=F.X)
    (hXs : ∀ u hu,frame u hu F.Xstar=F.Xstar)
    (hTensor : ∀ u hu d,frame u hu (Y.table (dottedMonomial 4 d)) =
      Y.table (dottedMonomial 4 (nativeInverseDottedFrame u d)))
    (hPure : ∀ u hu k a d,frame u hu (B₀.inject k
      (spinPairPower (B₀.L.undotted k) (B₀.L.dotted k) a d)) =
      B₀.inject k (spinPairPower (B₀.L.undotted k) (B₀.L.dotted k) a (nativeInverseDottedFrame u d)))

include d probe H₀ tr cap X same surface faithful hCent Q frame hQ hBar hJ hX hXs hTensor hPure in
/-- Literal original B7 collision-line result from one true measured
reference shell, transported only by the original compact dotted
action before completing the all-ray old a.rays field. -/
theorem nativeOriginalB7LinesFromReferencePacket :
    ∀ w : Momentum, ‖w‖=1 → w 0=0 →
      ∃ (K : UnitGradient A.expansion (Q.dotted.spin h) P₀ (H →L[ℂ] H)) (n : ℕ)
        (a : CommonCollision (nativeOriginalOldSpinMultiplet Y p₀) K fp one (C.mean s)),
        (let x := (1/2:ℝ) • spatialPart w
         ∀ j, WilsonAlong J n (K.ray (spinUnit j))
           (C.logN x s (F.oneForm (spaceVector x) (spinUnit j)))) ∧ a.rays p w s := by
  exact nativeOriginalB7LinesFromReference Y p₀ d probe H₀ tr cap h Q.dotted
    (nativeWilsonIdentity_same P₀ fp _ _ s X same) surface p faithful hCent
      T φ Q.shell Q.law Q.cartan Q.rotation frame hQ hBar hJ hX hXs hTensor hPure

#print axioms XuGap.nativeOriginalB7LinesFromReferencePacket
end XuGap
```

Independent frozen local grade audits completed: B1 source and U13 both ACCEPT grade1 relative named A1/A2/A3/B1. Both verified packet exact sources/hashes, same P₀.eval/W.move/point rfl, same Dotted from shell, original scalar constant-mode equality, one G₀/K/n/a before every u, actual M from original radial source, both dotted columns, actual compact shell transport. B1 notes that B2 chooses its G₀ once from same actual d/surface; no stronger claim of definitional identity to B1's Classical.choice is made or required by frozen criterion. No new B2-local unresolved supplier. Root independent replay/merge required before diagnostic +1.5; no score writes or unconditional H1/U1.

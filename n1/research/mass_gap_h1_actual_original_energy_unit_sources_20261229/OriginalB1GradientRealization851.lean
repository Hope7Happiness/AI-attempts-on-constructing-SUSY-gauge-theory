import XuGap.OriginalEnergyFullUnitWords851
import XuGap.WilsonStabilizer
import XuGap.AngularColumn

/-! Complete typed B1 angular displacement, compact stabilizer, and
the common physical linear dotted gradient column. No independent
B2 mean relation or choice of the collision primitive is made. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap
set_option maxHeartbeats 1200000
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    (C:MultipletChart Z F)
    [MeasurableSpace Λ] {B:SpinKinematics Z.action} {R:PointLorentz C B}
    (Y:SpecialTensor R) (P:PointParity R)
    {s l:V} (src:ScalarSource C s l)
variable {α E I:Type} {G:SphereFlows α} {ρ:SphereLaw}
    [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E] [Fintype α]
    (A:AngleModes ρ G E) (O:WilsonTable E V)
    {P₀:Separated I V} {L:I→ℝ→SpherePair V}
    (d:OrderedOPE Y A O P₀ L s) (p₀:ProbeWard P P₀ L) (tr:AngularTranslation ρ G F L)
    (surface:SurfaceRemainders Y A O s)
    {W:PointRotation (F.rightHook.q (spinUnit 1))} {K:OrbitalLift A B}
    (action:WilsonAction P W K O) (hs:∀ g,R.act g s=s) (h:R.Weights) (T:CapLift Z.action)
    {ω:UnitSphere₃} (hw:ω.val 0=0)

/-- One complete gradient basis is realized before any polarization
or spinor is chosen; both ordered gradient words are actual fields
at the same half-unit separation. -/
noncomputable def originalB1GradientOPE : GradientOPE C s (halfSite ω) P₀ E :=
  let G₀ := Classical.choice (ShortGradient.realize src.scalar.1 (halfSite_ne hw)
      (surface.basis src hw))
  (A.column d.vector).pair G₀ (halfSite_ne hw)

/-- The B1 linear angular/radial primitive is independent of the
choice of future B2 reference v and its DottedSpin. -/
def originalB1UnitGradient (D:DottedSpin V WeylPair) (v:V) :
    UnitGradient A.expansion D P₀ (H→L[ℂ]H) where
  w:=ω
  v:=v
  i:=C.onCut 1
  N:=(originalB1GradientOPE C Y src A O d surface hw).N
  L:=(originalB1GradientOPE C Y src A O d surface hw).matrix
  hL:=(originalB1GradientOPE C Y src A O d surface hw).test
  ray:=(originalB1GradientOPE C Y src A O d surface hw).ray
  lin:=(originalB1GradientOPE C Y src A O d surface hw).lin
  hlin:=(originalB1GradientOPE C Y src A O d surface hw).hlin

theorem originalB1UnitGradient_along (D:DottedSpin V WeylPair) (v:V) (z:WeylPair):
    WilsonAlong J (originalB1GradientOPE C Y src A O d surface hw).order
      ((originalB1UnitGradient C Y src A O d surface hw D v).ray z)
      (C.logN (halfSite ω) s (F.oneForm (spaceVector (halfSite ω)) z)) :=
  (originalB1GradientOPE C Y src A O d surface hw).along z

variable {u:WeylPair} (hu:spinRay u 0=1) (hp:⟪ω.val,spinRay u⟫_ℝ=0)
/- Actual typed angular primitive and boost stabilizer from the
same grouped equivariant coefficient table, including its adjoint
mode action. The stabilizer does not use a mean/collision relation. -/
include action hs T hw hp in
theorem originalB1AngularStabilizer :
    AngularStabilizer (d.motion src p₀ hu tr) ((B.rest hu).pointBoost P h) ω :=
  action.stabilizer src p₀ hu d tr (B.rest hu) hs T h hw hp

#print axioms XuGap.originalB1GradientOPE
#print axioms XuGap.originalB1UnitGradient
#print axioms XuGap.originalB1UnitGradient_along
#print axioms XuGap.originalB1AngularStabilizer
end XuGap

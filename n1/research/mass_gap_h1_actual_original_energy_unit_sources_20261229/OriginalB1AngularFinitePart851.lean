import XuGap.OriginalB1GradientRealization851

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


variable {u:WeylPair} (hu:spinRay u 0=1) (hp:⟪ω.val,spinRay u⟫_ℝ=0)
    (fp:FinitePart) (D:DottedSpin V WeylPair) (v:V)

/-- Actual angular finite part with the very same UnitGradient that
contains the common physical radial basis. The primitive parity and
weight two follow from the literal grouped finite stabilizer. -/
theorem originalB1AngularFinitePart
    (st:AngularStabilizer (d.motion src p₀ hu tr) ((B.rest hu).pointBoost P h) ω) :
    let K₀:=originalB1UnitGradient C Y src A O d surface hw D v
    let M:=d.motion src p₀ hu tr
    M.U.part fp (A.eval ω)=F.nullD u (K₀.angular fp (conj u))+
      F.rightHook.q (oppositeColumn u) (M.primitive fp ω) ∧
      ((B.rest hu).pointBoost P h).parity (M.primitive fp ω)=M.primitive fp ω ∧
      ((B.rest hu).pointBoost P h).Weight 2 (M.primitive fp ω) := by
  let K₀:=originalB1UnitGradient C Y src A O d surface hw D v
  let M:=d.motion src p₀ hu tr
  refine ⟨?_,M.point_weights fp ω ((B.rest hu).pointBoost P h) st.parity st.boost⟩
  exact M.displacement fp ω K₀.L K₀.hL

#print axioms XuGap.originalB1AngularFinitePart
end XuGap

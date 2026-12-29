import XuGap.NativeOriginalB7RayShellReference947
import XuGap.NativeOriginalB7CompactDottedFields947
import XuGap.NativeOriginalB7LinesFromSurface947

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
    {O : WilsonTable E V} {s one : V} {fp : FinitePart}
variable (d : OrderedOPE Y A O P₀ L s)
variable {P : PointParity R} {W : PointRotation (F.rightHook.q (spinUnit 1))}
    (probe : ProbeWard P P₀ L) {K₀ : OrbitalLift A B} (H₀ : WilsonAction P W K₀ O)
    (tr : AngularTranslation ρ flows F L)
    (cap : CapLift Z.action) (h : R.Weights) {D : LeftCasimir P W} (D₀ : DottedContent D)
variable (X : WilsonIdentity R O fp s one) (surface : SurfaceRemainders Y A O s)
variable (p : (nativeOriginalOldSpinMultiplet Y p₀).tensorFields)
    (faithful : Function.Injective B.matrix) (hCent : R.act B.central=P.sign)

variable {E' W' I' : Type} [AddCommGroup E'] [Module ℂ E'] [AddCommGroup W'] [Module ℂ W']
    (T : RotationTests E') (φ : E' →ₗ[ℂ] V →ₗ[ℂ] W')
    (referenceShell : RotationShell F.fields T φ I')
variable {B₀ : TensorBasis V} (law : TensorLaw P B₀)
variable (hM : ∀ i j,T.M i j=if i=j then leftEigen i else 0)
    (hRot : referenceShell.rotation=B₀.axis diagonalRate)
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

include d probe H₀ tr cap X surface faithful hCent T φ referenceShell law hM hRot frame hQ hBar hJ hX hXs hTensor hPure in
/-- Literal original B7 collision-line result from one true measured
reference shell, transported only by the original compact dotted
action before completing the all-ray old a.rays field. -/
theorem nativeOriginalB7LinesFromReference :
    ∀ w : Momentum, ‖w‖=1 → w 0=0 →
      ∃ (K : UnitGradient A.expansion (D₀.spin h) P₀ (H →L[ℂ] H)) (n : ℕ)
        (a : CommonCollision (nativeOriginalOldSpinMultiplet Y p₀) K fp one (C.mean s)),
        (let x := (1/2:ℝ) • spatialPart w
         ∀ j, WilsonAlong J n (K.ray (spinUnit j))
           (C.logN x s (F.oneForm (spaceVector x) (spinUnit j)))) ∧ a.rays p w s := by
  apply nativeOriginalB7LinesFromSurface Y p₀ d probe H₀ tr cap h D₀ X surface p faithful hCent
    T (fun u hu=>commonPullMiddle (frame u hu) φ)
    (fun u hu=>nativeOriginalRayShellFromReference Y p₀ referenceShell hu
      (frame u hu) (nativeOriginalCompactDotted_fields Y p₀ hu (frame u hu)
        (hQ u hu) (hBar u hu) (hJ u hu) (hX u hu) (hXs u hu) (hTensor u hu)))
  intro u hu
  exact nativeOriginalRayShellFromReference_cartan Y p₀ law referenceShell hu
    (frame u hu) (nativeInverseDottedFrame u)
      (nativeOriginalCompactDotted_fields Y p₀ hu (frame u hu)
        (hQ u hu) (hBar u hu) (hJ u hu) (hX u hu) (hXs u hu) (hTensor u hu))
      (hPure u hu) hM hRot

#print axioms XuGap.nativeOriginalB7LinesFromReference
end XuGap

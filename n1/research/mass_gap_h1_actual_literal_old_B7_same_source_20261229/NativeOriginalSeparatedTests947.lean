import XuGap.NativeOriginalFreeSpectatorPosition947
noncomputable section
namespace XuGap.NativeOriginalFreeSpectator947
open scoped ComplexConjugate InnerProductSpace
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R)
variable {G : Type} (r : G → ℝ) (hr : ∀ g,0<r g)
variable (one : G → V →ₗ[ℂ] ℂ) (two : G → SitePair → PairValue V)
    (hDet : ∀ v w, (∀ g,one g v=one g w) → v=w)
    (hSmooth : ∀ g x, separatedAt (r g) x → ∀ v w,
      DifferentiableAt ℝ (fun y => two g y v w) x)

/-- The four literal original coordinate charges on the same
faithful common labels. Generator move is the original finite
spectator-FIRST graded word variation, not a fitted probe. -/
def originalCharge (b : Bool) (i : Fin 2) : Module.End ℂ V :=
  if b then F.bar i else F.Q i

variable (move : Bool → Fin 2 → G → ProbeIndex G)
    (hOne : ∀ b j g v, one g (originalCharge (F:=F) b j v)=
      Finsupp.linearCombination ℂ one (move b j g) v)
    (hTwo : ∀ b j g x, separatedAt (r g) x → ∀ v w,
      Finsupp.linearCombination ℂ (fun k => two k x) (move b j g) v w =
        two g x (originalCharge (F:=F) b j v) w+
          two g x (P.sign v) (originalCharge (F:=F) b j w))
    (hPos : ∀ g x, separatedAt (r g) x → ∀ v w j,
      fderiv ℝ (fun y => two g y v w) x (euclidAxis j,0) =
        wickPhase j * two g x (F.vectorEnd (euclidAxis j) v) w ∧
      fderiv ℝ (fun y => two g y v w) x (0,euclidAxis j) =
        wickPhase j * two g x v (F.vectorEnd (euclidAxis j) w))

/-- Literal official four-charge separated input on the free
common spectator span. All raw generator identities are the
original exact analytic point source; the whole-family mixed
and differentiated laws are derived, not extra supplied structs. -/
def nativeOriginalSeparatedTests :
    SeparatedTests P (freeProbeEval one hDet) (freeProbeSiteData r hr two hSmooth) where
  sums := freeProbeSiteSum r hr one two hDet hSmooth
  undotted i := by
    exact freeProbeSiteWard r hr one two hDet hSmooth (F.Q i) P.sign
      (move false i) (by simpa [originalCharge] using hOne false i)
      (by simpa [originalCharge] using hTwo false i)
  dotted i := by
    exact freeProbeSiteWard r hr one two hDet hSmooth (F.bar i) P.sign
      (move true i) (by simpa [originalCharge] using hOne true i)
      (by simpa [originalCharge] using hTwo true i)
  position := freeProbe_positionLaw r hr two hSmooth
    (fun j => F.vectorEnd (euclidAxis j)) hPos

#print axioms XuGap.NativeOriginalFreeSpectator947.nativeOriginalSeparatedTests
end XuGap.NativeOriginalFreeSpectator947

import XuGap.NativeOriginalB7PrimitiveCompatibility947
import XuGap.ChiralProduct
import XuGap.PolarizedCollision
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} (Y : SpecialTensor R)
    (p₀ : ∀ i j, C.HasParity false (F.J i j))
variable {P : PointParity R} {W : PointRotation (F.rightHook.q (spinUnit 1))}
    (h : R.Weights) {D : LeftCasimir P W} (A : DottedContent D)
variable {I : Type} {P₀ : Separated I V} {Φ : AngularWord P₀ Unit}
    {L : FinitePart} {s one : V}
variable (X : ChiralProduct P W s one Φ L)

/-- Exact older B1 DottedDecomposition from the SAME newer actual
DottedContent and ChiralProduct root. No independent tensor/column
or choice of a primitive is inserted. -/
def nativeOriginalB7DottedDecomposition :
    DottedDecomposition (nativeOriginalOldSpinMultiplet Y p₀) (A.spin h) X.Y where
  charge := spinColumn_unit F.bar 1
  scalar g := by
    change R.act g (F.rightHook.q (spinUnit 1) X.Y) = F.rightHook.q (spinUnit 1) X.Y
    rw [← X.relation]
    exact (X.average.sub X.one ((C.mean s)^2)).fixed g
  casimir g w := A.rotate g w
  first w := by
    change A.plus 0 (D.source h w) =
      A.blocks 1 0 (D.source h w) (dottedOne (spinUnit 0))
    rw [dottedOne_zero]
    rfl
  spin g w z := by
    change R.act g (A.blocks 1 0 (D.source h w) (dottedOne z)) =
      A.blocks 1 0 (D.source h w) (dottedOne (dottedMap (B.matrix g) z))
    rw [dottedOne_power,dottedOne_power]
    exact A.covariant 1 0 (D.source h w) g z
  tensors k := by
    let i : Fin (2*k+3+1) := ⟨k+1,by omega⟩
    refine ⟨A.blocks (2*k+3) i (D.source h X.Y),?_,?_⟩
    · intro g z
      exact A.covariant (2*k+3) i (D.source h X.Y) g z
    · change A.blocks (2*k+3) i (D.source h X.Y) (dottedBasis (2*k+3) i) = _
      rfl

theorem nativeOriginalB7_statistics (hCent : R.act B.central=P.sign) :
    (nativeOriginalOldSpinMultiplet Y p₀).statistics := by
  intro v hv
  apply P.even
  exact hCent ▸ hv

theorem nativeOriginalB7_oddStatistics (hCent : R.act B.central=P.sign) :
    (nativeOriginalOldSpinMultiplet Y p₀).oddStatistics := by
  intro v hv
  apply P.negative_field
  exact hCent ▸ hv

#print axioms XuGap.nativeOriginalB7DottedDecomposition
#print axioms XuGap.nativeOriginalB7_statistics
#print axioms XuGap.nativeOriginalB7_oddStatistics
end XuGap

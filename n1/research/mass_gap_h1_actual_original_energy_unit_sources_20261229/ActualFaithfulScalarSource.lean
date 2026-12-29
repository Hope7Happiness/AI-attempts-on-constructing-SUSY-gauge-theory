import XuGap.ActualFaithfulScalarAnchors
import XuGap.ScalarSource
import XuGap.ScalarFrame
import XuGap.PointLorentz
noncomputable section
open MeasureTheory
open scoped InnerProductSpace ComplexConjugate SchwartzMap
namespace XuGap
variable {H ι L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [Group L] [TopologicalSpace L] {S:JointSpectrum H} (Z:ContinuumSector S L ι)
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)
variable (B:ActualFreeScalarAnchors Z A)
theorem actualFaithfulOne_identity:
    ScalarIdentity (actualFaithfulPointMultiplet Z.fields K A) (actualFaithfulOne Z K A B):=by
  constructor
  · intro f
    exact B.one_odd_zero f
  · intro f
    exact ⟨∫ x,f.val x,B.one_read f⟩
theorem actualFaithfulOne_normalized:(actualFaithfulChart Z K A L₀).normalizedUnit (actualFaithfulOne Z K A B):=
  actualFaithfulOne_compact Z K A L₀ B
theorem actualFaithfulScalar_hasParity:(actualFaithfulChart Z K A L₀).HasParity false (actualFaithfulScalar Z K A B):=by
  apply MultipletChart.parity_iff.mpr
  refine ⟨fun f=>B.scalar_odd_zero f,Or.inl ?_⟩
  exact L₀.parity _ _
theorem actualFaithfulScalar_source
    (hInv:∀ g,(actualFaithfulChart Z K A L₀).contravariant g (actualFaithfulScalar Z K A B) (actualFaithfulScalar Z K A B)):
    ScalarSource (actualFaithfulChart Z K A L₀) (actualFaithfulScalar Z K A B) (actualFaithfulOne Z K A B) :=by
  let C:=actualFaithfulChart Z K A L₀
  have ho:=actualFaithfulOne_identity Z K A B
  have hn:=actualFaithfulOne_normalized Z K A L₀ B
  exact ⟨actualFaithfulScalar_hasParity Z K A L₀ B,C.unit_parity ho hn,
    B.scalar_read,ho.trivial,C.unit_entry ho hn,hInv⟩
variable [MeasurableSpace L] {P : SpinKinematics Z.action}
theorem actualFaithfulScalar_source_ofLorentz
    (R:PointLorentz (actualFaithfulChart Z K A L₀) P)
    (hfix:∀ g,R.act g (actualFaithfulScalar Z K A B)=actualFaithfulScalar Z K A B):
    ScalarSource (actualFaithfulChart Z K A L₀) (actualFaithfulScalar Z K A B) (actualFaithfulOne Z K A B):=
  actualFaithfulScalar_source Z K A L₀ B (fun g => by
    simpa only [hfix g] using R.field g (actualFaithfulScalar Z K A B))
#print axioms XuGap.actualFaithfulScalar_source_ofLorentz
#print axioms XuGap.actualFaithfulOne_identity
#print axioms XuGap.actualFaithfulOne_normalized
#print axioms XuGap.actualFaithfulScalar_hasParity
#print axioms XuGap.actualFaithfulScalar_source
end XuGap

import XuGap.ActualGraphPlateauWords
import XuGap.ActualGraphCyclicFromRegularization
noncomputable section
open Filter Topology MeasureTheory Set
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)
variable
  (hGround:S.cut 0 F.vacuum=F.vacuum)
  (hAtom:∀ (y:Momentum) (A:F.fields univ),∃ B:F.fields univ,∀ v:S.resolution.smooth,
    S.translate y (A.val.act v)=B.val.act (S.translate y v))
include hGround hAtom in
theorem actualGraphCyclic_from_HilbertAtoms
    (hDense:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H)):F.cyclic:=by
  apply actualGraphCyclic_of_regularizing_words F hDense (actualGraphPlateauMap S)
  · intro n m
    refine ⟨_,by positivity,fun v=>actualGraphPlateauMap_bound S n m v⟩
  · exact actualGraphPlateauMap_approx S
  · exact actualGraphPlateau_words F hGround hAtom
#print axioms XuGap.actualGraphCyclic_from_HilbertAtoms
end XuGap

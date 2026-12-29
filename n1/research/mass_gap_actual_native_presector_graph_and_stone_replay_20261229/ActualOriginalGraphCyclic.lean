import XuGap.ActualGraphCyclicFromAtoms
import XuGap.ActualContinuumSmearShift

noncomputable section
open Filter Topology Set
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)
  (hGround:S.cut 0 F.vacuum=F.vacuum)
  (hTrans:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
    ∀ (y:Momentum) (v:S.resolution.smooth),
      S.translate y ((F.smear i f).act v)=
      (F.smear i (actualTestShift y f)).act (S.translate y v))
include hTrans in
theorem actualOriginalAtom_translate (y:Momentum) (A:F.fields univ):
    ∃ B:F.fields univ,∀ v:S.resolution.smooth,S.translate y (A.val.act v)=
      B.val.act (S.translate y v):=by
  obtain ⟨i,f,hf,_,he⟩:=A.property
  let B:F.fields univ:=⟨F.smear i (actualTestShift y f),⟨i,actualTestShift y f,
    actualTestShift_compact f hf y,subset_univ _,rfl⟩⟩
  refine ⟨B,fun v=>?_⟩
  change S.translate y (A.val.act v)=(F.smear i (actualTestShift y f)).act (S.translate y v)
  rw [he,hTrans i f hf y]
include hGround hTrans in
theorem actualGraphCyclic_from_originalHilbert
    (hDense:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H)):F.cyclic:=
  actualGraphCyclic_from_HilbertAtoms F hGround (actualOriginalAtom_translate F hTrans) hDense
#print axioms XuGap.actualOriginalAtom_translate
#print axioms XuGap.actualGraphCyclic_from_originalHilbert
end XuGap

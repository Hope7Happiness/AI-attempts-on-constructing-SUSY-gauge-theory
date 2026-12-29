import XuGap.ActualGeneratedTranslate
import XuGap.ActualGraphRiemannRead
noncomputable section
open Filter Topology Set
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)
variable
  (hGround:S.cut 0 F.vacuum=F.vacuum)
  (hAtom:∀ (y:Momentum) (A:F.fields univ),∃ B:F.fields univ,∀ v:S.resolution.smooth,
    S.translate y (A.val.act v)=B.val.act (S.translate y v))
include hGround hAtom in
theorem actualGraphRiemannRead_mem (K n:ℕ) (w:S.resolution.smooth) (hw:w∈F.generated):
    actualGraphRiemannRead S K n w∈F.generated:=by
  exact actualFiniteTimeSymbol_graphWord S F (actualGenerated_timeWave F hGround hAtom)
    (actualRiemannNumber n) (actualRiemannCoeff (actualGraphRiemannTest K) n)
    (actualRiemannTime n) w hw

include hGround hAtom in
theorem actualGraphPlateau_words (K:ℕ) (w:S.resolution.smooth) (hw:w∈F.generated)
    (m:ℕ) (ε:ℝ) (hε:0<ε):
    ∃ z∈F.generated,S.resolution.pieces.p m (z-actualGraphPlateauMap S K w)<ε:=by
  obtain ⟨n,hn⟩:=((actualGraphRiemannRead_limit S K m w).eventually (gt_mem_nhds hε)).exists
  exact ⟨actualGraphRiemannRead S K n w,actualGraphRiemannRead_mem F hGround hAtom K n w hw,hn⟩
#print axioms XuGap.actualGraphRiemannRead_mem
#print axioms XuGap.actualGraphPlateau_words
end XuGap

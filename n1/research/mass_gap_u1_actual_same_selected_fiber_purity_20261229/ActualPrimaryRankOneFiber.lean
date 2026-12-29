import XuGap.ActualPrimarySelectedFiber
import XuGap.ActualSectorsPureFromRankOne
import XuGap.ActualSectorsInvariantCut
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (F:ContinuumFields S.resolution (Bool×W))
  (T:ActualOriginalPoincareFiber (L:=L) S)
  (a:L→*Module.End ℂ W) (z:L)

/-- Original same selected-fiber raw primary source, now without an independent
irreducibility or native purity hypothesis. The latter is actually derived from
rank-one invariant translation spectrum and dense original compact words. -/
structure ActualPrimaryRankOneFiber : Prop where
  denseWords:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H)
  fixedTranslation:∀ x:Momentum,S.U (splitPosition x) F.vacuum=F.vacuum
  invariantSpan:∀ v:H,(∀ x:Momentum,S.U (splitPosition x) v=v)→
    v∈Submodule.span ℂ ({(F.vacuum:H)}:Set H)
  fixedLorentz:∀ g,T.W g F.vacuum=F.vacuum
  generator:∀ j,∀ v:S.resolution.smooth,HasDerivAt (fun t:ℝ=>S.U (t•coordinateAxis j) v)
    (Complex.I • (F.susy.P j v:H)) 0
  central:∀ g:L,z*g=g*z
  centralPosition:∀ x:Momentum,T.P z x=x
  centralSmear:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
    (F.smear (i.1,a z i.2) f).act=
      if F.parity i then -(F.smear i f).act else (F.smear i f).act
  translateAtom:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
    ∀ (y:Momentum) (v:S.resolution.smooth),
      S.translate y ((F.smear i f).act v)=
        (F.smear i (actualTestShift y f)).act (S.translate y v)
  transformAtom:∀ g i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→∀ v:S.resolution.smooth,
    T.action.transform g ((F.smear i f).act v)=
      (F.smear (i.1,a g i.2) (actualShapePush (T.P g) f)).act (T.action.transform g v)
  oddSmear:∃ (i:Bool×W) (f:SpaceTest) (v:S.resolution.smooth),F.parity i=true ∧
    HasCompactSupport (⇑f:Momentum→ℂ) ∧ (F.smear i f).act v≠0


variable {F T a z} (h:ActualPrimaryRankOneFiber F T a z)

include h in
theorem ActualPrimaryRankOneFiber.primaryPure:
    ActualOriginalClosedIrreducibility F:=by
  intro X hX hXAdj
  have hG:S.cut 0 F.vacuum=F.vacuum:=by
    apply actualSectorsCut_of_fixed
    intro x
    simpa only [actualJointMeasure_splitVector] using h.fixedTranslation (jointVector x)
  have hAtom:∀ y:Momentum,∀ A:F.fields univ,∃ B:F.fields univ,∀ v:S.resolution.smooth,
      S.translate y (A.val.act v)=B.val.act (S.translate y v):=by
    intro y A
    obtain ⟨i,f,hf,_,hA⟩:=A.property
    refine ⟨⟨F.smear i (actualTestShift y f),i,actualTestShift y f,
      actualTestShift_compact f hf y,subset_univ _,rfl⟩,?_⟩
    intro v
    rw [hA]
    exact h.translateAtom i f hf y v
  apply actualSectorsPure_fromRankOne F h.denseWords hG hAtom h.invariantSpan X
  intro A hA
  obtain ⟨i,f,hf,_,rfl⟩:=hA
  exact ⟨hX i f hf,hXAdj i f hf⟩

include h in
theorem ActualPrimaryRankOneFiber.primary:
    ActualPrimarySelectedFiber F T a z where
  denseWords:=h.denseWords
  fixedTranslation:=h.fixedTranslation
  invariantSpan:=h.invariantSpan
  fixedLorentz:=h.fixedLorentz
  generator:=h.generator
  central:=h.central
  centralPosition:=h.centralPosition
  centralSmear:=h.centralSmear
  translateAtom:=h.translateAtom
  transformAtom:=h.transformAtom
  primaryIrreducibility:=h.primaryPure
  oddSmear:=h.oddSmear

include h in
theorem ActualPrimaryRankOneFiber.good:ActualSelectedFiberSource F T.action a z:=h.primary.good

#print axioms XuGap.ActualPrimaryRankOneFiber.primaryPure
#print axioms XuGap.ActualPrimaryRankOneFiber.primary
#print axioms XuGap.ActualPrimaryRankOneFiber.good
end XuGap

import XuGap.ActualSelectedFiberSource
import XuGap.ActualOriginalPoincareFiber
import XuGap.ActualOriginalSectorIrreducibility
import XuGap.ActualPresectorPushFixed
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (F:ContinuumFields S.resolution (Bool×W))
  (T:ActualOriginalPoincareFiber (L:=L) S)
  (a:L→*Module.End ℂ W) (z:L)

/-- Literal original Sectors3 & 5 on the same reconstructed fiber.
The spectral implementation, graph cyclicity, native point covariance,
native pure commutant, odd point witness and graded central atom are
derived rather than given as independent selected-sector predicates. -/
structure ActualPrimarySelectedFiber : Prop where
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
  primaryIrreducibility:ActualOriginalClosedIrreducibility F
  oddSmear:∃ (i:Bool×W) (f:SpaceTest) (v:S.resolution.smooth),F.parity i=true ∧
    HasCompactSupport (⇑f:Momentum→ℂ) ∧ (F.smear i f).act v≠0

variable {F T a z} (h:ActualPrimarySelectedFiber F T a z)

include h in
theorem ActualPrimarySelectedFiber.centralAtom
    (i:Bool×W) (f:SpaceTest) (hf:HasCompactSupport (⇑f:Momentum→ℂ)) (v:S.resolution.smooth):
    (T.action.motion z).W ((F.smear i f).act v:H)=
      if F.parity i then -((F.smear i f).act (T.action.transform z v):H)
      else ((F.smear i f).act (T.action.transform z v):H):=by
  have e:=congrArg (fun w:S.resolution.smooth=>(w:H)) (h.transformAtom z i f hf v)
  change (T.action.motion z).W ((F.smear i f).act v:H)=
    ((F.smear (i.1,a z i.2) (actualShapePush (T.action.position z) f)).act
      (T.action.transform z v):H) at e
  rw [e,actualPresectorPushFixed_fromSample F T.action z h.centralPosition (i.1,a z i.2) f hf,
    h.centralSmear i f hf]
  cases F.parity i <;> rfl

include h in
theorem ActualPrimarySelectedFiber.oddPoint:
    ∃ (i:Bool×W) (x:Momentum) (u v:S.resolution.smooth),
      F.parity i=true ∧ (F.form i).read x u v≠0:=by
  obtain ⟨i,f,v,hi,hf,hv⟩:=h.oddSmear
  obtain ⟨x,u,hu⟩:=actualOriginalNonzeroPoint_ofSmear F i f hf v hv
  exact ⟨i,x,u,v,hi,hu⟩

include h in
/-- Bridge from the literal primary same-fiber conclusions to hGood.
No separately assumed native purity, point nonvanishing, or Lorentz
spectral implementation. -/
theorem ActualPrimarySelectedFiber.good:
    ActualSelectedFiberSource F T.action a z where
  denseWords:=h.denseWords
  fixedTime t:=by
    simpa only [actualJointMeasure_splitVector] using h.fixedTranslation (jointVector (t•coordinateAxis 0))
  invariantSpan:=h.invariantSpan
  fixedLorentz:=h.fixedLorentz
  generator:=h.generator
  central:=h.central
  centralPosition:=h.centralPosition
  centralAtom:=h.centralAtom
  translateAtom:=h.translateAtom
  transformAtom:=h.transformAtom
  pureComm:=actualOriginalPureComm F h.primaryIrreducibility
  oddPoint:=h.oddPoint

#print axioms XuGap.ActualPrimarySelectedFiber.centralAtom
#print axioms XuGap.ActualPrimarySelectedFiber.oddPoint
#print axioms XuGap.ActualPrimarySelectedFiber.good
end XuGap

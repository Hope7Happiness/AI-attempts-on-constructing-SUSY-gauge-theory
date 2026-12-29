import XuGap.ActualTaggedOriginalSectorFromSources
import XuGap.ActualOriginalOddSector
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (F:ContinuumFields S.resolution (Bool×W)) (A:LorentzAction S L)
  (a:L→*Module.End ℂ W) (z:L)

/-- Exact per-fiber input of the original common Sectors Theorems 3 and
5, not a newly supplied graph-cyclicity or abstract continuum sector.
Pure irreducibility and nonzero odd point read are retained here,
because the older ContinuumSector record does not require them. -/
structure ActualSelectedFiberSource : Prop where
  denseWords:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H)
  fixedTime:∀ t:ℝ,S.U (t•coordinateAxis 0) F.vacuum=F.vacuum
  invariantSpan:∀ v:H,(∀ x:Momentum,S.U (splitPosition x) v=v)→
    v∈Submodule.span ℂ ({(F.vacuum:H)}:Set H)
  fixedLorentz:∀ g,(A.motion g).W F.vacuum=F.vacuum
  generator:∀ j,∀ v:S.resolution.smooth,HasDerivAt (fun t:ℝ=>S.U (t•coordinateAxis j) v)
    (Complex.I • (F.susy.P j v:H)) 0
  central:∀ g:L,z*g=g*z
  centralPosition:∀ x:Momentum,A.position z x=x
  centralAtom:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
    ∀ v:S.resolution.smooth,
      (A.motion z).W ((F.smear i f).act v:H)=
        if F.parity i then -((F.smear i f).act (A.transform z v):H)
        else ((F.smear i f).act (A.transform z v):H)
  translateAtom:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
    ∀ (y:Momentum) (v:S.resolution.smooth),
      S.translate y ((F.smear i f).act v)=
        (F.smear i (actualTestShift y f)).act (S.translate y v)
  transformAtom:∀ g i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→∀ v:S.resolution.smooth,
    A.transform g ((F.smear i f).act v)=
      (F.smear (i.1,a g i.2) (actualShapePush (A.position g) f)).act (A.transform g v)
  pureComm:∀ X:H→L[ℂ]H,GraphComm S.resolution.dense (F.fields univ) X→
    ∃ c:ℂ,X=c•1
  oddPoint:∃ (i:Bool×W) (x:Momentum) (u v:S.resolution.smooth),
    F.parity i=true ∧ (F.form i).read x u v≠0

variable {F A a z} (T:ActualSelectedFiberSource F A a z)
def ActualSelectedFiberSource.sector :ContinuumSector S L (Bool×W):=
  actualTaggedOriginalSector_fromSources F A a T.denseWords T.fixedTime T.invariantSpan
    T.fixedLorentz T.generator z T.central T.centralPosition T.centralAtom
    T.translateAtom T.transformAtom

theorem ActualSelectedFiberSource.sameFields:T.sector.fields=F:=rfl
theorem ActualSelectedFiberSource.sameAction:T.sector.action=A:=rfl
theorem ActualSelectedFiberSource.oddState:
    ∃ w:S.resolution.smooth,w≠0∧T.sector.fields.grade.core w=-w:=by
  obtain ⟨i,x,u,v,hi,hv⟩:=T.oddPoint
  exact actualOriginalOddState_ofPoint F i hi x u v hv

theorem ActualSelectedFiberSource.pure:
    ∀ X:H→L[ℂ]H,GraphComm S.resolution.dense (T.sector.fields.fields univ) X→
      ∃ c:ℂ,X=c•1:=T.pureComm

#print axioms XuGap.ActualSelectedFiberSource.sameFields
#print axioms XuGap.ActualSelectedFiberSource.sameAction
#print axioms XuGap.ActualSelectedFiberSource.oddState
#print axioms XuGap.ActualSelectedFiberSource.pure
end XuGap

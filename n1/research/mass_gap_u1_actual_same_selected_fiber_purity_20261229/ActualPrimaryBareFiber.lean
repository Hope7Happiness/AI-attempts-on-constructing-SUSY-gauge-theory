import XuGap.ActualPrimaryRankOneFiber
import XuGap.ActualSectorsRankOneAE
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (F:ContinuumFields S.resolution (Bool×W))
  (T:ActualOriginalPoincareFiber (L:=L) S)
  (a:L→*Module.End ℂ W) (z:L)

/-- Literal remaining original physical source on each fiber, with no
independent Hilbert density, rank-one invariance or pure commutant. Those
come from the actual countable original word family and common Eq12. -/
structure ActualPrimaryBareFiber : Prop where
  fixedTranslation:∀ x:Momentum,S.U (splitPosition x) F.vacuum=F.vacuum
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



variable {F T a z} (h:ActualPrimaryBareFiber F T a z)

include h in
theorem ActualPrimaryBareFiber.rankOne
    (hDense:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H))
    (hInv:∀ v:H,(∀ x:Momentum,S.U (splitPosition x) v=v)→
      v∈Submodule.span ℂ ({(F.vacuum:H)}:Set H)):
    ActualPrimaryRankOneFiber F T a z where
  denseWords:=hDense
  fixedTranslation:=h.fixedTranslation
  invariantSpan:=hInv
  fixedLorentz:=h.fixedLorentz
  generator:=h.generator
  central:=h.central
  centralPosition:=h.centralPosition
  centralSmear:=h.centralSmear
  translateAtom:=h.translateAtom
  transformAtom:=h.transformAtom
  oddSmear:=h.oddSmear

omit [AddCommGroup W] [Module ℂ W] in
/-- The same true original countable compact word roster, not arbitrary
dense vectors, implies the native Hilbert density premise. -/
theorem actualOriginalWordCountable_dense (F:ContinuumFields S.resolution (Bool×W))
    (w:ℕ→List (F.fields univ))
    (hDense:Dense (↑(Submodule.span ℂ (range (fun n=>(F.word (w n):H)))):Set H)):
    Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H):=by
  apply hDense.mono
  intro v hv
  change v∈Submodule.span ℂ (range (fun n=>(F.word (w n):H))) at hv
  refine Submodule.span_le.2 ?_ hv
  rintro _ ⟨n,rfl⟩
  exact ⟨F.word (w n),Submodule.subset_span ⟨w n,rfl⟩,rfl⟩

#print axioms XuGap.ActualPrimaryBareFiber.rankOne
#print axioms XuGap.actualOriginalWordCountable_dense
end XuGap

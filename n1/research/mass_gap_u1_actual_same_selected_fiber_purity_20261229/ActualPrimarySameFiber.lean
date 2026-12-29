import XuGap.ActualPrimarySelectedFiber
import XuGap.ActualSelectedSameFiber
noncomputable section
open MeasureTheory Filter Topology Set
namespace XuGap
variable {I W L:Type} [MeasurableSpace I]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L]
  (μ:Measure I) [IsProbabilityMeasure μ]
  (H:I→Type) [∀ l,NormedAddCommGroup (H l)] [∀ l,InnerProductSpace ℂ (H l)]
  [∀ l,CompleteSpace (H l)]
  (S:∀ l,JointSpectrum (H l))
  (F:∀ l,ContinuumFields (S l).resolution (Bool×W))
  (T:∀ l,ActualOriginalPoincareFiber (L:=L) (S l))
  (a:L→*Module.End ℂ W) (z:L)

omit [IsProbabilityMeasure μ] in
/-- All original primary conclusions are supplied simultaneously a.e.
on the same original direct-integral probability. Produce the exact
hGood used by selected sector construction, rather than assuming it. -/
theorem actualPrimarySameFiber_good
    (hPrimary:∀ᵐ l ∂μ,ActualPrimarySelectedFiber (F l) (T l) a z):
    ∀ᵐ l ∂μ,ActualSelectedFiberSource (F l) (T l).action a z:=by
  filter_upwards [hPrimary] with l hl using hl.good

/-- Select the original sector with same physically supplied fields,
raw group action, and spectral calculus, retaining any other original
same-measure a.e. condition. The native pure commutant and odd state
are consequences of primary Sectors3(c)/5 on this fiber, not new fits. -/
theorem actualPrimarySelectSameFiber
    (hPrimary:∀ᵐ l ∂μ,ActualPrimarySelectedFiber (F l) (T l) a z)
    (P:I→Prop) (hP:∀ᵐ l ∂μ,P l):
    ∃ l,∃ Zl:ContinuumSector (S l) L (Bool×W),
      Zl.fields=F l ∧
      (∀ g:L,(Zl.action.motion g).W=(T l).W g) ∧
      (∀ g:L,Zl.action.momentum g=(T l).G g) ∧
      (∀ g:L,Zl.action.position g=(T l).P g) ∧ P l ∧
      (∃ w:(S l).resolution.smooth,w≠0∧Zl.fields.grade.core w=-w) ∧
      (∀ X:H l→L[ℂ]H l,GraphComm (S l).resolution.dense (Zl.fields.fields univ) X→
        ∃ c:ℂ,X=c•1):=by
  obtain ⟨l,Zl,hF,hA,hl,hOdd,hPure⟩:=
    actualSelectFiberSameMeasure μ H S F (fun l=>(T l).action) a z
      (actualPrimarySameFiber_good μ H S F T a z hPrimary) P hP
  refine ⟨l,Zl,hF,?_,?_,?_,hl,hOdd,hPure⟩
  · intro g
    rw [hA,(T l).sameW]
  · intro g
    rw [hA,(T l).sameG]
  · intro g
    rw [hA,(T l).sameP]

#print axioms XuGap.actualPrimarySameFiber_good
#print axioms XuGap.actualPrimarySelectSameFiber
end XuGap

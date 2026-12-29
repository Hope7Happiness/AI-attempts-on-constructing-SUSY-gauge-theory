import XuGap.ActualSelectedFiberSource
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
  (A:∀ l,LorentzAction (S l) L)
  (a:L→*Module.End ℂ W) (z:L)

/-- Sectors §4 must supply the common actual direct integral family
and its simultaneous a.e. source predicates. Once supplied, a further
a.e. condition on that SAME original probability space can be retained
when selecting a single pure supersymmetric sector with odd states.
No selection from separate measures, and no pointwise limiting argument. -/
theorem actualSelectFiberSameMeasure
    (hGood:∀ᵐ l ∂μ,ActualSelectedFiberSource (F l) (A l) a z)
    (P:I→Prop) (hP:∀ᵐ l ∂μ,P l):
    ∃ l,∃ Zl:ContinuumSector (S l) L (Bool×W),
      Zl.fields=F l ∧ Zl.action=A l ∧ P l ∧
      (∃ w:(S l).resolution.smooth,w≠0∧Zl.fields.grade.core w=-w) ∧
      (∀ X:H l→L[ℂ]H l,GraphComm (S l).resolution.dense (Zl.fields.fields univ) X→
          ∃ c:ℂ,X=c•1):=by
  letI:NeZero μ:=⟨by
    intro h
    have h₀ : μ univ=1:=measure_univ
    simp [h] at h₀⟩
  obtain ⟨l,hl,hlP⟩:=(hGood.and hP).exists
  exact ⟨l,hl.sector,hl.sameFields,hl.sameAction,hlP,hl.oddState,hl.pure⟩

#print axioms XuGap.actualSelectFiberSameMeasure
end XuGap

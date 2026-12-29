import XuGap.ContinuumSector
noncomputable section
open Set
open scoped InnerProductSpace
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H}
  (F:ContinuumFields S.resolution ι)

/-- Literal original Sectors3(c) conclusion, on the actual closures of
the compact smeared fields of this very same fiber. It does not ask for
the native GraphComm predicate as an additional pure-sector hypothesis. -/
def ActualOriginalClosedIrreducibility:Prop:=
  ∀ X:H→L[ℂ]H,
    (∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
      ∀ x y:H,((F.smear i f).closure S.resolution.dense).Rel x y→
        ((F.smear i f).closure S.resolution.dense).Rel (X x) (X y))→
    (∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
      ∀ x y:H,((F.smear i f).closure S.resolution.dense).Rel x y→
        ((F.smear i f).closure S.resolution.dense).Rel
          (ContinuousLinearMap.adjoint X x) (ContinuousLinearMap.adjoint X y))→
      ∃ c:ℂ,X=c•1

theorem actualOriginalPureComm
    (h:ActualOriginalClosedIrreducibility F)
    (X:H→L[ℂ]H) (hX:GraphComm S.resolution.dense (F.fields univ) X):
    ∃ c:ℂ,X=c•1:=by
  apply h X
  · intro i f hf x y hxy
    exact (hX (F.smear i f) ⟨i,f,hf,subset_univ _,rfl⟩).1 x y hxy
  · intro i f hf x y hxy
    exact (hX (F.smear i f) ⟨i,f,hf,subset_univ _,rfl⟩).2 x y hxy

#print axioms XuGap.actualOriginalPureComm
end XuGap

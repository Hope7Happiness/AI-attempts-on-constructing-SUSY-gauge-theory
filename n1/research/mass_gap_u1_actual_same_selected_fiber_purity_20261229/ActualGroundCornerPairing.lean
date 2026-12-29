import XuGap.ActualGroundAtomWord
noncomputable section
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} {F:ContinuumFields S.resolution ι}

theorem actualGroundAtom_formal (l:List (ActualGroundAtom F)) (u v:S.resolution.smooth):
    ⟪(actualGroundAtomAct l v:H),(u:H)⟫_ℂ=
      ⟪(v:H),(actualGroundAtomBack l u:H)⟫_ℂ:=
  actualSectorsWord_formal F _ u v

theorem actualGroundAtom_formalRev (l:List (ActualGroundAtom F)) (u v:S.resolution.smooth):
    ⟪(u:H),(actualGroundAtomAct l v:H)⟫_ℂ=
      ⟪(actualGroundAtomBack l u:H),(v:H)⟫_ℂ:=by
  have e:=congrArg conj (actualGroundAtom_formal l u v)
  simpa only [inner_conj_symm] using e

theorem actualGroundAtomCorner_apply (l:List (ActualGroundAtom F)) (v:H):
    actualGroundAtomCorner l v=S.cut 0 (actualGroundAtomAct l ((S.input 0).includeBand v):H):=rfl

theorem actualGroundAtomCorner_matrix (l:List (ActualGroundAtom F)) (u v:H):
    ⟪u,actualGroundAtomCorner l v⟫_ℂ=
      ⟪(actualGroundAtomBack l ((S.input 0).includeBand u):H),(S.cut 0 v:H)⟫_ℂ:=by
  rw [actualGroundAtomCorner_apply,←(S.cut_band 0).hermitian]
  exact actualGroundAtom_formalRev l ((S.input 0).includeBand u) ((S.input 0).includeBand v)

theorem actualGroundAtomCorner_mulMatrix (l q:List (ActualGroundAtom F)) (u v:H):
    ⟪u,(actualGroundAtomCorner l*actualGroundAtomCorner q) v⟫_ℂ=
      ⟪(actualGroundAtomBack l ((S.input 0).includeBand u):H),
        S.cut 0 (actualGroundAtomAct q ((S.input 0).includeBand v):H)⟫_ℂ:=by
  rw [ContinuousLinearMap.mul_apply,actualGroundAtomCorner_matrix,actualGroundAtomCorner_apply,
    (S.cut_band 0).idem]

/-- The true reversed compact conjugated word is the Hilbert adjoint
of the actual bounded compressed corner. -/
theorem actualGroundAtomCorner_adjoint (l:List (ActualGroundAtom F)):
    ContinuousLinearMap.adjoint (actualGroundAtomCorner l)=
      actualGroundAtomCorner (l.reverse.map ActualGroundAtom.back):=by
  apply ContinuousLinearMap.ext
  intro v
  apply ext_inner_left ℂ
  intro u
  rw [ContinuousLinearMap.adjoint_inner_right,actualGroundAtomCorner_apply,
    (S.cut_band 0).hermitian]
  change ⟪(actualGroundAtomAct l ((S.input 0).includeBand u):H),
    ((S.input 0).includeBand v:H)⟫_ℂ=_
  rw [actualGroundAtom_formal l ((S.input 0).includeBand v) ((S.input 0).includeBand u)]
  rw [actualGroundAtomCorner_apply,←(S.cut_band 0).hermitian,actualGroundAtomBack_reverse]
  rfl

#print axioms XuGap.actualGroundAtom_formal
#print axioms XuGap.actualGroundAtom_formalRev
#print axioms XuGap.actualGroundAtomCorner_apply
#print axioms XuGap.actualGroundAtomCorner_matrix
#print axioms XuGap.actualGroundAtomCorner_mulMatrix
#print axioms XuGap.actualGroundAtomCorner_adjoint
end XuGap

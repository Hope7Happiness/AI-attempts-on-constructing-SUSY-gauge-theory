import XuGap.ActualGroundCornerPairing
noncomputable section
open scoped InnerProductSpace
namespace XuGap
variable {H ι:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} {F:ContinuumFields S.resolution ι}

/-- Given the actual reversed compact-word anticommutator from the
far translation argument, positivity eliminates the compressed word.
This does not itself prove the far translation equality. -/
theorem actualGroundOddFromGraded (l:List (ActualGroundAtom F))
    (h:actualGroundAtomCorner l*actualGroundAtomCorner (l.reverse.map ActualGroundAtom.back)=
      -(actualGroundAtomCorner (l.reverse.map ActualGroundAtom.back)*actualGroundAtomCorner l)):
    actualGroundAtomCorner l=0:=by
  let A:=actualGroundAtomCorner l
  rw [←actualGroundAtomCorner_adjoint] at h
  change A*ContinuousLinearMap.adjoint A= -(ContinuousLinearMap.adjoint A*A) at h
  apply ContinuousLinearMap.ext
  intro v
  have e:=congrArg (fun D:H→L[ℂ]H=>⟪v,D v⟫_ℂ) h
  change ⟪v,(A*ContinuousLinearMap.adjoint A) v⟫_ℂ=
    ⟪v,(-(ContinuousLinearMap.adjoint A*A)) v⟫_ℂ at e
  simp only [ContinuousLinearMap.mul_apply,ContinuousLinearMap.neg_apply,inner_neg_right] at e
  rw [←ContinuousLinearMap.adjoint_inner_left A (ContinuousLinearMap.adjoint A v) v,ContinuousLinearMap.adjoint_inner_right A v (A v),
    inner_self_eq_norm_sq_to_K,inner_self_eq_norm_sq_to_K] at e
  have hz:‖A v‖^2=0:=by
    have h' : (‖ContinuousLinearMap.adjoint A v‖)^2=-(‖A v‖)^2:=by exact_mod_cast e
    nlinarith [sq_nonneg ‖ContinuousLinearMap.adjoint A v‖,sq_nonneg ‖A v‖]
  exact norm_eq_zero.mp (sq_eq_zero_iff.mp hz)

#print axioms XuGap.actualGroundOddFromGraded
end XuGap

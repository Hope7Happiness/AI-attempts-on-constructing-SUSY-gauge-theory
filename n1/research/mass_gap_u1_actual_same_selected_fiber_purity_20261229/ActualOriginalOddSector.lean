import XuGap.ActualCompactTestDetection
import XuGap.TwistedJacobi
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)

/-- A nonzero original odd point form supplies a real physical odd
operator on a compact test, not merely a labelled abstract odd symbol. -/
theorem actualOriginalNonzeroOddSmear (i:ι) (x:Momentum)
    (u v:S.resolution.smooth) (hn:(F.form i).read x u v≠0):
    ∃ f:SpaceTest,HasCompactSupport ⇑f∧(F.smear i f).act v≠0:=by
  by_contra! h
  apply hn
  apply actualCompactTest_detect _ ((F.form i).continuous u v)
  intro f hf
  rw [←F.sample i f hf u v,h f hf,Submodule.coe_zero,inner_zero_right]

/-- Conversely, nonzero actual compact smearing is detected by one
matrix value of its literal original point form. Thus the original
sector injectivity theorem can supply the odd point witness. -/
theorem actualOriginalNonzeroPoint_ofSmear (i:ι) (f:SpaceTest)
    (hf:HasCompactSupport ⇑f) (v:S.resolution.smooth) (hv:(F.smear i f).act v≠0):
    ∃ x:Momentum,∃ u:S.resolution.smooth,(F.form i).read x u v≠0:=by
  by_contra! h
  let u:=(F.smear i f).act v
  have hz:⟪(u:H),(u:H)⟫_ℂ=0:=by
    change ⟪(u:H),((F.smear i f).act v:H)⟫_ℂ=0
    rw [F.sample i f hf u v]
    simp [h]
  apply hv
  exact Subtype.ext (inner_self_eq_zero.mp hz)

/-- One nonzero actual odd field on the common smooth core forces a
nonzero odd smooth vector, even if its vacuum column vanishes. -/
theorem actualOriginalOddState {i:ι} (hi:F.parity i=true)
    (f:SpaceTest) (v:S.resolution.smooth) (hv:(F.smear i f).act v≠0):
    ∃ w:S.resolution.smooth,w≠0∧F.grade.core w=-w:=by
  let w:=v-F.grade.core v
  have hG:F.grade.core (F.grade.core v)=v:=by
    change (F.grade.core*F.grade.core) v=v
    rw [Grading.involutive]
    rfl
  have hw:F.grade.core w=-w:=by
    change F.grade.core (v-F.grade.core v)=-(v-F.grade.core v)
    rw [map_sub,hG,neg_sub]
  by_cases h:w=0
  · have hV:F.grade.core v=v:=(sub_eq_zero.mp h).symm
    have he:((F.smear i f).act v:H)=-F.grade.sign ((F.smear i f).act v:H):=by
      have h₀:=F.odd_even i f v
      simpa only [hV,hi,Grading.output,if_true,ContinuousLinearMap.neg_apply] using h₀
    have hB:F.grade.core ((F.smear i f).act v)=-((F.smear i f).act v):=by
      apply Subtype.ext
      change F.grade.sign ((F.smear i f).act v:H)=-((F.smear i f).act v:H)
      calc
        _=-(-F.grade.sign ((F.smear i f).act v:H)):=(neg_neg _).symm
        _=_:=congrArg Neg.neg he.symm
    exact ⟨(F.smear i f).act v,hv,hB⟩
  · exact ⟨w,h,hw⟩

theorem actualOriginalOddState_ofPoint (i:ι) (hi:F.parity i=true) (x:Momentum)
    (u v:S.resolution.smooth) (hn:(F.form i).read x u v≠0):
    ∃ w:S.resolution.smooth,w≠0∧F.grade.core w=-w:=by
  obtain ⟨f,_,hv⟩:=actualOriginalNonzeroOddSmear F i x u v hn
  exact actualOriginalOddState F hi f v hv

#print axioms XuGap.actualOriginalNonzeroOddSmear
#print axioms XuGap.actualOriginalNonzeroPoint_ofSmear
#print axioms XuGap.actualOriginalOddState
#print axioms XuGap.actualOriginalOddState_ofPoint
end XuGap

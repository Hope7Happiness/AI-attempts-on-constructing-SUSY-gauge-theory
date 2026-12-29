import XuGap.ActualCompactTestDetection
import XuGap.ActualShapePushforward
import XuGap.ActualContinuumSmearShift
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace SchwartzMap
namespace XuGap
variable {H ι L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (F:ContinuumFields S.resolution ι) (A:LorentzAction S L)
omit [CompleteSpace H] in
theorem actualPresectorShapePush_compact (g:L) (f:SpaceTest)
    (hf:HasCompactSupport (⇑f:Momentum→ℂ)):
    HasCompactSupport (⇑(actualShapePush (A.position g) f):Momentum→ℂ):=by
  have h:=hf.comp_homeomorph (A.position g).symm.toContinuousLinearEquiv.toHomeomorph
  have he:(⇑(actualShapePush (A.position g) f):Momentum→ℂ)=
      fun y=>((actualShapeJacobian (A.position g):ℝ):ℂ)*f ((A.position g).symm y):=
    funext (actualShapePush_apply (A.position g) f)
  rw [he]
  exact h.mul_left
theorem actualPresectorForm_integrable (i:ι) (f:SpaceTest) (u v:S.resolution.smooth):
    Integrable fun x=>f x*(F.form i).read x u v:=by
  simpa only [mul_comm] using f.integrable.bdd_mul' ((F.form i).continuous u v).aestronglyMeasurable
    (Eventually.of_forall fun x=>(F.form i).bound x u v)
theorem actualPresectorForm_translate_integrable (i:ι) (f:SpaceTest) (u v:S.resolution.smooth)
    (y:Momentum):Integrable fun x=>f x*(F.form i).read (x+y) u v:=by
  have hi:Integrable (⇑f:Momentum→ℂ) volume:=f.integrable
  have hc:Continuous (fun x:Momentum=>(F.form i).read (x+y) u v):=
    ((F.form i).continuous u v).comp (continuous_id.add continuous_const)
  simpa only [mul_comm] using hi.bdd_mul' hc.aestronglyMeasurable
    (Eventually.of_forall fun x=>(F.form i).bound (x+y) u v)
theorem actualPresectorForm_linearchange_integrable (i:ι) (f:SpaceTest) (u v:S.resolution.smooth)
    (g:L):Integrable fun x=>f x*(F.form i).read (A.position g x) u v:=by
  simpa only [mul_comm] using f.integrable.bdd_mul'
    (((F.form i).continuous u v).comp (A.position g).toContinuousLinearEquiv.continuous).aestronglyMeasurable
    (Eventually.of_forall fun x=>(F.form i).bound (A.position g x) u v)
variable (lab:L→ι→ι)
  (hCov:∀ g i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→∀ v:S.resolution.smooth,
    A.transform g ((F.smear i f).act v)=
      (F.smear (lab g i) (actualShapePush (A.position g) f)).act (A.transform g v))
include hCov in
theorem actualPresectorPoint_transform (g:L) (i:ι) (x:Momentum) (u v:S.resolution.smooth):
    (F.form i).read x u v=(F.form (lab g i)).read (A.position g x) (A.transform g u) (A.transform g v):=by
  apply sub_eq_zero.mp
  apply actualCompactTest_detect (G:=fun y=>(F.form i).read y u v-
    (F.form (lab g i)).read (A.position g y) (A.transform g u) (A.transform g v))
    (((F.form i).continuous u v).sub
      (((F.form (lab g i)).continuous _ _).comp (A.position g).toContinuousLinearEquiv.continuous))
  intro f hf
  let f':=actualShapePush (A.position g) f
  have hf':HasCompactSupport (⇑f':Momentum→ℂ):=actualPresectorShapePush_compact A g f hf
  have he:(∫ y,f y*(F.form i).read y u v)=
      ∫ y,f y*(F.form (lab g i)).read (A.position g y) (A.transform g u) (A.transform g v):=by
    rw [←F.sample i f hf]
    have h:=actualShapePush_integral (A.position g) f
      (fun y=>(F.form (lab g i)).read y (A.transform g u) (A.transform g v))
    simp only [smul_eq_mul] at h
    rw [←h,←F.sample (lab g i) f' hf',←hCov g i f hf v]
    exact ((A.motion g).W.inner_map_map _ _).symm
  simp_rw [mul_sub]
  calc
    _ = (∫ y,f y*(F.form i).read y u v)-
        (∫ y,f y*(F.form (lab g i)).read (A.position g y) (A.transform g u) (A.transform g v)) :=
      integral_sub (actualPresectorForm_integrable F i f u v)
        (actualPresectorForm_linearchange_integrable F A (lab g i) f _ _ g)
    _ = 0:=sub_eq_zero.mpr he
variable (hTrans:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
    ∀ (y:Momentum) (v:S.resolution.smooth),
      S.translate y ((F.smear i f).act v)=
      (F.smear i (actualTestShift y f)).act (S.translate y v))
include hTrans in
theorem actualPresectorPoint_translate (i:ι) (x y:Momentum) (u v:S.resolution.smooth):
    (F.form i).read (x+y) (S.translate y u) (S.translate y v)=(F.form i).read x u v:=by
  apply sub_eq_zero.mp
  apply actualCompactTest_detect (G:=fun x=>(F.form i).read (x+y) (S.translate y u) (S.translate y v)-
    (F.form i).read x u v)
    ((((F.form i).continuous _ _).comp (continuous_id.add continuous_const)).sub ((F.form i).continuous u v))
  intro f hf
  have he:(∫ x,f x*(F.form i).read (x+y) (S.translate y u) (S.translate y v))=
      ∫ x,f x*(F.form i).read x u v:=by
    have hshift:(∫ z,actualTestShift y f z*(F.form i).read z (S.translate y u) (S.translate y v))=
        ∫ z,f z*(F.form i).read z u v:=by
      rw [←F.sample i _ (actualTestShift_compact f hf y),←hTrans i f hf y v,←F.sample i f hf]
      change ⟪S.move y (u:H),S.move y ((F.smear i f).act v:H)⟫_ℂ=_
      rw [S.move_inner,←ContinuousLinearMap.mul_apply,←S.move_add,neg_add_cancel,S.move_zero,ContinuousLinearMap.one_apply]
    calc
      _ = (∫ z,actualTestShift y f z*(F.form i).read z (S.translate y u) (S.translate y v)) := by
        rw [←integral_add_right_eq_self
          (fun z:Momentum=>actualTestShift y f z*(F.form i).read z (S.translate y u) (S.translate y v)) y]
        simp_rw [actualTestShift_apply,add_sub_cancel_right]
      _ = _ := hshift
  simp_rw [mul_sub]
  calc
    _=(∫ x,f x*(F.form i).read (x+y) (S.translate y u) (S.translate y v))-
      (∫ x,f x*(F.form i).read x u v):=
      integral_sub (actualPresectorForm_translate_integrable F i f _ _ y)
        (actualPresectorForm_integrable F i f u v)
    _=0:=sub_eq_zero.mpr he
#print axioms XuGap.actualPresectorShapePush_compact
#print axioms XuGap.actualPresectorForm_integrable
#print axioms XuGap.actualPresectorForm_translate_integrable
#print axioms XuGap.actualPresectorForm_linearchange_integrable
#print axioms XuGap.actualPresectorPoint_transform
#print axioms XuGap.actualPresectorPoint_translate
end XuGap

import XuGap.ActualPresectorChargeMomentum
import XuGap.TimeExtension
import XuGap.CoreShift
import XuGap.MomentumMesh

noncomputable section
open scoped InnerProductSpace
open Filter Topology NormedSpace
namespace XuGap
theorem actualPresectorAxis_read (j k:Fin 4):axis j k=if j=k then 1 else 0:=by
  cases j using Fin.cases with
  | zero =>
    cases k using Fin.cases with
    | zero => rfl
    | succ k => simp [axis,coordinateAxis,jointVector,eq_comm]
  | succ j =>
    cases k using Fin.cases with
    | zero => simp [axis,coordinateAxis,jointVector]
    | succ k =>
      change EuclideanSpace.single j (1:ℝ) k=_
      simp [EuclideanSpace.single_apply,eq_comm]
theorem actualPresectorSum_axes (x:Momentum):∑ k,x k•axis k=x:=by
  ext j
  change (EuclideanSpace.proj j:Momentum→L[ℝ]ℝ) (∑ k,x k•axis k)=_
  rw [map_sum]
  change ∑ k,x k*axis k j=x j
  simp [actualPresectorAxis_read]
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  (S:JointSpectrum H) (G:Superalgebra S.resolution.smooth)
  (r:EnergyCut (G.P 0) S.cut)

include r in
theorem actualPresectorAxis_cutFlow (j:Fin 4)
    (hGen:IsTranslationGenerator S j (G.P j)) {c:ℝ} (hc:0≤c) (t:ℝ):
    S.U (t•coordinateAxis j)*S.cut c=
      exp ℂ ((t:ℂ) • (Complex.I • S.read (momentumSymbol j c)))*S.cut c:=by
  apply ContinuousLinearMap.ext
  intro v
  let u:=r.core hc v
  let X:=fun a:ℝ=>S.U (a•coordinateAxis j) (u:H)
  let M:=S.read (momentumSymbol j c)
  let A: H→L[ℂ]H:=Complex.I•M
  have hD(a:ℝ):HasDerivAt X (A (X a)) a:=by
    let w:S.resolution.smooth:=⟨X a,S.U_smooth _ u.property⟩
    have hw:S.cut c (w:H)=w:=by
      change S.cut c (S.U (a•coordinateAxis j) (u:H))=_
      rw [←ContinuousLinearMap.mul_apply,←(S.U_cut _ c).eq,ContinuousLinearMap.mul_apply,r.core_fixed hc v]
    have hwc:r.core hc (w:H)=w:=Subtype.ext hw
    have hG:(G.P j w:H)=M (w:H):=by
      rw [←actualPresectorGenerator_cut_action S G r j hGen c hc (w:H),hwc]
    have hd:=hGen.derivative w
    rw [hG] at hd
    have h' := HasDerivAt.comp_sub_const a a
      (by rw [sub_self]; exact hd :
        HasDerivAt (fun b:ℝ=>S.U (b•coordinateAxis j) w)
          (Complex.I • (M (w:H))) (a-a))
    refine h'.congr_of_eventuallyEq (Eventually.of_forall fun b=>?_ )
    change S.U (b•coordinateAxis j) (u:H)=
      S.U ((b-a)•coordinateAxis j) (S.U (a•coordinateAxis j) (u:H))
    rw [←ContinuousLinearMap.mul_apply,←S.U_add,←add_smul,sub_add_cancel]
  have h:=linear_motion A X hD t
  change X t=exp ℂ ((t:ℂ)•A) (X 0) at h
  simp only [X,zero_smul,S.U_zero,ContinuousLinearMap.one_apply] at h
  exact h
include r in
theorem actualPresectorCommute_axis (j:Fin 4)
    (hGen:IsTranslationGenerator S j (G.P j)) {c:ℝ} (hc:0≤c)
    (A:H→L[ℂ]H) (hM:Commute A (S.read (momentumSymbol j c)))
    (hP:A*S.cut c=A) (hL:S.cut c*A=A) (t:ℝ):
    Commute A (S.U (t•coordinateAxis j)):=by
  let U:=S.U (t•coordinateAxis j)
  let P:=S.cut c
  let E:=exp ℂ ((t:ℂ) • (Complex.I • S.read (momentumSymbol j c)))
  have hE:Commute A E:=((hM.smul_right Complex.I).smul_right (t:ℂ )).exp_right ℂ
  have hUP:Commute U P:=S.U_cut _ _
  have hFlow:U*P=E*P:=actualPresectorAxis_cutFlow S G r j hGen hc t
  change A*U=U*A
  calc
    A*U=(A*P)*U:=by rw [hP]
    _=A*(U*P):=by rw [mul_assoc,hUP.eq.symm]
    _=A*(E*P):=by rw [hFlow]
    _=E*(A*P):=by rw [←mul_assoc,hE.eq,mul_assoc]
    _=E*A:=by rw [hP]
    _=E*(P*A):=by rw [hL]
    _=U*(P*A):=by rw [←mul_assoc,←hFlow,mul_assoc]
    _=U*A:=by rw [hL]
omit [CompleteSpace H] in
theorem actualPresectorCommute_allAxes (A:H→L[ℂ]H)
    (h:∀ j:Fin 4,∀ t:ℝ,Commute A (S.U (t•coordinateAxis j))):
    ∀ x:Momentum,Commute A (S.move x):=by
  intro x
  have ht(s:Finset (Fin 4)):Commute A (S.move (∑ j∈s,x j•axis j)):=by
    classical
    induction s using Finset.induction_on with
    | empty => simp [S.move_zero,Commute.one_right]
    | insert a s ha ih =>
      rw [Finset.sum_insert ha,S.move_add]
      exact ((show Commute A (S.move (x a•axis a)) from by
        change Commute A (S.U (splitPosition (x a•axis a)))
        rw [axis_split]
        exact h a _)).mul_right ih
  rw [←actualPresectorSum_axes x]
  exact ht Finset.univ
#print axioms XuGap.actualPresectorAxis_read
#print axioms XuGap.actualPresectorSum_axes
#print axioms XuGap.actualPresectorAxis_cutFlow
#print axioms XuGap.actualPresectorCommute_axis
#print axioms XuGap.actualPresectorCommute_allAxes
end XuGap

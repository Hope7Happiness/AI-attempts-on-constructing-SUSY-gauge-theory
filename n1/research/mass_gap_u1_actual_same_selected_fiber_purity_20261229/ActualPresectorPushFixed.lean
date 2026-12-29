import XuGap.ActualPresectorPointCovariance
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace SchwartzMap ComplexConjugate
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (F:ContinuumFields S.resolution (Bool×W)) (A:LorentzAction S L)
omit [CompleteSpace H] in
theorem actualPresectorPushCoreExt (S:JointSpectrum H) {v w:S.resolution.smooth}
    (h:∀ u:S.resolution.smooth,⟪(u:H),(v:H)⟫_ℂ=⟪(u:H),(w:H)⟫_ℂ):v=w:=by
  have hh:=h (v-w)
  have hz:⟪((v-w:S.resolution.smooth):H),((v-w:S.resolution.smooth):H)⟫_ℂ=0:=by
    rw [Submodule.coe_sub,inner_sub_right]
    change ⟪((v-w:S.resolution.smooth):H),(v:H)⟫_ℂ-⟪((v-w:S.resolution.smooth):H),(w:H)⟫_ℂ=0
    rw [hh,sub_self]
  exact sub_eq_zero.mp (Subtype.ext (inner_self_eq_zero.mp hz))

theorem actualPresectorPushFixed_fromSample (g:L) (hp:∀ x:Momentum,A.position g x=x)
    (i:Bool×W) (f:SpaceTest) (hf:HasCompactSupport (⇑f:Momentum→ℂ)):
    (F.smear i (actualShapePush (A.position g) f)).act=(F.smear i f).act:=by
  apply LinearMap.ext
  intro v
  apply actualPresectorPushCoreExt S
  intro u
  rw [F.sample i _ (actualPresectorShapePush_compact A g f hf),F.sample i f hf]
  have h:=actualShapePush_integral (A.position g) f (fun y=>(F.form i).read y u v)
  simpa only [smul_eq_mul,hp] using h

#print axioms XuGap.actualPresectorPushCoreExt
#print axioms XuGap.actualPresectorPushFixed_fromSample
end XuGap

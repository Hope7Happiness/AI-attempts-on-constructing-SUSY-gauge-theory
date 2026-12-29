import XuGap.ActualGroundWordTranslate
import XuGap.ActualGroundCornerPairing
import XuGap.ActualJointMeasureCharacters
noncomputable section
open Set Metric Filter Topology
open scoped InnerProductSpace
namespace XuGap
variable {H ι:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)
  (hTrans:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
    ∀ y:Momentum,∀ v:S.resolution.smooth,
      S.translate y ((F.smear i f).act v)=
        (F.smear i (actualTestShift y f)).act (S.translate y v))

omit [CompleteSpace H] in
theorem actualGroundInput_fixed (v:H) (y:Momentum):
    S.translate y ((S.input 0).includeBand v)=(S.input 0).includeBand v:=by
  apply Subtype.ext
  exact S.fixed_of_ground ((S.cut_band 0).idem v) (splitPosition y)

include hTrans in
theorem actualGroundFarPair (l q:List (ActualGroundAtom F)) (r:ℝ)
    (hl:∀ A∈l,tsupport A.f⊆closedBall 0 r) (hq:∀ A∈q,tsupport A.f⊆closedBall 0 r)
    (n:ℕ) (j:Fin 4→Fin (actualFarN n)) (hR:2*r<(n:ℝ)+1)
    (u v:H):
    ⟪(actualGroundAtomBack l ((S.input 0).includeBand u):H),
      S.U (actualFarPoint n j) (actualGroundAtomAct q ((S.input 0).includeBand v):H)⟫_ℂ=
      actualGroundSign (actualGroundWordParity l) (actualGroundWordParity q)*
        ⟪S.U (actualFarPoint n j) (actualGroundAtomBack q ((S.input 0).includeBand u):H),
          (actualGroundAtomAct l ((S.input 0).includeBand v):H)⟫_ℂ:=by
  let y:=jointVector (actualFarPoint n j)
  let u₀:=(S.input 0).includeBand u
  let v₀:=(S.input 0).includeBand v
  have hy:splitPosition y=actualFarPoint n j:=by
    exact actualJointMeasure_splitVector _
  have hqA:=actualGroundWord_shift_act F hTrans q y v₀
  have hqB:=actualGroundWord_shift_back F hTrans q y u₀
  rw [actualGroundInput_fixed] at hqA hqB
  rw [←hy]
  change ⟪(actualGroundAtomBack l u₀:H),(S.translate y (actualGroundAtomAct q v₀):H)⟫_ℂ=
    actualGroundSign (actualGroundWordParity l) (actualGroundWordParity q)*
      ⟪(S.translate y (actualGroundAtomBack q u₀):H),(actualGroundAtomAct l v₀:H)⟫_ℂ
  rw [hqA,hqB,←actualGroundAtom_formalRev l u₀,
    ←Module.End.mul_apply,actualGroundWord_shift_local F l q r hl hq n j hR,
    LinearMap.smul_apply,Submodule.coe_smul_of_tower,inner_smul_right,Module.End.mul_apply,
    actualGroundAtom_formalRev]

#print axioms XuGap.actualGroundInput_fixed
#print axioms XuGap.actualGroundFarPair
end XuGap

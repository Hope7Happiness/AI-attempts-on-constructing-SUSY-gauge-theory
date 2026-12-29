import XuGap.ActualSectorsWordCovariance
import XuGap.ActualSectorsOppositeRead
noncomputable section
open Set
open scoped InnerProductSpace
namespace XuGap
variable {H ι:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)

variable
  (hGround:S.cut 0 F.vacuum=F.vacuum)
  (hAtom:∀ y:Momentum,∀ A:F.fields univ,∃ B:F.fields univ,∀ v:S.resolution.smooth,
    S.translate y (A.val.act v)=B.val.act (S.translate y v))

include hGround in
theorem actualSectorsVac_translate (y:Momentum):
    S.translate y F.vacuum=F.vacuum:=by
  apply Subtype.ext
  exact S.fixed_of_ground hGround (splitPosition y)

include hGround hAtom in
theorem actualSectorsOppositeWord (X:H→L[ℂ]H)
    (hX:GraphComm S.resolution.dense (F.fields univ) X)
    (l:List (F.fields univ)) (x:FourMomentum):
    ⟪ContinuousLinearMap.adjoint X (F.vacuum:H),S.U x (F.word l:H)⟫_ℂ=
      ⟪(actualSectorsWordBack F l F.vacuum:H),S.U (-x) (X F.vacuum)⟫_ℂ:=by
  let y:=jointVector x
  have hy:splitPosition y=x:=actualJointMeasure_splitVector x
  have hy':splitPosition (-y)=-x:=by
    rw [←hy]
    rfl
  obtain ⟨q,hq⟩:=actualSectorsWordAct_covariant F hAtom y l
  have hv:=actualSectorsVac_translate F hGround y
  have ha:=hq F.vacuum
  rw [hv,actualSectorsWord_vacuum,actualSectorsWord_vacuum] at ha
  have hb:=actualSectorsWordBack_covariant F y l q hq F.vacuum
  rw [hv] at hb
  change ⟪ContinuousLinearMap.adjoint X (F.vacuum:H),S.U x (F.word l:H)⟫_ℂ=_
  rw [ContinuousLinearMap.adjoint_inner_left,←hy]
  change ⟪(F.vacuum:H),X (S.translate y (F.word l):H)⟫_ℂ=_
  rw [ha,←actualSectorsWord_vacuum F q,
    actualSectorsWord_weakComm F X hX q F.vacuum F.vacuum,←hb]
  change ⟪S.move y (actualSectorsWordBack F l F.vacuum:H),X F.vacuum⟫_ℂ=_
  rw [S.move_inner,JointSpectrum.move,hy',hy]

#print axioms XuGap.actualSectorsVac_translate
#print axioms XuGap.actualSectorsOppositeWord
end XuGap

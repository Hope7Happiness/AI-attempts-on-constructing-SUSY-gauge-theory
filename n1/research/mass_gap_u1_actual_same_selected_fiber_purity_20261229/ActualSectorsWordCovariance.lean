import XuGap.ActualSectorsWordComm
import XuGap.ActualPresectorPushFixed
noncomputable section
open Set
open scoped InnerProductSpace
namespace XuGap
variable {H ι:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)

omit [CompleteSpace H] in
theorem actualSectorsCoreTranslate_cancel (y:Momentum) (u:S.resolution.smooth):
    S.translate y (S.translate (-y) u)=u:=by
  apply Subtype.ext
  change S.move y (S.move (-y) (u:H))=(u:H)
  rw [←ContinuousLinearMap.mul_apply,←S.move_add,add_neg_cancel,S.move_zero,
    ContinuousLinearMap.one_apply]

omit [CompleteSpace H] in
theorem actualSectorsMove_innerBoth (y:Momentum) (u v:H):
    ⟪S.move y u,S.move y v⟫_ℂ=⟪u,v⟫_ℂ:=by
  rw [S.move_inner,←ContinuousLinearMap.mul_apply,←S.move_add,neg_add_cancel,
    S.move_zero,ContinuousLinearMap.one_apply]

variable
  (hAtom:∀ y:Momentum,∀ A:F.fields univ,∃ B:F.fields univ,∀ v:S.resolution.smooth,
    S.translate y (A.val.act v)=B.val.act (S.translate y v))

include hAtom in
theorem actualSectorsWordAct_covariant (y:Momentum) (l:List (F.fields univ)):
    ∃ q:List (F.fields univ),∀ v:S.resolution.smooth,
      S.translate y (actualSectorsWordAct F l v)=actualSectorsWordAct F q (S.translate y v):=by
  induction l with
  | nil=>exact ⟨[],fun v=>rfl⟩
  | cons A l ih=>
    obtain ⟨q,hq⟩:=ih
    obtain ⟨B,hB⟩:=hAtom y A
    refine ⟨B::q,fun v=>?_⟩
    simp only [actualSectorsWordAct,Module.End.mul_apply]
    rw [hB,hq]

theorem actualSectorsWordBack_covariant (y:Momentum) (l q:List (F.fields univ))
    (hAct:∀ v:S.resolution.smooth,
      S.translate y (actualSectorsWordAct F l v)=actualSectorsWordAct F q (S.translate y v))
    (w:S.resolution.smooth):
    S.translate y (actualSectorsWordBack F l w)=actualSectorsWordBack F q (S.translate y w):=by
  apply actualPresectorPushCoreExt S
  intro u
  have hu:=actualSectorsCoreTranslate_cancel (S:=S) y u
  calc
    _=⟪(S.translate (-y) u:H),(actualSectorsWordBack F l w:H)⟫_ℂ:=by
      change ⟪(u:H),S.move y (actualSectorsWordBack F l w:H)⟫_ℂ=
        ⟪S.move (-y) (u:H),(actualSectorsWordBack F l w:H)⟫_ℂ
      simpa only [neg_neg] using
        (S.move_inner (-y) (u:H) (actualSectorsWordBack F l w:H)).symm
    _=⟪(actualSectorsWordAct F l (S.translate (-y) u):H),(w:H)⟫_ℂ:=
      (actualSectorsWord_formal F l w (S.translate (-y) u)).symm
    _=⟪(S.translate y (actualSectorsWordAct F l (S.translate (-y) u)):H),(S.translate y w:H)⟫_ℂ:=
      (actualSectorsMove_innerBoth (S:=S) y _ _).symm
    _=⟪(actualSectorsWordAct F q u:H),(S.translate y w:H)⟫_ℂ:=by rw [hAct,hu]
    _=_:=actualSectorsWord_formal F q (S.translate y w) u

#print axioms XuGap.actualSectorsCoreTranslate_cancel
#print axioms XuGap.actualSectorsMove_innerBoth
#print axioms XuGap.actualSectorsWordAct_covariant
#print axioms XuGap.actualSectorsWordBack_covariant
end XuGap

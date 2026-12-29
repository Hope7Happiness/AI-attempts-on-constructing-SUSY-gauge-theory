import XuGap.ActualSectorsWordComm
import XuGap.ActualCompactSmearRegular
import XuGap.RealCutoff
noncomputable section
open Set
open scoped InnerProductSpace
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)

/-- No uniform field roster bound: every fixed actual compact word is
regular on its own common smooth graph, by the checked compact sample
and uniform boundedness theorem. -/
theorem actualGroundWord_regular (l:List (F.fields univ)):
    ActualSeminormRegular S (actualSectorsWordAct F l):=by
  induction l with
  | nil=>exact ActualSeminormRegular.one S
  | cons A l ih=>
    change ActualSeminormRegular S (A.val.act*actualSectorsWordAct F l)
    apply ActualSeminormRegular.mul S _ ih
    obtain ⟨i,f,hf,_,hA⟩:=A.property
    rw [hA]
    exact actualCompactSmear_regular F i f hf

def actualGroundWordLinear (l:List (F.fields univ)):H→ₗ[ℂ]H:=
  S.resolution.smooth.subtype.comp ((actualSectorsWordAct F l).comp (S.input 0).includeBand)

theorem actualGroundWord_bound (l:List (F.fields univ)):
    ∃ C:ℝ,∀ v:H,‖actualGroundWordLinear F l v‖≤C*‖v‖:=by
  obtain ⟨m,C,hC,h⟩:=actualGroundWord_regular F l 2
  refine ⟨2*C*2^m,fun v=>?_⟩
  let w:=(S.input 0).includeBand v
  change ‖(actualSectorsWordAct F l w:H)‖≤_
  calc
    _≤2*S.resolution.pieces.p 2 (actualSectorsWordAct F l w):=S.resolution.norm_bound _
    _≤2*(C*S.resolution.pieces.p m w):=mul_le_mul_of_nonneg_left (h w) (by positivity)
    _≤2*(C*(2^m*‖v‖)):=by
      apply mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left _ hC) (by positivity)
      simpa [w, one_add_one_eq_two] using (S.input 0).bound m v
    _=_:=by ring

/-- A E on the ambient common H is bounded; the actual compressed
corner E A E is its cut0 output. It need not be globally local. -/
def actualGroundWordColumn (l:List (F.fields univ)):H→L[ℂ]H:=
  (actualGroundWordLinear F l).mkContinuousOfExistsBound (actualGroundWord_bound F l)
def actualGroundWordCorner (l:List (F.fields univ)):H→L[ℂ]H:=
  S.cut 0*actualGroundWordColumn F l

theorem actualGroundWordColumn_apply (l:List (F.fields univ)) (v:H):
    actualGroundWordColumn F l v=actualSectorsWordAct F l ((S.input 0).includeBand v):=rfl

theorem actualGroundWordCorner_apply (l:List (F.fields univ)) (v:H):
    actualGroundWordCorner F l v=S.cut 0 (actualSectorsWordAct F l ((S.input 0).includeBand v):H):=rfl

theorem actualGroundWordCorner_unit (v:H):actualGroundWordCorner F [] v=S.cut 0 v:=by
  rw [actualGroundWordCorner_apply]
  change S.cut 0 (S.cut 0 v)=S.cut 0 v
  exact (S.cut_band 0).idem v

theorem actualGroundWordCorner_left (l:List (F.fields univ)) (v:H):
    S.cut 0 (actualGroundWordCorner F l v)=actualGroundWordCorner F l v:=by
  rw [actualGroundWordCorner_apply,(S.cut_band 0).idem]

theorem actualGroundWordCorner_right (l:List (F.fields univ)) (v:H):
    actualGroundWordCorner F l (S.cut 0 v)=actualGroundWordCorner F l v:=by
  rw [actualGroundWordCorner_apply,actualGroundWordCorner_apply,S.include_twice le_rfl]

#print axioms XuGap.actualGroundWord_regular
#print axioms XuGap.actualGroundWord_bound
#print axioms XuGap.actualGroundWordColumn_apply
#print axioms XuGap.actualGroundWordCorner_apply
#print axioms XuGap.actualGroundWordCorner_unit
#print axioms XuGap.actualGroundWordCorner_left
#print axioms XuGap.actualGroundWordCorner_right
end XuGap

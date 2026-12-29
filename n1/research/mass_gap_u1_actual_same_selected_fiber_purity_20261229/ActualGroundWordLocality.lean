import XuGap.ActualGroundAtomWord
noncomputable section
open Set
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} {F:ContinuumFields S.resolution ι}

def actualGroundSign (p q:Bool):ℂ:=if p&&q then -1 else 1
theorem actualGroundSign_xor_left (p q r:Bool):
    actualGroundSign (xor p q) r=actualGroundSign p r*actualGroundSign q r:=by
  cases p <;> cases q <;> cases r <;> norm_num [actualGroundSign,xor]
theorem actualGroundSign_xor_right (p q r:Bool):
    actualGroundSign p (xor q r)=actualGroundSign p q*actualGroundSign p r:=by
  cases p <;> cases q <;> cases r <;> norm_num [actualGroundSign,xor]

theorem actualGroundAtom_pair (A B:ActualGroundAtom F)
    (h:apart (tsupport A.f) (tsupport B.f)):
    A.field.val.act*B.field.val.act=
      actualGroundSign A.par B.par • (B.field.val.act*A.field.val.act):=by
  have e:=F.localPair A.i B.i A.f B.f A.compact B.compact h
  change (F.smear A.i A.f).act*(F.smear B.i B.f).act=
    actualGroundSign (F.parity A.i) (F.parity B.i) •
      ((F.smear B.i B.f).act*(F.smear A.i A.f).act)
  unfold actualGroundSign
  split
  · rename_i ht
    rw [if_pos ht] at e
    rw [e]
    apply LinearMap.ext
    intro v
    simp only [LinearMap.neg_apply,LinearMap.smul_apply]
    rw [neg_one_smul ℂ]
  · rename_i ht
    rw [if_neg ht] at e
    rw [one_smul]
    exact e

theorem actualGroundAtom_word (A:ActualGroundAtom F) (q:List (ActualGroundAtom F))
    (h:∀ B∈q,apart (tsupport A.f) (tsupport B.f)):
    A.field.val.act*actualGroundAtomAct q=
      actualGroundSign A.par (actualGroundWordParity q)•
        (actualGroundAtomAct q*A.field.val.act):=by
  induction q with
  | nil=>simp [actualGroundWordParity,actualGroundSign]
  | cons B q ih=>
    have e:=actualGroundAtom_pair A B (h B (by simp))
    have eq:=ih (fun C hC=>h C (by simp [hC]))
    simp only [actualGroundAtomAct_cons,actualGroundWordParity,actualGroundSign_xor_right]
    calc
      _=(A.field.val.act*B.field.val.act)*actualGroundAtomAct q:=by rw [mul_assoc]
      _=(actualGroundSign A.par B.par•(B.field.val.act*A.field.val.act))*actualGroundAtomAct q:=by rw [e]
      _=actualGroundSign A.par B.par•(B.field.val.act*(A.field.val.act*actualGroundAtomAct q)):=by
        rw [smul_mul_assoc,mul_assoc]
      _=actualGroundSign A.par B.par•
          (B.field.val.act*(actualGroundSign A.par (actualGroundWordParity q)•
            (actualGroundAtomAct q*A.field.val.act))):=by rw [eq]
      _=_:=by rw [mul_smul_comm,smul_smul,mul_assoc]

theorem actualGroundWord_pair (l q:List (ActualGroundAtom F))
    (h:∀ A∈l,∀ B∈q,apart (tsupport A.f) (tsupport B.f)):
    actualGroundAtomAct l*actualGroundAtomAct q=
      actualGroundSign (actualGroundWordParity l) (actualGroundWordParity q)•
        (actualGroundAtomAct q*actualGroundAtomAct l):=by
  induction l with
  | nil=>simp [actualGroundWordParity,actualGroundSign]
  | cons A l ih=>
    have e:=actualGroundAtom_word A q (h A (by simp))
    have el:=ih (fun C hC=>h C (by simp [hC]))
    simp only [actualGroundAtomAct_cons,actualGroundWordParity,actualGroundSign_xor_left]
    calc
      _=A.field.val.act*(actualGroundAtomAct l*actualGroundAtomAct q):=by rw [mul_assoc]
      _=A.field.val.act*(actualGroundSign (actualGroundWordParity l) (actualGroundWordParity q)•
          (actualGroundAtomAct q*actualGroundAtomAct l)):=by rw [el]
      _=actualGroundSign (actualGroundWordParity l) (actualGroundWordParity q)•
          ((A.field.val.act*actualGroundAtomAct q)*actualGroundAtomAct l):=by
        rw [mul_smul_comm,mul_assoc]
      _=actualGroundSign (actualGroundWordParity l) (actualGroundWordParity q)•
          ((actualGroundSign A.par (actualGroundWordParity q)•
            (actualGroundAtomAct q*A.field.val.act))*actualGroundAtomAct l):=by rw [e]
      _=_:=by rw [smul_mul_assoc,smul_smul,mul_assoc,mul_comm
        (actualGroundSign (actualGroundWordParity l) (actualGroundWordParity q))]

#print axioms XuGap.actualGroundSign_xor_left
#print axioms XuGap.actualGroundSign_xor_right
#print axioms XuGap.actualGroundAtom_pair
#print axioms XuGap.actualGroundAtom_word
#print axioms XuGap.actualGroundWord_pair
end XuGap

import XuGap.ContinuumSector
noncomputable section
open Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)

def actualSectorsWordAct : List (F.fields univ)→Module.End ℂ S.resolution.smooth
  | []=>1
  | A::l=>A.val.act*actualSectorsWordAct l

def actualSectorsWordBack : List (F.fields univ)→Module.End ℂ S.resolution.smooth
  | []=>1
  | A::l=>actualSectorsWordBack l*A.val.back

theorem actualSectorsWord_vacuum (l:List (F.fields univ)):
    actualSectorsWordAct F l F.vacuum=F.word l:=by
  induction l with
  | nil=>rfl
  | cons A l ih=>simp only [actualSectorsWordAct,Module.End.mul_apply,ih,ContinuumFields.word]

theorem actualSectorsWord_formal (l:List (F.fields univ)) (u v:S.resolution.smooth):
    ⟪(actualSectorsWordAct F l v:H),(u:H)⟫_ℂ=
      ⟪(v:H),(actualSectorsWordBack F l u:H)⟫_ℂ:=by
  induction l generalizing u v with
  | nil=>rfl
  | cons A l ih=>
    simp only [actualSectorsWordAct,actualSectorsWordBack,Module.End.mul_apply]
    rw [A.val.formal,ih]

/-- The bounded commutant need NOT map the smooth domain to itself:
pair the actual graph image against the original formal adjoint. -/
theorem actualSectorsAtom_weakComm (X:H→L[ℂ]H)
    (hX:GraphComm S.resolution.dense (F.fields univ) X)
    (A:F.fields univ) (u v:S.resolution.smooth):
    ⟪(u:H),X (A.val.act v:H)⟫_ℂ=⟪(A.val.back u:H),X v⟫_ℂ:=by
  have e:=(hX A.val A.property).1 _ _ (A.val.closure_act S.resolution.dense v)
  have he:=A.val.closure_back S.resolution.dense u _ _ e
  calc
    _=conj ⟪X (A.val.act v:H),(u:H)⟫_ℂ:=(inner_conj_symm _ _).symm
    _=conj ⟪X v,(A.val.back u:H)⟫_ℂ:=congrArg conj he
    _=_:=inner_conj_symm _ _

theorem actualSectorsWord_weakComm (X:H→L[ℂ]H)
    (hX:GraphComm S.resolution.dense (F.fields univ) X)
    (l:List (F.fields univ)) (u v:S.resolution.smooth):
    ⟪(u:H),X (actualSectorsWordAct F l v:H)⟫_ℂ=
      ⟪(actualSectorsWordBack F l u:H),X v⟫_ℂ:=by
  induction l generalizing u v with
  | nil=>rfl
  | cons A l ih=>
    simp only [actualSectorsWordAct,actualSectorsWordBack,Module.End.mul_apply]
    rw [actualSectorsAtom_weakComm F X hX A u,ih]

#print axioms XuGap.actualSectorsWord_vacuum
#print axioms XuGap.actualSectorsWord_formal
#print axioms XuGap.actualSectorsAtom_weakComm
#print axioms XuGap.actualSectorsWord_weakComm
end XuGap

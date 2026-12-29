import XuGap.ActualSectorsOppositeWord
noncomputable section
open Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {H ι:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)

variable (hDense:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H))
include hDense in
theorem actualSectorsWord_innerZero (u:H)
    (h:∀ l:List (F.fields univ),⟪u,(F.word l:H)⟫_ℂ=0):u=0:=by
  apply hDense.eq_zero_of_inner_left (𝕜:=ℂ)
  rintro ⟨x,⟨w,hw,rfl⟩⟩
  change ⟪u,(w:H)⟫_ℂ=0
  induction hw using Submodule.span_induction with
  | mem x hx=>obtain ⟨l,rfl⟩:=hx; exact h l
  | zero=>simp
  | add a b _ _ ha hb=>simp [Submodule.coe_add,inner_add_right,ha,hb]
  | smul c a _ ha=>simp [Submodule.coe_smul,inner_smul_right,ha]

include hDense in
theorem actualSectorsWord_innerDetect (u:H)
    (h:∀ l:List (F.fields univ),⟪(F.word l:H),u⟫_ℂ=0):u=0:=by
  apply actualSectorsWord_innerZero F hDense u
  intro l
  rw [←inner_conj_symm, h l, map_zero]

variable
  (hGround:S.cut 0 F.vacuum=F.vacuum)
  (hAtom:∀ y:Momentum,∀ A:F.fields univ,∃ B:F.fields univ,∀ v:S.resolution.smooth,
    S.translate y (A.val.act v)=B.val.act (S.translate y v))

include hDense hGround hAtom in
theorem actualSectorsComm_adjointGround (X:H→L[ℂ]H)
    (hX:GraphComm S.resolution.dense (F.fields univ) X):
    S.cut 0 (ContinuousLinearMap.adjoint X F.vacuum)=ContinuousLinearMap.adjoint X F.vacuum:=by
  let w:=ContinuousLinearMap.adjoint X (F.vacuum:H)
  have hz:w-S.cut 0 w=0:=by
    apply actualSectorsWord_innerZero F hDense
    intro l
    have he:=actualSectorsOppositeHighZero S w (F.word l:H)
      (actualSectorsWordBack F l F.vacuum:H) (X F.vacuum)
      (actualSectorsOppositeWord F hGround hAtom X hX l)
    rw [inner_sub_left,(S.cut_band 0).hermitian,←inner_sub_right]
    exact he
  exact (sub_eq_zero.mp hz).symm

include hDense hGround hAtom in
theorem actualSectorsComm_ground (X:H→L[ℂ]H)
    (hX:GraphComm S.resolution.dense (F.fields univ) X):
    S.cut 0 (X F.vacuum)=X F.vacuum:=by
  have hAdj:GraphComm S.resolution.dense (F.fields univ) (ContinuousLinearMap.adjoint X):=by
    intro B hB
    rw [ContinuousLinearMap.adjoint_adjoint]
    exact (hX B hB).symm
  simpa only [ContinuousLinearMap.adjoint_adjoint] using
    actualSectorsComm_adjointGround F hDense hGround hAtom (ContinuousLinearMap.adjoint X) hAdj

include hDense hGround hAtom in
/-- Original Sectors2(c) repeated on a rank-one invariant fiber.
Scalar bounded graph commutant follows from the actual positive
spectrum and compact field algebra, not an independent purity premise. -/
theorem actualSectorsPure_fromRankOne
    (hInv:∀ v:H,(∀ x:Momentum,S.U (splitPosition x) v=v)→
      v∈Submodule.span ℂ ({(F.vacuum:H)}:Set H))
    (X:H→L[ℂ]H) (hX:GraphComm S.resolution.dense (F.fields univ) X):
    ∃ c:ℂ,X=c•1:=by
  have hv:=hInv (X F.vacuum) (fun x=>S.fixed_of_ground
    (actualSectorsComm_ground F hDense hGround hAtom X hX) (splitPosition x))
  obtain ⟨c,hc⟩:=Submodule.mem_span_singleton.mp hv
  have hc':X F.vacuum=c•(F.vacuum:H):=hc.symm
  have hw(l:List (F.fields univ)):X (F.word l:H)=c•(F.word l:H):=by
    apply sub_eq_zero.mp
    apply actualSectorsWord_innerDetect F hDense
    intro q
    have e:=actualSectorsWord_weakComm F X hX l (F.word q) F.vacuum
    have eback:⟪(actualSectorsWordBack F l (F.word q):H),(F.vacuum:H)⟫_ℂ=
        ⟪(F.word q:H),(actualSectorsWordAct F l F.vacuum:H)⟫_ℂ:=by
      have e₀:=congrArg conj (actualSectorsWord_formal F l (F.word q) F.vacuum)
      simpa only [inner_conj_symm] using e₀.symm
    rw [actualSectorsWord_vacuum,hc',inner_smul_right,eback,actualSectorsWord_vacuum] at e
    rw [inner_sub_right,inner_smul_right,e,sub_self]
  refine ⟨c,ContinuousLinearMap.ext ?_⟩
  have he: (fun x:H=>X x) = (fun x:H=>c•x):=by
    apply Continuous.ext_on hDense X.continuous (continuous_const.smul continuous_id)
    rintro _ ⟨w,hw',rfl⟩
    change X (w:H)=c•(w:H)
    induction hw' using Submodule.span_induction with
    | mem x hx=>obtain ⟨l,rfl⟩:=hx; exact hw l
    | zero=>simp
    | add a b _ _ ha hb=>simp [Submodule.coe_add,map_add,ha,hb,smul_add]
    | smul z a _ ha=>simp [Submodule.coe_smul,map_smul,ha,smul_smul,mul_comm]
  intro v
  change X v=c•v
  exact congrFun he v

#print axioms XuGap.actualSectorsWord_innerZero
#print axioms XuGap.actualSectorsWord_innerDetect
#print axioms XuGap.actualSectorsComm_adjointGround
#print axioms XuGap.actualSectorsComm_ground
#print axioms XuGap.actualSectorsPure_fromRankOne
end XuGap

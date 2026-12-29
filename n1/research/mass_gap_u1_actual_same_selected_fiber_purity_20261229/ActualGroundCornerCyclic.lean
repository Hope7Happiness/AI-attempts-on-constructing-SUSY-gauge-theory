import XuGap.ActualGroundAtomWord
noncomputable section
open Set
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)

theorem actualGroundAtom_field_surjective:
    Function.Surjective (ActualGroundAtom.field (F:=F)):=by
  intro A
  obtain ⟨i,f,hf,_,hA⟩:=A.property
  exact ⟨⟨i,f,hf⟩,Subtype.ext hA.symm⟩

theorem actualGroundAtom_word_surjective:
    Function.Surjective (List.map (ActualGroundAtom.field (F:=F))):=by
  intro l
  induction l with
  | nil=>exact ⟨[],rfl⟩
  | cons A l ih=>
    obtain ⟨a,ha⟩:=actualGroundAtom_field_surjective F A
    obtain ⟨q,hq⟩:=ih
    exact ⟨a::q,by simp [ha,hq]⟩

/-- The closed ground space is the true range of cut0 and the closure
of compressed actual compact-word states. This is the common original
cyclic corner, not a selected factor or an arbitrary algebra. -/
theorem actualGroundCorner_cyclic
    (hDense:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H))
    (hGround:S.cut 0 F.vacuum=F.vacuum):
    closure (↑(Submodule.span ℂ (range (fun l:List (ActualGroundAtom F)=>
      actualGroundAtomCorner l F.vacuum))):Set H)=
      (↑(LinearMap.range (S.cut 0).toLinearMap):Set H):=by
  let E:=S.cut 0
  let K:=Submodule.span ℂ (range (fun l:List (ActualGroundAtom F)=>actualGroundAtomCorner l F.vacuum))
  let M:=F.generated.map S.resolution.smooth.subtype
  have hu:(S.input 0).includeBand F.vacuum=F.vacuum:=Subtype.ext hGround
  have hClosed:IsClosed (↑(LinearMap.range E.toLinearMap):Set H):=by
    have he:(↑(LinearMap.range E.toLinearMap):Set H)={v:H|E v=v}:=by
      ext v
      constructor
      · rintro ⟨u,rfl⟩
        exact (S.cut_band 0).idem u
      · intro hv
        exact ⟨v,hv⟩
    rw [he]
    exact isClosed_eq E.continuous continuous_id
  have hK:↑K⊆(↑(LinearMap.range E.toLinearMap):Set H):=by
    apply Submodule.span_le.mpr
    rintro _ ⟨l,rfl⟩
    exact ⟨(actualGroundAtomAct l ((S.input 0).includeBand F.vacuum):H),rfl⟩
  have hM: E '' (↑M:Set H)⊆↑K:=by
    rintro _ ⟨v,hv,rfl⟩
    obtain ⟨w,hw,rfl⟩:=hv
    change E (w:H)∈K
    induction hw using Submodule.span_induction with
    | mem x hx=>
      obtain ⟨l,rfl⟩:=hx
      obtain ⟨q,hq⟩:=actualGroundAtom_word_surjective F l
      apply Submodule.subset_span
      refine ⟨q,?_⟩
      change actualGroundWordCorner F (q.map ActualGroundAtom.field) F.vacuum=
        E (F.word l:H)
      rw [actualGroundWordCorner_apply,hu,hq,actualSectorsWord_vacuum]
    | zero=>simp
    | add a b _ _ ha hb=>simpa [Submodule.coe_add,map_add] using K.add_mem ha hb
    | smul c a _ ha=>simpa [Submodule.coe_smul,map_smul] using K.smul_mem c ha
  apply subset_antisymm (closure_minimal hK hClosed)
  rintro _ ⟨w,rfl⟩
  exact closure_mono hM
    (image_closure_subset_closure_image E.continuous ⟨w,hDense w,rfl⟩)

#print axioms XuGap.actualGroundAtom_field_surjective
#print axioms XuGap.actualGroundAtom_word_surjective
#print axioms XuGap.actualGroundCorner_cyclic
end XuGap

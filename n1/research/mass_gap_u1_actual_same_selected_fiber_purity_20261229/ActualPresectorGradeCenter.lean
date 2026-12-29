import XuGap.ContinuumSector
import XuGap.MomentumMesh
noncomputable section
open Filter Topology Set
open scoped InnerProductSpace
namespace XuGap
theorem actualPresectorSplit_joint (p:FourMomentum):splitPosition (jointVector p)=p:=by
  apply Prod.ext
  · rfl
  · ext j
    rfl
variable {H ι L:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (F:ContinuumFields S.resolution ι) (A:LorentzAction S L)
  (z:L)
  (hV:(A.motion z).W F.vacuum=F.vacuum)
  (hAtom:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
     ∀ v:S.resolution.smooth,
       (A.motion z).W ((F.smear i f).act v:H)=
         if F.parity i then -((F.smear i f).act (A.transform z v):H)
         else ((F.smear i f).act (A.transform z v):H))
include hV hAtom in
theorem actualPresectorGrade_center_word (w:List (F.fields univ)):
    F.grade.sign (F.word w)=(A.motion z).W (F.word w):=by
  induction w with
  | nil => exact F.evenVacuum.trans hV.symm
  | cons a w ih =>
    obtain ⟨i,f,hf,_,he⟩:=a.property
    have hw:F.grade.core (F.word w)=A.transform z (F.word w):=Subtype.ext ih
    change F.grade.sign (a.val.act (F.word w))=(A.motion z).W (a.val.act (F.word w))
    rw [he,hAtom i f hf]
    have h:=F.odd_even i f (F.word w)
    rw [hw] at h
    cases hp:F.parity i with
    | false => simpa [hp,Grading.output] using h.symm
    | true =>
      simp only [hp,Grading.output,if_true,ContinuousLinearMap.neg_apply] at h
      change F.grade.sign ((F.smear i f).act (F.word w))=-((F.smear i f).act (A.transform z (F.word w)):H)
      rw [h,neg_neg]
include hV hAtom in
theorem actualPresectorGrade_center
    (hDense:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H)):
    ∀ v:H,F.grade.sign v=(A.motion z).W v:=by
  have hSpan(v:S.resolution.smooth)(hv:v∈F.generated):
      F.grade.sign v=(A.motion z).W v:=by
    induction hv using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨w,rfl⟩:=hx
      exact actualPresectorGrade_center_word F A z hV hAtom w
    | zero => simp
    | add x y _ _ hx hy => simp [map_add,hx,hy]
    | smul c x _ hx => simp [map_smul,hx]
  have hclosed:IsClosed {v:H|F.grade.sign v=(A.motion z).W v}:=
    isClosed_eq F.grade.sign.continuous (A.motion z).W.continuous
  have hsub:(↑(F.generated.map S.resolution.smooth.subtype):Set H)⊆
      {v:H|F.grade.sign v=(A.motion z).W v}:=by
    rintro v ⟨w,hw,rfl⟩
    exact hSpan w hw
  have hAll:=closure_minimal hsub hclosed
  rw [hDense.closure_eq] at hAll
  exact fun v=>hAll (mem_univ _)
include hV hAtom in
theorem actualPresectorGrade_move
    (hDense:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H))
    (hPosition:∀ x:Momentum,A.position z x=x)
    (p:FourMomentum):Commute F.grade.sign (S.U p):=by
  apply ContinuousLinearMap.ext
  intro v
  have h:=A.covariant z (jointVector p) v
  rw [hPosition,actualPresectorSplit_joint] at h
  have hΓ:=actualPresectorGrade_center F A z hV hAtom hDense
  change F.grade.sign (S.U p v)=S.U p (F.grade.sign v)
  rw [hΓ,hΓ]
  exact h.symm
include hV hAtom in
theorem actualPresectorGrade_lorentz
    (hDense:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H))
    (hCentral:∀ g:L,z*g=g*z) (g:L) (v:H):
    F.grade.sign ((A.motion g).W v)=(A.motion g).W (F.grade.sign v):=by
  have hΓ:=actualPresectorGrade_center F A z hV hAtom hDense
  rw [hΓ,hΓ,←A.product,←A.product,hCentral]
#print axioms XuGap.actualPresectorSplit_joint
#print axioms XuGap.actualPresectorGrade_center_word
#print axioms XuGap.actualPresectorGrade_center
#print axioms XuGap.actualPresectorGrade_move
#print axioms XuGap.actualPresectorGrade_lorentz
end XuGap

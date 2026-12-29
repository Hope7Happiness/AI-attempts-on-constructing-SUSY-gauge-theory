import XuGap.ActualPresectorPointCovariance
noncomputable section
open scoped InnerProductSpace
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (F:ContinuumFields S.resolution (Bool×W)) (A:LorentzAction S L)
  (a:L→*Module.End ℂ W)
def actualTaggedOriginalMix (g:L) (i:Bool×W):(Bool×W)→₀ ℂ:=
  Finsupp.single (i.1,a g i.2) 1
omit [TopologicalSpace L] in
theorem actualTaggedOriginalMix_sum (g:L) (p:Bool) (w:W):
    (actualTaggedOriginalMix a g (p,w)).sum (fun i c=>c • i.2)=a g w:=by
  rw [actualTaggedOriginalMix,Finsupp.sum_single_index (by simp),one_smul]
omit [TopologicalSpace L] in
theorem actualTaggedOriginalMix_parity (g:L) (p:Bool) (w:W) (j:Bool×W)
    (hj:j∈(actualTaggedOriginalMix a g (p,w)).support):j.1=p:=by
  have h:j=(p,a g w):=Finset.mem_singleton.mp (Finsupp.support_single_subset hj)
  exact congrArg Prod.fst h
/-- The selected original sector uses the actual physical compact fields,
joint spectrum and Lorentz action. The only point covariance needed by the
formal record is derived from the stronger native compact-smear identities. -/
def actualTaggedOriginalSector
    (cyclic:F.cyclic)
    (ground:S.cut 0 F.vacuum=F.vacuum)
    (unique:∀ v:H,⟪(F.vacuum:H),v⟫_ℂ=0→
      (∀ x:Momentum,S.U (splitPosition x) v=v)→v=0)
    (fixed:∀ g,(A.motion g).W F.vacuum=F.vacuum)
    (gen:∀ j,IsTranslationGenerator S j (F.susy.P j))
    (grade:∀ x,Commute F.grade.sign (S.U x))
    (gradeMotion:∀ g v,F.grade.sign ((A.motion g).W v)=(A.motion g).W (F.grade.sign v))
    (charge:∀ i x v,F.susy.Q i (S.translate x v)=S.translate x (F.susy.Q i v))
    (chargeAdj:∀ i x v,F.susy.bar i (S.translate x v)=S.translate x (F.susy.bar i v))
    (hTrans:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
      ∀ (y:Momentum) (v:S.resolution.smooth),S.translate y ((F.smear i f).act v)=
        (F.smear i (actualTestShift y f)).act (S.translate y v))
    (hCov:∀ g i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→∀ v:S.resolution.smooth,
      A.transform g ((F.smear i f).act v)=
        (F.smear (i.1,a g i.2) (actualShapePush (A.position g) f)).act (A.transform g v)):
    ContinuumSector S L (Bool×W) where
  fields:=F
  action:=A
  cyclic:=cyclic
  ground:=ground
  unique:=unique
  fixed:=fixed
  generators:=gen
  grading:=grade
  gradedMotion:=gradeMotion
  charge:=charge
  chargeAdj:=chargeAdj
  translate:=actualPresectorPoint_translate F hTrans
  mix:=actualTaggedOriginalMix a
  transform g i x u v:=by
    rw [actualTaggedOriginalMix,Finsupp.sum_single_index (by simp),one_mul]
    exact actualPresectorPoint_transform F A (fun g i=>(i.1,a g i.2)) hCov g i x u v
#print axioms XuGap.actualTaggedOriginalMix_sum
#print axioms XuGap.actualTaggedOriginalMix_parity
#print axioms XuGap.actualTaggedOriginalSector
end XuGap

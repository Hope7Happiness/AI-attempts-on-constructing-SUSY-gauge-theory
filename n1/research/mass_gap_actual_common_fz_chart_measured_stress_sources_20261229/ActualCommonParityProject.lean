import XuGap.ActualTaggedCommonEquiv
noncomputable section
namespace XuGap
variable {W:Type} [AddCommGroup W] [Module ℂ W]
  (Γ:Module.End ℂ W) (hΓ:Γ*Γ=1)
/-- The literal ±1 eigenspace projections of the original common parity. -/
def actualCommonParityProject (p:Bool):Module.End ℂ W:=
  (1/2:ℂ) • (1+(if p then (-1:ℂ) else 1) • Γ)
theorem actualCommonParityProject_sum (w:W):
    actualCommonParityProject Γ false w+actualCommonParityProject Γ true w=w:=by
  simp only [actualCommonParityProject,if_false,Bool.false_eq_true,if_true,LinearMap.smul_apply,
    LinearMap.add_apply,one_smul,Module.End.one_apply,neg_one_smul,LinearMap.neg_apply,smul_add,smul_neg,smul_smul]
  module
include hΓ in
theorem actualCommonParityProject_product (p t:Bool) (w:W):
    actualCommonParityProject Γ t (actualCommonParityProject Γ p w)=
      if p=t then actualCommonParityProject Γ t w else 0:=by
  have h (v:W):Γ (Γ v)=v:=by
    change (Γ*Γ) v=v
    rw [hΓ]
    rfl
  cases p <;> cases t <;>
    simp only [actualCommonParityProject,if_false,Bool.false_eq_true,Bool.true_eq_false,if_true,
      LinearMap.smul_apply,LinearMap.add_apply,one_smul,Module.End.one_apply,neg_one_smul,LinearMap.neg_apply,map_add,map_smul,map_neg,h,smul_add,smul_neg,smul_smul] <;>
      module
include hΓ in
theorem actualCommonParityProject_sign (p:Bool) (w:W):
    actualCommonParityProject Γ p (Γ w)=
      if p then -actualCommonParityProject Γ p w else actualCommonParityProject Γ p w:=by
  have h:Γ (Γ w)=w:=by
    change (Γ*Γ) w=w
    rw [hΓ]
    rfl
  cases p <;> simp only [actualCommonParityProject,if_false,if_true,Bool.false_eq_true,
    LinearMap.smul_apply,LinearMap.add_apply,Module.End.one_apply,one_smul,neg_one_smul,LinearMap.neg_apply,h,smul_add,smul_neg,smul_smul] <;> module
variable {D:Type} [AddCommGroup D] [Module ℂ D]
  (Rall:OriginalRealCompactTest→W→ₗ[ℂ]Module.End ℂ D)
def actualCommonTaggedRead (f:OriginalRealCompactTest) (p:Bool):W→ₗ[ℂ]Module.End ℂ D:=
  (Rall f).comp (actualCommonParityProject Γ p)
include hΓ in
theorem actualCommonTaggedRead_project (f:OriginalRealCompactTest) (p t:Bool) (w:W):
    actualCommonTaggedRead Γ Rall f t (actualCommonParityProject Γ p w)=
      if p=t then actualCommonTaggedRead Γ Rall f t w else 0:=by
  change Rall f (actualCommonParityProject Γ t (actualCommonParityProject Γ p w))=_
  rw [actualCommonParityProject_product Γ hΓ]
  split <;> simp only [actualCommonTaggedRead,LinearMap.comp_apply,map_zero]
include hΓ in
theorem actualCommonTaggedRead_sign (f:OriginalRealCompactTest) (p:Bool) (w:W):
    actualCommonTaggedRead Γ Rall f p (Γ w)=
      if p then -actualCommonTaggedRead Γ Rall f p w else actualCommonTaggedRead Γ Rall f p w:=by
  change Rall f (actualCommonParityProject Γ p (Γ w))=_
  rw [actualCommonParityProject_sign Γ hΓ]
  cases p <;> simp only [if_false,if_true,Bool.false_eq_true,map_neg,actualCommonTaggedRead,LinearMap.comp_apply]
theorem actualCommonParityProject_even {w:W} (hw:Γ w=w):
    actualCommonParityProject Γ false w=w:=by
  simp only [actualCommonParityProject,if_false,Bool.false_eq_true,LinearMap.smul_apply,
    LinearMap.add_apply,Module.End.one_apply,one_smul,hw]
  module
#print axioms XuGap.actualCommonParityProject_sum
#print axioms XuGap.actualCommonParityProject_product
#print axioms XuGap.actualCommonTaggedRead_project
#print axioms XuGap.actualCommonParityProject_sign
#print axioms XuGap.actualCommonTaggedRead_sign
#print axioms XuGap.actualCommonParityProject_even
end XuGap

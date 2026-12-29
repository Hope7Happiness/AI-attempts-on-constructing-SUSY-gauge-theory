import XuGap.ActualOriginalSpectatorWardZero851

/-! Extend the original homogeneous ordered Ward to arbitrary central
labels by the exact involutive parity splitting, preserving spectator
order. The projections are linear and do not change the test profiles. -/
noncomputable section
open scoped BigOperators ComplexConjugate InnerProductSpace
namespace XuGap.NativeOriginalSpectatorRead947
open NativeOriginalSpectatorWord947
variable {V T:Type} [AddCommGroup V] [Module ℂ V]
  (sign:Module.End ℂ V) (hSign:∀ v,sign (sign v)=v)

def originalParitySplit (p:Bool) (v:V) : V :=
  (1/2:ℂ) • (v+(if p then (-1:ℂ) else 1) • sign v)

theorem originalParitySplit_sum (v:V) :
    originalParitySplit sign false v+originalParitySplit sign true v=v := by
  simp only [originalParitySplit,if_false,if_true,Bool.false_eq_true,one_smul,neg_one_smul,smul_add,smul_neg]
  module

include hSign in
theorem originalParitySplit_grade (p:Bool) (v:V) :
    sign (originalParitySplit sign p v)=
      if p then -originalParitySplit sign p v else originalParitySplit sign p v := by
  cases p <;> simp only [originalParitySplit,if_false,if_true,Bool.false_eq_true,map_smul,map_add,one_smul,
    neg_one_smul,map_neg,hSign,smul_neg,smul_add] <;> module

variable (adm:∀ n:ℕ,(Fin n→T)→Prop)
  (q:Module.End ℂ V) (hOdd:∀ v,sign (q v)= -q (sign v))
  (one:Word adm (sign:=sign)→V→ₗ[ℂ]ℂ)
  (two:Word adm (sign:=sign)→SitePair→PairValue V)
  (g:Word adm (sign:=sign)) (x:SitePair)

def originalOneWardResidual : V→ₗ[ℂ]ℂ :=
  (∑ j:Fin g.length,(-1:ℂ)^prefixCount adm g j • one (variationWord adm q hOdd g j))+
  (-1:ℂ)^parityCount adm g • ((one g).comp q)

def originalTwoWardResidual : PairValue V :=
  (∑ j:Fin g.length,(-1:ℂ)^prefixCount adm g j • two (variationWord adm q hOdd g j) x)+
    (-1:ℂ)^parityCount adm g •
      (((two g x).comp q)+ (((two g x).flip.comp q).flip).comp sign)

include hSign in
theorem originalOneWard_extend
    (hom:∀ (p:Bool) v,sign v=(if p then -v else v)→ originalOneWardResidual sign adm q hOdd one g v=0)
    (v:V):originalOneWardResidual sign adm q hOdd one g v=0 := by
  have h₀ := hom false _ (originalParitySplit_grade sign hSign false v)
  have h₁ := hom true _ (originalParitySplit_grade sign hSign true v)
  have h := congrArg (originalOneWardResidual sign adm q hOdd one g) (originalParitySplit_sum sign v)
  rw [map_add,h₀,h₁,zero_add] at h
  exact h.symm

include hSign in
theorem originalTwoWard_extend
    (hom:∀ (p t:Bool) v w,sign v=(if p then -v else v)→sign w=(if t then -w else w)→
      originalTwoWardResidual sign adm q hOdd two g x v w=0)
    (v w:V):originalTwoWardResidual sign adm q hOdd two g x v w=0 := by
  let A:=originalTwoWardResidual sign adm q hOdd two g x
  have h (p t:Bool) : A (originalParitySplit sign p v) (originalParitySplit sign t w)=0 :=
    hom p t _ _ (originalParitySplit_grade sign hSign p v) (originalParitySplit_grade sign hSign t w)
  have hv := originalParitySplit_sum sign v
  have hw := originalParitySplit_sum sign w
  calc
    A v w = A (originalParitySplit sign false v+originalParitySplit sign true v)
        (originalParitySplit sign false w+originalParitySplit sign true w) :=
      congrArg₂ (fun a b=>A a b) hv.symm hw.symm
    _ = 0 := by simp only [map_add,LinearMap.add_apply,h,add_zero]

#print axioms XuGap.NativeOriginalSpectatorRead947.originalParitySplit_sum
#print axioms XuGap.NativeOriginalSpectatorRead947.originalParitySplit_grade
#print axioms XuGap.NativeOriginalSpectatorRead947.originalOneWard_extend
#print axioms XuGap.NativeOriginalSpectatorRead947.originalTwoWard_extend
end XuGap.NativeOriginalSpectatorRead947

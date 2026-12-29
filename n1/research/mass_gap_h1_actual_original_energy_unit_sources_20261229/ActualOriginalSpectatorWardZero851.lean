import XuGap.NativeOriginalSpectatorRead947

/-! The literal original common Euclidean graded Ward is the sum
over ordered spectator factors followed by the central insertion(s).
The observed phase is obtained by solving that zero identity, not
by independently positing the signed moved probe. -/
noncomputable section
open scoped BigOperators ComplexConjugate InnerProductSpace
namespace XuGap.NativeOriginalSpectatorRead947
open NativeOriginalSpectatorWord947

theorem originalSpectatorWard_solve {n p:ℕ} (x:Fin n→ℂ) (N:Fin n→ℕ)
    (v:ℂ) (h: (∑ j,(-1:ℂ)^(N j)*x j)+(-1:ℂ)^p*v=0) :
    v=∑ j,(-(-1:ℂ)^(p+N j))*x j := by
  have hs : (-1:ℂ)^p * (-1:ℂ)^p = 1 := by rw [← mul_pow]; norm_num
  have hh := congrArg (fun z:ℂ=>-(-1)^p*z) h
  simp only [mul_add,mul_zero,neg_mul] at hh
  rw [← mul_assoc ((-1:ℂ)^p) ((-1:ℂ)^p) v,hs,one_mul,← sub_eq_add_neg,sub_eq_zero] at hh
  calc
    v = -((-1:ℂ)^p * (∑ j,(-1:ℂ)^(N j)*x j)) := hh.symm
    _ = ∑ j,(-(-1:ℂ)^(p+N j))*x j := by
      rw [← neg_mul,Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _
      rw [pow_add]
      ring

variable {V T : Type} [AddCommGroup V] [Module ℂ V]
  {sign:Module.End ℂ V}
  (adm:∀ n:ℕ,(Fin n→T)→Prop)
  (q:Module.End ℂ V) (hOdd:∀ v,sign (q v)= -q (sign v))
  (one:Word adm (sign:=sign)→V→ₗ[ℂ]ℂ)
  (two:Word adm (sign:=sign)→SitePair→PairValue V)

theorem originalSpectatorWard_one (g:Word adm (sign:=sign)) (v:V)
    (zeroWard:(∑ j:Fin g.length,(-1:ℂ)^prefixCount adm g j*
          one (variationWord adm q hOdd g j) v)+(-1:ℂ)^parityCount adm g*one g (q v)=0) :
    one g (q v)=∑ j:Fin g.length,(-(-1:ℂ)^(parityCount adm g+prefixCount adm g j))*
       one (variationWord adm q hOdd g j) v :=
  originalSpectatorWard_solve _ _ _ zeroWard

theorem originalSpectatorWard_two (g:Word adm (sign:=sign)) (x:SitePair) (v w:V)
    (zeroWard:(∑ j:Fin g.length,(-1:ℂ)^prefixCount adm g j*
          two (variationWord adm q hOdd g j) x v w)+
        (-1:ℂ)^parityCount adm g*(two g x (q v) w+two g x (sign v) (q w))=0) :
    (∑ j:Fin g.length,(-(-1:ℂ)^(parityCount adm g+prefixCount adm g j))*
       two (variationWord adm q hOdd g j) x v w)=
      two g x (q v) w+two g x (sign v) (q w) :=
  (originalSpectatorWard_solve _ _ _ zeroWard).symm

#print axioms XuGap.NativeOriginalSpectatorRead947.originalSpectatorWard_solve
#print axioms XuGap.NativeOriginalSpectatorRead947.originalSpectatorWard_one
#print axioms XuGap.NativeOriginalSpectatorRead947.originalSpectatorWard_two
end XuGap.NativeOriginalSpectatorRead947

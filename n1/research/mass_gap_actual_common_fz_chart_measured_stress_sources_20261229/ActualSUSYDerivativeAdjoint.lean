import XuGap.ActualFZFromOriginalWard
noncomputable section
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {D:Submodule ℂ H}
  (S:Superalgebra D)
theorem actualSUSYBispinor_adjoint (i j:Fin 2):
    CoreAdjoint (bispinor S.P i j) (bispinor S.P j i):=by
  have hQ:CoreAdjoint (S.Q i) (S.bar i):=S.adj i
  have hB:CoreAdjoint (S.bar j) (S.Q j):=S.adj_bar j
  have h1:=hQ.mul hB
  have h2:=hB.mul hQ
  have h:CoreAdjoint (S.Q i*S.bar j+S.bar j*S.Q i) (S.Q j*S.bar i+S.bar i*S.Q j):=by
    intro x y
    rw [LinearMap.add_apply,LinearMap.add_apply,inner_add_left,inner_add_right,h1,h2]
  rw [S.mixed,S.mixed] at h
  intro x y
  have he:=h x y
  simp only [LinearMap.smul_apply,inner_smul_left,inner_smul_right,map_ofNat] at he
  exact mul_left_cancel₀ (by norm_num:(2:ℂ)≠0) he
theorem actualSUSYDerivative_adjoint (i j:Fin 2) (A B:Module.End ℂ D)
    (h:CoreAdjoint A B):CoreAdjoint (S.deriv i j A) (S.deriv j i B):=by
  have hP:=actualSUSYBispinor_adjoint S i j
  have hD:=hP.even h
  intro x y
  simp only [Superalgebra.deriv,translationAction,LinearMap.smul_apply,inner_smul_left,inner_smul_right,Complex.conj_I]
  rw [hD,LinearMap.neg_apply,inner_neg_right]
  ring
#print axioms XuGap.actualSUSYBispinor_adjoint
#print axioms XuGap.actualSUSYDerivative_adjoint
end XuGap

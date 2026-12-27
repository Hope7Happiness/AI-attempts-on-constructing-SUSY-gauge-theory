import XuGap.GradedVariation

/-!
# Translation and chirality on common-domain smears, Xu §§3–4

In the chosen spin frame the indices 0, 1 of Fin 2 stand for +, −.
The actions on a smearing preserve the original operator order.
-/
noncomputable section
namespace XuGap
open scoped InnerProductSpace
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  {D : Submodule ℂ H} (S : Superalgebra D)

/-- Complex spacetime derivative in spinor components. -/
def Superalgebra.deriv (i j : Fin 2) : Module.End ℂ (Module.End ℂ D) :=
  translationAction (bispinor S.P i j)

/-- Undotted charge in the descent convention. -/
def Superalgebra.undotted (i : Fin 2) (p : Bool) : Module.End ℂ (Module.End ℂ D) :=
  rotatedAction (S.Q i) p

/-- Dotted charge in the descent convention. -/
def Superalgebra.dotted (j : Fin 2) (p : Bool) : Module.End ℂ (Module.End ℂ D) :=
  rotatedAction (S.bar j) p

theorem Superalgebra.physical_derivative (i j : Fin 2) (X : Module.End ℂ D) :
    bispinor S.P i j * X - X * bispinor S.P i j =
      (-Complex.I) • S.deriv i j X := by
  simp only [Superalgebra.deriv, translationAction, LinearMap.smul_apply,
    gradedAction_even, smul_smul, neg_mul, Complex.I_mul_I, neg_neg, one_smul]

theorem Superalgebra.chiral_derivative (i j : Fin 2) (p : Bool) (X : Module.End ℂ D)
    (hx : gradedAction (S.bar j) p X = 0) :
    S.deriv i j X = (Complex.I / 2) •
      gradedAction (S.bar j) (!p) (gradedAction (S.Q i) p X) := by
  have h := gradedAction_pair (S.Q i) (S.bar j) X p
  rw [hx, map_zero, zero_add, S.mixed, gradedAction_scalar] at h
  rw [h, smul_smul, div_mul_cancel₀ _ (two_ne_zero : (2:ℂ) ≠ 0)]
  rfl

theorem Superalgebra.descent_mixed (i j : Fin 2) (p : Bool) (X : Module.End ℂ D) :
    S.dotted j (!p) (S.undotted i p X) + S.undotted i (!p) (S.dotted j p X) =
      (2 : ℂ) • S.deriv i j X := by
  rw [add_comm]
  simp only [Superalgebra.dotted, Superalgebra.undotted, Superalgebra.deriv,
    rotatedAction_pair, S.mixed, translationAction, LinearMap.smul_apply,
    gradedAction_scalar]
  exact smul_comm _ _ _

theorem Superalgebra.descent_dotted (i j : Fin 2) (p : Bool) (X : Module.End ℂ D) :
    S.dotted i (!p) (S.dotted j p X) + S.dotted j (!p) (S.dotted i p X) = 0 :=
  rotatedAction_zero _ _ X p (S.bb i j)

theorem Superalgebra.descent_undotted (i j : Fin 2) (p : Bool) (X : Module.End ℂ D) :
    S.undotted i (!p) (S.undotted j p X) + S.undotted j (!p) (S.undotted i p X) = 0 :=
  rotatedAction_zero _ _ X p (S.qq i j)

theorem Superalgebra.dotted_square (j : Fin 2) (p : Bool) (X : Module.End ℂ D) :
    S.dotted j (!p) (S.dotted j p X) = 0 :=
  rotatedAction_square _ X p (S.bb j j)

theorem Superalgebra.undotted_square (i : Fin 2) (p : Bool) (X : Module.End ℂ D) :
    S.undotted i (!p) (S.undotted i p X) = 0 :=
  rotatedAction_square _ X p (S.qq i i)

theorem Superalgebra.bispinor_commute (i j : Fin 2) (X : Module.End ℂ D)
    (h : ∀ μ, Commute (S.P μ) X) : Commute (bispinor S.P i j) X := by
  unfold bispinor
  split
  · split
    · exact (h 0).add_left (h 3)
    · exact (h 0).sub_left (h 3)
  · split
    · exact (h 1).sub_left ((h 2).smul_left Complex.I)
    · exact (h 1).add_left ((h 2).smul_left Complex.I)

theorem Superalgebra.bispinor_pair (i j k l : Fin 2) :
    Commute (bispinor S.P i j) (bispinor S.P k l) := by
  have a := S.bispinor_commute i j (S.Q k) (fun μ => S.commQ μ k)
  have b := S.bispinor_commute i j (S.bar l) (fun μ => S.commBar μ l)
  have h := ((a.mul_right b).add_right (b.mul_right a)).smul_right (2 : ℂ)⁻¹
  rw [S.mixed, inv_smul_smul₀ two_ne_zero] at h
  exact h

theorem Superalgebra.deriv_pair (i j k l : Fin 2) (X : Module.End ℂ D) :
    S.deriv i j (S.deriv k l X) = S.deriv k l (S.deriv i j X) :=
  translationAction_pair _ _ X (S.bispinor_pair i j k l)

theorem Superalgebra.dotted_deriv (k i j : Fin 2) (p : Bool) (X : Module.End ℂ D) :
    S.dotted k p (S.deriv i j X) = S.deriv i j (S.dotted k p X) :=
  rotatedAction_translation _ _ X p (S.bispinor_commute i j (S.bar k) (fun μ => S.commBar μ k))

theorem Superalgebra.undotted_deriv (k i j : Fin 2) (p : Bool) (X : Module.End ℂ D) :
    S.undotted k p (S.deriv i j X) = S.deriv i j (S.undotted k p X) :=
  rotatedAction_translation _ _ X p (S.bispinor_commute i j (S.Q k) (fun μ => S.commQ μ k))

/-- Both sides are tested on the domain. In particular the term on the bra
gets the adjoint of the physical charge before the common phase is applied. -/
theorem Superalgebra.dotted_form (j : Fin 2) (p : Bool) (X : Module.End ℂ D) (x y : D) :
    ⟪x,S.dotted j p X y⟫_ℂ = descentPhase *
      (⟪S.Q j x,X y⟫_ℂ + (if p then ⟪x,X (S.bar j y)⟫_ℂ else -⟪x,X (S.bar j y)⟫_ℂ)) := by
  cases p <;> simp only [Superalgebra.dotted, rotatedAction, LinearMap.smul_apply,
    inner_smul_right, gradedAction_even, gradedAction_odd, LinearMap.add_apply,
    LinearMap.sub_apply, Module.End.mul_apply, inner_add_right, inner_sub_right, S.adj,
    Bool.false_eq_true, if_false, if_true, LinearMap.neg_apply, inner_neg_right, sub_eq_add_neg]

theorem Superalgebra.undotted_form (i : Fin 2) (p : Bool) (X : Module.End ℂ D) (x y : D) :
    ⟪x,S.undotted i p X y⟫_ℂ = descentPhase *
      (⟪S.bar i x,X y⟫_ℂ + (if p then ⟪x,X (S.Q i y)⟫_ℂ else -⟪x,X (S.Q i y)⟫_ℂ)) := by
  cases p <;> simp only [Superalgebra.undotted, rotatedAction, LinearMap.smul_apply,
    inner_smul_right, gradedAction_even, gradedAction_odd, LinearMap.add_apply,
    LinearMap.sub_apply, Module.End.mul_apply, inner_add_right, inner_sub_right, S.adj_bar,
    Bool.false_eq_true, if_false, if_true, LinearMap.neg_apply, inner_neg_right, sub_eq_add_neg]

#print axioms XuGap.Superalgebra.physical_derivative
#print axioms XuGap.Superalgebra.chiral_derivative
#print axioms XuGap.Superalgebra.descent_mixed
#print axioms XuGap.Superalgebra.descent_dotted
#print axioms XuGap.Superalgebra.descent_undotted
#print axioms XuGap.Superalgebra.dotted_square
#print axioms XuGap.Superalgebra.undotted_square
#print axioms XuGap.Superalgebra.bispinor_commute
#print axioms XuGap.Superalgebra.bispinor_pair
#print axioms XuGap.Superalgebra.deriv_pair
#print axioms XuGap.Superalgebra.dotted_deriv
#print axioms XuGap.Superalgebra.undotted_deriv
#print axioms XuGap.Superalgebra.dotted_form
#print axioms XuGap.Superalgebra.undotted_form

end XuGap

import XuGap.GradedVariation
import ChiralRootDescent

/-!
# Realizing the list descent on a common operator domain, Xu §5

An operator of definite parity is recorded together with its signed copy.
Swapping the two entries extends the parity sign to inhomogeneous sums.
The first projection restores the original noncommutative product.
-/
noncomputable section
namespace XuGap

variable {R : Type} [Ring R] [Algebra ℂ R]

theorem translationAction_product (P X Y : R) :
    translationAction P (X * Y) = translationAction P X * Y + X * translationAction P Y := by
  have e := gradedAction_product P X Y false false
  simp only [Bool.false_xor, Bool.false_eq_true, if_false] at e
  simp only [translationAction, LinearMap.smul_apply, e, smul_add,
    smul_mul_assoc, mul_smul_comm]

theorem rotatedAction_product (Q X Y : R) (p t : Bool) :
    rotatedAction Q (p ^^ t) (X * Y) =
      rotatedAction Q p X * Y + (if p then -X else X) * rotatedAction Q t Y := by
  simp only [rotatedAction, LinearMap.smul_apply, gradedAction_product, smul_add,
    smul_mul_assoc, mul_smul_comm]

/-- For a physical charge Q the differential uses Xu's common descent phase. -/
def pairedDescent (Q : R) : ChiralRootDescent.Descent (R × R) where
  zero := 0
  one := 1
  par := Prod.swap
  q X := (descentPhase • (Q * X.1 - X.2 * Q), descentPhase • (X.1 * Q - Q * X.2))
  add_assoc := add_assoc
  add_comm := add_comm
  add_zero := add_zero
  add_neg := add_neg_cancel
  mul_assoc := mul_assoc
  mul_one := mul_one
  one_mul := one_mul
  mul_add := mul_add
  add_mul := add_mul
  par_mul _ _ := rfl
  par_one := rfl
  q_add X Y := by
    ext <;> simp only [Prod.fst_add, Prod.snd_add, mul_add, add_mul, smul_sub, smul_add] <;> abel
  q_one := by simp
  q_mul X Y := by
    ext <;> simp only [Prod.fst_mul, Prod.snd_mul, Prod.fst_add, Prod.snd_add,
      Prod.fst_swap, Prod.snd_swap, smul_mul_assoc, mul_smul_comm, ← smul_add] <;>
      congr 1 <;> noncomm_ring

/-- Translation is even, so it acts componentwise. -/
def pairedTranslation (Q P : R) :
    @ChiralRootDescent.Translation (R × R) (pairedDescent Q) := by
  letI := pairedDescent Q
  exact {
  d := fun X => (translationAction P X.1, translationAction P X.2)
  add := fun _ _ => Prod.ext (map_add _ _ _) (map_add _ _ _)
  mul := fun _ _ => Prod.ext (translationAction_product _ _ _) (translationAction_product _ _ _)
  one := Prod.ext (translationAction_one _) (translationAction_one _) }

theorem pairedDescent_even (Q X : R) :
    (pairedDescent Q).q (X, X) = (rotatedAction Q false X, -rotatedAction Q false X) := by
  apply Prod.ext
  · rfl
  · change descentPhase • (X * Q - Q * X) = -(descentPhase • (Q * X - X * Q))
    rw [← smul_neg, neg_sub]

theorem pairedDescent_odd (Q X : R) :
    (pairedDescent Q).q (X, -X) = (rotatedAction Q true X, rotatedAction Q true X) := by
  apply Prod.ext
  · change descentPhase • (Q * X - -X * Q) = descentPhase • (Q * X + X * Q)
    rw [neg_mul, sub_neg_eq_add]
  · change descentPhase • (X * Q - Q * -X) = descentPhase • (Q * X + X * Q)
    rw [mul_neg, sub_neg_eq_add, add_comm]

theorem pairedTranslation_odd (Q P X : R) :
    letI := pairedDescent Q
    (pairedTranslation Q P).d (X, -X) = (translationAction P X, -translationAction P X) := by
  letI := pairedDescent Q
  exact Prod.ext rfl (map_neg (translationAction P) X)

#print axioms XuGap.translationAction_product
#print axioms XuGap.rotatedAction_product
#print axioms XuGap.pairedDescent_even
#print axioms XuGap.pairedDescent_odd
#print axioms XuGap.pairedTranslation_odd

end XuGap

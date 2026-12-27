import XuGap.FirstDescent

/-!
# Primitive for all ordered pairs, Xu §4

The physical special curl identity uses the same dotted charge as
descent. The two minus entries use an antisymmetrized primitive.
-/
noncomputable section
namespace XuGap
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  {D : Submodule ℂ H} {S : Superalgebra D} (F : FZ S)

/-- B is the primitive B_* of the special curl in §4. -/
def FZ.b (B : Module.End ℂ D) (i j k l : Fin 2) : Module.End ℂ D :=
  if j = 1 then
    if l = 1 then (1 / 2 : ℂ) • (F.mixedPrimitive i k 1 - F.mixedPrimitive k i 1)
    else F.mixedPrimitive i k 0
  else
    if l = 1 then -F.mixedPrimitive k i 0
    else if i = k then 0 else if i = 1 then B else -B

theorem FZ.b_skew (B : Module.End ℂ D) (i j k l : Fin 2) :
    F.b B i j k l = -F.b B k l i j := by
  have hj : j = 0 ∨ j = 1 := by omega
  have hl : l = 0 ∨ l = 1 := by omega
  rcases hj with rfl | rfl <;> rcases hl with rfl | rfl
  · have hi : i = 0 ∨ i = 1 := by omega
    have hk : k = 0 ∨ k = 1 := by omega
    rcases hi with rfl | rfl <;> rcases hk with rfl | rfl <;> simp [FZ.b]
  · simp [FZ.b]
  · simp [FZ.b]
  · simp only [FZ.b, if_true]
    module

theorem FZ.second_descent (B : Module.End ℂ D) (hB : F.curl = S.dotted 1 false B)
    (i j k l : Fin 2) :
    S.deriv i j (F.a k l) - S.deriv k l (F.a i j) =
      S.dotted 1 false (F.b B i j k l) := by
  have hj : j = 0 ∨ j = 1 := by omega
  have hl : l = 0 ∨ l = 1 := by omega
  rcases hj with rfl | rfl <;> rcases hl with rfl | rfl
  · by_cases e : i = k
    · subst k
      simp [FZ.b]
    by_cases hi : i = 1
    · have hk : k = 0 := by omega
      subst i
      subst k
      simpa [FZ.b, FZ.curl] using hB
    · have hk : k = 1 := by omega
      have hi' : i = 0 := by omega
      subst i
      subst k
      simp [FZ.b, ← hB, FZ.curl]
  · simp [FZ.b, ← F.mixed_curl]
  · simpa [FZ.b] using F.mixed_curl i k 0
  · simpa [FZ.b] using F.minus_curl i k

/-- One specialization works for any common test, all four directions
and both positions of the minus index. -/
theorem FZ.descent (B : Module.End ℂ D) (hB : F.curl = S.dotted 1 false B) :
    S.dotted 1 false F.scalar = 0 ∧
    (∀ i j, S.dotted 1 true (F.a i j) = S.deriv i j F.scalar) ∧
    (∀ i j k l, S.deriv i j (F.a k l) - S.deriv k l (F.a i j) =
      S.dotted 1 false (F.b B i j k l)) ∧
    (∀ i j k l, F.b B i j k l = -F.b B k l i j) :=
  ⟨F.dotted_scalar 1, F.first_descent, F.second_descent B hB, F.b_skew B⟩

#print axioms XuGap.FZ.b_skew
#print axioms XuGap.FZ.second_descent
#print axioms XuGap.FZ.descent

end XuGap

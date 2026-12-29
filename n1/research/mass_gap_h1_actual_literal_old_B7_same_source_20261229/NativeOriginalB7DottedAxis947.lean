import XuGap.TensorAxes

noncomputable section
open scoped ComplexConjugate
namespace XuGap.NativeOriginalB7DottedAxis947

/-- Attach only the dotted pure power. The undotted slot coordinates
are arbitrary, so this separates the two actual finite spin factors. -/
def attachDotted (m n : ℕ) (d : WeylPair) : BiSpin m 0 →ₗ[ℂ] BiSpin m n where
  toFun x i := x (i.1,0) * spinPower n d i.2
  map_add' x y := by ext i; simp [add_mul]
  map_smul' c x := by ext i; simp; ring

theorem attachDotted_power (m n : ℕ) (u z d : WeylPair) :
    attachDotted m n d (spinPairPower m 0 u z) = spinPairPower m n u d := by
  ext i
  simp [attachDotted,spinPairPower,spinPower]

theorem attachDotted_Cartan (m n : ℕ) (d : WeylPair) (x : BiSpin m 0) :
    slotCartan m n (attachDotted m n d x) =
      attachDotted m n d (slotCartan m 0 x) := by
  ext i
  simp [slotCartan,attachDotted,mul_assoc]

variable {V : Type} [AddCommGroup V] [Module ℂ V] (B₀ : TensorBasis V)
    (e : V ≃ₗ[ℂ] V) (U : WeylPair →ₗ[ℂ] WeylPair)

/-- The original compact (I,U) action acts on precisely the dotted
factor in the original common tensor table. Its polynomial pure-power
read determines the entire block, including arbitrary undotted weights. -/
theorem actualDotted_attach
    (hPure : ∀ k u d,e (B₀.inject k
      (spinPairPower (B₀.L.undotted k) (B₀.L.dotted k) u d)) =
      B₀.inject k (spinPairPower (B₀.L.undotted k) (B₀.L.dotted k) u (U d)))
    (k : B₀.L.copy) (d : WeylPair)
    (x : BiSpin (B₀.L.undotted k) 0) :
    e (B₀.inject k (attachDotted _ _ d x)) =
      B₀.inject k (attachDotted _ _ (U d) x) := by
  have h : e.toLinearMap.comp ((B₀.inject k).comp (attachDotted _ _ d)) =
      (B₀.inject k).comp (attachDotted _ _ (U d)) := by
    apply spinPair_ext
    intro u z
    simp only [LinearMap.comp_apply,LinearEquiv.coe_coe,attachDotted_power]
    exact hPure k u d
  exact LinearMap.congr_fun h x

/-- The exact old left Cartan axis is invariant under the actual
dotted-only compact frame change, not merely under the diagonal
physical real Lorentz subgroup. This is the same full tensor basis. -/
theorem actualDotted_Cartan_commutes
    (hPure : ∀ k u d,e (B₀.inject k
      (spinPairPower (B₀.L.undotted k) (B₀.L.dotted k) u d)) =
      B₀.inject k (spinPairPower (B₀.L.undotted k) (B₀.L.dotted k) u (U d)))
    (v : V) :
    e (B₀.axis diagonalRate v) = B₀.axis diagonalRate (e v) := by
  have h : e.toLinearMap.comp (B₀.axis diagonalRate) =
      (B₀.axis diagonalRate).comp e.toLinearMap := by
    apply B₀.ext
    intro k x
    suffices he : e.toLinearMap.comp ((B₀.axis diagonalRate).comp (B₀.inject k)) =
        (B₀.axis diagonalRate).comp (e.toLinearMap.comp (B₀.inject k)) from
      LinearMap.congr_fun he x
    apply spinPair_ext
    intro u d
    simp only [LinearMap.comp_apply,LinearEquiv.coe_coe,B₀.axis_read]
    rw [hPure k u d, B₀.axis_read]
    change e (B₀.inject k (slotCartan _ _
      (spinPairPower _ _ u d))) =
      B₀.inject k (slotCartan _ _ (spinPairPower _ _ u (U d)))
    rw [← attachDotted_power _ _ u (spinUnit 0) d,
      ← attachDotted_power _ _ u (spinUnit 0) (U d),
      attachDotted_Cartan,attachDotted_Cartan,
      actualDotted_attach B₀ e U hPure]
  exact LinearMap.congr_fun h v

#print axioms XuGap.NativeOriginalB7DottedAxis947.attachDotted_power
#print axioms XuGap.NativeOriginalB7DottedAxis947.attachDotted_Cartan
#print axioms XuGap.NativeOriginalB7DottedAxis947.actualDotted_attach
#print axioms XuGap.NativeOriginalB7DottedAxis947.actualDotted_Cartan_commutes
end XuGap.NativeOriginalB7DottedAxis947

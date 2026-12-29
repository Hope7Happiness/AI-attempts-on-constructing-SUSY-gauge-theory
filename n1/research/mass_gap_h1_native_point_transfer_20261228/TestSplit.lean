import XuGap.ActualTaggedCommonNormalizedChart

/-! One even representative per class suffices. Detection forces linearity, the complementary projection and the splitting of the identity. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {W X T : Type} [AddCommGroup W] [Module ℂ W] [AddCommGroup X] [Module ℂ X]
    (R : T → Bool → W →ₗ[ℂ] X)
    (detect : ∀ w : W, (∀ f t, R f t w = 0) → w = 0)

include detect in
theorem readings_ext {v w : W} (e : ∀ f p, R f p v = R f p w) : v = w := by
  apply sub_eq_zero.mp
  apply detect
  intro f p
  rw [map_sub,e,sub_self]

include detect in
theorem projection_split {π : Bool → Module.End ℂ W}
    (h : ∀ f p t w, R f t (π p w) = if p = t then R f t w else 0) (w : W) :
    π false w + π true w = w := by
  apply readings_ext R detect
  intro f p
  cases p <;> simp [h]

include detect in
theorem projection_even {π : Bool → Module.End ℂ W}
    (h : ∀ f p t w, R f t (π p w) = if p = t then R f t w else 0) (w : W) :
    π false w = w ↔ ∀ f, R f true w = 0 := by
  constructor
  · intro e f
    simpa only [e,Bool.false_eq_true,if_false] using h f false true w
  intro a
  apply readings_ext R detect
  intro f p
  cases p <;> simp [h,a]

include detect in
theorem projection_exists_unique
    (even : ∀ w : W, ∃ u : W, ∀ f, R f false u = R f false w ∧ R f true u = 0) :
    ∃! π : Bool → Module.End ℂ W, ∀ f p t w, R f t (π p w) = if p = t then R f t w else 0 := by
  choose u hu using even
  let a : Module.End ℂ W := {
    toFun := u
    map_add' := by
      intro x y
      apply readings_ext R detect
      intro f p
      cases p
      · rw [(hu _ _).1,map_add,map_add,(hu _ _).1,(hu _ _).1]
      rw [(hu _ _).2,map_add,(hu _ _).2,(hu _ _).2,add_zero]
    map_smul' := by
      intro c x
      apply readings_ext R detect
      intro f p
      cases p
      · rw [(hu _ _).1,map_smul,map_smul,(hu _ _).1,RingHom.id_apply]
      rw [(hu _ _).2,map_smul,(hu _ _).2,smul_zero] }
  let π : Bool → Module.End ℂ W := fun p => if p then 1 - a else a
  have h : ∀ f p t w, R f t (π p w) = if p = t then R f t w else 0 := by
    intro f p t w
    have h0 : R f false (a w) = R f false w := (hu w f).1
    have h1 : R f true (a w) = 0 := (hu w f).2
    cases p <;> cases t <;> simp [π,h0,h1]
  refine ⟨π,h,?_⟩
  intro b hb
  funext p
  apply LinearMap.ext
  intro w
  exact readings_ext R detect fun f t => (hb f p t w).trans (h f p t w).symm

#print axioms XuGap.NativeSchwartz.readings_ext
#print axioms XuGap.NativeSchwartz.projection_split
#print axioms XuGap.NativeSchwartz.projection_even
#print axioms XuGap.NativeSchwartz.projection_exists_unique
end XuGap.NativeSchwartz

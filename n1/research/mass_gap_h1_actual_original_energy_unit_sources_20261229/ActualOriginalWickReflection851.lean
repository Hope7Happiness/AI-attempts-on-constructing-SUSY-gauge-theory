import XuGap.CoordinateFrame
import XuGap.EuclideanSites
import Mathlib.Analysis.InnerProductSpace.Projection

/-! The primary Operators convention is z=(i x4,xsp), whereas the
formal Euclidean direction is z=(-i w0,wsp). Use one literal
time-coordinate reflection on all central sites and external tests. -/
noncomputable section
open scoped InnerProductSpace ComplexConjugate
namespace XuGap

def actualOriginalWickReflection : Momentum ≃ₗᵢ[ℝ] Momentum :=
  ((ℝ ∙ euclidAxis 0).reflection).trans (LinearIsometryEquiv.neg ℝ)

theorem actualOriginalWickReflection_apply (x:Momentum):
    actualOriginalWickReflection x=x-(2*x 0) • euclidAxis 0 := by
  change -((ℝ ∙ euclidAxis 0).reflection x)=_
  rw [Submodule.reflection_singleton_apply,euclidAxis_inner]
  have hn:‖euclidAxis 0‖=1 := by simp [euclidAxis,EuclideanSpace.norm_single]
  rw [hn]
  rw [neg_sub]
  congr 1
  norm_num
  rw [two_smul ℕ,two_mul,add_smul]

theorem actualOriginalWickReflection_axis (j:Fin 4):
    actualOriginalWickReflection (euclidAxis j)=
      (if j=0 then (-1:ℝ) else 1) • euclidAxis j := by
  rw [actualOriginalWickReflection_apply,euclidAxis_read]
  split <;> rename_i h
  · subst j
    simp [two_smul]
  · simp [h,Ne.symm h]

theorem actualOriginalWickReflection_spatial (x:Momentum) (h:x 0=0):
    actualOriginalWickReflection x=x := by
  simp [actualOriginalWickReflection_apply,h]

theorem actualOriginalWickReflection_invol (x:Momentum):
    actualOriginalWickReflection (actualOriginalWickReflection x)=x := by
  rw [actualOriginalWickReflection_apply,actualOriginalWickReflection_apply]
  have h : (x-(2*x 0) • euclidAxis 0) 0 = -x 0 := by
    simp [euclidAxis_read]
    ring
  rw [h]
  simp only [mul_neg,neg_smul,sub_neg_eq_add,sub_add_cancel]

theorem actualOriginalWickPhase (j:Fin 4):
    ((if j=0 then (-1:ℝ) else 1):ℂ) * (if j=0 then Complex.I else 1) = wickPhase j := by
  by_cases h:j=0 <;> simp [wickPhase,h]

#print axioms XuGap.actualOriginalWickReflection_apply
#print axioms XuGap.actualOriginalWickReflection_axis
#print axioms XuGap.actualOriginalWickReflection_spatial
#print axioms XuGap.actualOriginalWickReflection_invol
#print axioms XuGap.actualOriginalWickPhase
end XuGap

import XuGap.NativeOriginalB7CovariantCoordinates947

noncomputable section
open scoped ComplexConjugate
namespace XuGap
variable {E N : Type} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup N] [NormedSpace ℂ N] [FiniteDimensional ℂ E]

/-- A fixed finite-dimensional system of linear symmetry constraints
admits a projection to its exact kernel whose change is bounded by
the measured constraint vector. This theorem does not supply the
actual physical constraint error; that must come from the original
mode provider and the original exterior/energy reads. -/
theorem nativeConstraintProjection (A : E →ₗ[ℂ] N) :
    ∃ (p : E →ₗ[ℂ] E) (C : ℝ), 0 ≤ C ∧
      (∀ z, A (p z)=0) ∧ (∀ z, A z=0 → p z=z) ∧
      (∀ z, ‖z-p z‖ ≤ C * ‖A z‖) := by
  obtain ⟨L,e⟩ := A.rangeRestrict.exists_rightInverse_of_surjective A.range_rangeRestrict
  letI := LinearMap.finiteDimensional_range A
  let P : E →ₗ[ℂ] E := LinearMap.id - L.comp A.rangeRestrict
  let C : ℝ := ‖L.toContinuousLinearMap‖
  have er (x : LinearMap.range A) : A.rangeRestrict (L x)=x := by
    exact LinearMap.congr_fun e x
  have er' (z : E) : A (L (A.rangeRestrict z))=A z :=
    congrArg Subtype.val (er (A.rangeRestrict z))
  refine ⟨P,C,norm_nonneg L.toContinuousLinearMap,?_,?_,?_⟩
  · intro z
    change A (z - L (A.rangeRestrict z)) = 0
    rw [map_sub,er',sub_self]
  · intro z hz
    have hz' : A.rangeRestrict z = 0 := Subtype.ext hz
    change z-L (A.rangeRestrict z)=z
    rw [hz',map_zero,sub_zero]
  · intro z
    change ‖z-(z-L (A.rangeRestrict z))‖ ≤ C*‖A z‖
    rw [sub_sub_cancel]
    exact L.toContinuousLinearMap.le_opNorm (A.rangeRestrict z)

#print axioms XuGap.nativeConstraintProjection
end XuGap

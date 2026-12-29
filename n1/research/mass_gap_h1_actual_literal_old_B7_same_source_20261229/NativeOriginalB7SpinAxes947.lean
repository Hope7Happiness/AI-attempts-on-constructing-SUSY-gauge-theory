import XuGap.SpinRotation
import XuGap.DottedColumns
import XuGap.WeylCircles
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
theorem nativeOriginal_spinAxes_partner (u : WeylPair) :
    spinAxes u 1 = spinPartner u := by
  ext i
  fin_cases i <;> simp [spinAxes,oppositeColumn,spinPartner]

theorem nativeOriginal_spinMap_ext (A D : Module.End ℂ WeylPair)
    (h : ∀ i, A (spinUnit i) = D (spinUnit i)) : A = D := by
  apply LinearMap.ext
  intro x
  rw [← spinUnit_expansion x]
  simp only [map_add,map_smul,h]

#print axioms XuGap.nativeOriginal_spinAxes_partner
#print axioms XuGap.nativeOriginal_spinMap_ext
end XuGap

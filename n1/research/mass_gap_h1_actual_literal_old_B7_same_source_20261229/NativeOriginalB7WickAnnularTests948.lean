import XuGap.NativeOriginalB7WickFluxCoefficient948
import D4Bridge.AnnularCartan

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped BigOperators ComplexConjugate SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7WickCartan947
set_option maxHeartbeats 1700000
set_option synthInstance.maxHeartbeats 250000

def nativeCartesianMomentShape (ρ l : Fin 4) : AnnularShape :=
  ⟨realCoordinate ρ * shapePartial (euclidAxis l) annularCut,
    shape_annulus_mul _ (shape_cutoff_deriv _)⟩

theorem nativeWickXGrad (i j k l : Fin 2) :
    annularX i j (annularF k l) =
      ∑ ρ : Fin 4, ∑ μ : Fin 4,
        (wickX (i,j) ρ * wickA (k,l) μ) • nativeCartesianMomentShape ρ μ := by
  apply Subtype.ext
  apply Subtype.ext
  funext x
  fin_cases i <;> fin_cases j <;> fin_cases k <;> fin_cases l <;>
    simp [annularX,annularF,nativeCartesianMomentShape,wickX,wickA,wickPartial,wickCoordinate,
      pauliEntry,wickPhase,Fin.sum_univ_four,Complex.inv_I,smul_smul,smul_eq_mul,
      Submodule.coe_sum,Submodule.coe_smul,Subalgebra.coe_smul,
      Subalgebra.coe_mul,Subalgebra.coe_add,Subalgebra.coe_sub,Pi.add_apply,Pi.sub_apply,
      Pi.smul_apply,Pi.mul_apply] <;> ring

theorem nativeAnnularXi1 (i : Fin 2) (h : AnnularShape) :
    annularCartan.ξ₁ i h = leftEigen i • annularX i 0 h := by
  fin_cases i <;> simp [RotationTests.ξ₁,annularCartan,cartanPath,spinUnit,Pi.single_apply,
    leftEigen,entryWeight]

theorem nativeAnnularXi2 (i : Fin 2) (h : AnnularShape) :
    annularCartan.ξ₂ i h = leftEigen i • annularX i 1 h := by
  fin_cases i <;> simp [RotationTests.ξ₂,annularCartan,cartanPath,spinUnit,Pi.single_apply,
    leftEigen,entryWeight]

#print axioms XuGap.NativeSchwartz.nativeWickXGrad
#print axioms XuGap.NativeSchwartz.nativeAnnularXi1
#print axioms XuGap.NativeSchwartz.nativeAnnularXi2
end XuGap.NativeSchwartz

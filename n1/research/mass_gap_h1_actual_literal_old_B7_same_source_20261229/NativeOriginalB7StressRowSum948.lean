import XuGap.NativeOriginalB7WickAnnularTests948
import D4Bridge.PhysicalRotationFlux

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped BigOperators ComplexConjugate SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7WickCartan947
set_option maxHeartbeats 2500000
set_option synthInstance.maxHeartbeats 250000
variable {V W : Type} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W]
variable (φ : AnnularShape →ₗ[ℂ] V →ₗ[ℂ] W)
  (U : SpinStress V)

/-- The literal original eight stress entries in each row, with their
actual symmetric stress, are the spin epsilon contraction. -/
def nativeStressRowSum : W :=
  ∑ a : SpinSlot, ∑ b : SpinSlot, ∑ c : SpinSlot,
    (contractedMetric a b * leftEigen c.1) •
      φ (annularX c.1 c.2 (annularF a.1 a.2)) (U c b)

theorem nativeStressRowSum_eq (sym : ∀ x y, U x y=U y x) :
    spinStressFlux annularCartan φ U = nativeStressRowSum φ U := by
  unfold spinStressFlux stressRow nativeStressRowSum
  simp only [nativeAnnularXi1,nativeAnnularXi2]
  simp only [annularCartan, map_smul,
    LinearMap.smul_apply,contractedMetric,leftEigen,entryWeight,
    Fintype.sum_prod_type,Fin.sum_univ_two,spinEps]
  simp [show (0:Fin 2)≠1 by decide,show (1:Fin 2)≠0 by decide]
  simp_rw [sym (0:SpinSlot) (0,1),sym (1,0) (0,1),sym (0:SpinSlot) (1:SpinSlot),sym (1,0) (1:SpinSlot)]
  module

#print axioms XuGap.NativeSchwartz.nativeStressRowSum_eq
end XuGap.NativeSchwartz

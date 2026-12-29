import XuGap.NativeOriginalB7CartesianFlux948
import XuGap.NativeOriginalB7MeasuredReference948

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped BigOperators ComplexConjugate SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7WickCartan947 NativeOriginalB7PhysicalAnnulus947
set_option maxHeartbeats 4000000
set_option synthInstance.maxHeartbeats 250000
variable {V W : Type} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W]

/-- True real left rotation moment G=(−x3,−x2,x1,x0)/2
on the literal formal-Wick Cartesian stress read. -/
def nativeMeasuredMomentG (φ : AnnularShape →ₗ[ℂ] V →ₗ[ℂ] W)
    (U : SpinStress V) : W := (1/2:ℂ) • ∑ l : Fin 4,
      (φ (nativeCartesianMomentShape 0 l) (wickCartesianStress U 3 l) -
       φ (nativeCartesianMomentShape 3 l) (wickCartesianStress U 0 l) +
       φ (nativeCartesianMomentShape 1 l) (wickCartesianStress U 2 l) -
       φ (nativeCartesianMomentShape 2 l) (wickCartesianStress U 1 l))

theorem nativeMeasuredStress_spinFlux (φ : AnnularShape →ₗ[ℂ] V →ₗ[ℂ] W)
    (U : SpinStress V) (sym : ∀ x y, U x y=U y x) :
    spinStressFlux annularCartan φ U = (2*Complex.I:ℂ) • nativeMeasuredMomentG φ U := by
  rw [nativeStressRowSum_eq φ U sym, nativeStressRowSum_cartesian]
  simp_rw [wickStressFluxCoeff_read,wickVelocity_read]
  unfold nativeMeasuredMomentG
  rw [smul_smul,Finset.smul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro l _
  simp [Fin.sum_univ_four]
  fin_cases l <;> simp [smul_smul,smul_add,smul_sub] <;> module

#print axioms XuGap.NativeSchwartz.nativeMeasuredStress_spinFlux
end XuGap.NativeSchwartz

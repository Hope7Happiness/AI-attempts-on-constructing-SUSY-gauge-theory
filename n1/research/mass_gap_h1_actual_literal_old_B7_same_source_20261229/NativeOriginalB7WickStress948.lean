import XuGap.NativeOriginalB7WickFluxCoefficient948
import XuGap.StressEntry
import D4Bridge.WickSlots

noncomputable section
open scoped BigOperators ComplexConjugate
namespace XuGap.NativeOriginalB7WickCartan947
set_option maxHeartbeats 4500000
set_option synthInstance.maxHeartbeats 200000
open NativeSchwartz
variable {V : Type} [AddCommGroup V] [Module ℂ V]

/-- Actual standard lower stress read continued to the formal
Euclidean axes, x0=-x4(primary), spatial coordinates unchanged. -/
def wickCartesianStress (U : SpinStress V) (μ ν : Fin 4) : V :=
  (wickPhase μ * wickPhase ν) • readTwo U μ ν

theorem wickCartesianStress_fromUpper (U : SpinStress V) (μ ν : Fin 4) :
    wickCartesianStress U μ ν =
      (wickPhase μ * wickPhase ν * (hookSign μ * hookSign ν:ℝ)) • upperStress U μ ν := by
  fin_cases μ <;> fin_cases ν <;>
    simp [wickCartesianStress,upperStress,wickPhase,hookSign,smul_smul]

private theorem wickA_phase (a : SpinSlot) (μ : Fin 4) :
    wickA a μ * wickPhase μ = pauliSlot a μ := by
  rcases a with ⟨i,j⟩
  fin_cases i <;> fin_cases j <;> fin_cases μ <;>
    simp [wickA,wickPhase,pauliEntry,pauliSlot,Complex.inv_I,Complex.I_mul_I]

private theorem pauliEntry_sum (v : Fin 4 → V) (a : SpinSlot) :
    pauliEntry v a.1 a.2 = ∑ μ, pauliSlot a μ • v μ := by
  rcases a with ⟨i,j⟩
  fin_cases i <;> fin_cases j <;>
    simp [pauliEntry,pauliSlot,Fin.sum_univ_four] <;> module

private theorem readTwo_right (U : SpinStress V) (μ : Fin 4) (b : SpinSlot) :
    pauliEntry (fun ν => readTwo U μ ν) b.1 b.2 = pauliRead μ (fun x => U x b) := by
  let F : (Fin 4 → V) →ₗ[ℂ] V := {
    toFun := fun v => ∑ ν, pauliSlot b ν • v ν
    map_add' := by
      intros
      simp [smul_add,Finset.sum_add_distrib]
    map_smul' := by
      intro r v
      simp only [Pi.smul_apply,smul_smul,RingHom.id_apply,Finset.smul_sum]
      simp_rw [mul_comm r] }
  let p : SpinSlot → Fin 4 → V := fun x ν => pauliRead ν (U x)
  have hk : (fun ν => readTwo U μ ν) = pauliRead μ p := by
    funext ν
    exact (pauliRead_map (LinearMap.proj ν) μ p).symm
  rw [pauliEntry_sum]
  change F (fun ν => readTwo U μ ν) = _
  rw [hk]
  change F (pauliRead μ p) = _
  rw [pauliRead_map]
  congr 1
  funext x
  change (∑ ν, pauliSlot b ν • pauliRead ν (U x)) = U x b
  rw [←pauliEntry_sum,spin_entry_read]

/-- No missing transpose or chirality change in this exact
inverse standard lower Pauli read. -/
theorem wickCartesianStress_restore (U : SpinStress V) (a b : SpinSlot) :
    ∑ μ : Fin 4, ∑ ν : Fin 4, (wickA a μ * wickA b ν) • wickCartesianStress U μ ν =
      U a b := by
  calc
    _ = ∑ μ : Fin 4, ∑ ν : Fin 4,
          (pauliSlot a μ * pauliSlot b ν) • readTwo U μ ν := by
      apply Finset.sum_congr rfl
      intro μ _
      apply Finset.sum_congr rfl
      intro ν _
      simp only [wickCartesianStress,smul_smul]
      rw [mul_mul_mul_comm,wickA_phase,wickA_phase]
    _ = ∑ μ : Fin 4, pauliSlot a μ • (∑ ν : Fin 4, pauliSlot b ν • readTwo U μ ν) := by
      simp_rw [Finset.smul_sum,smul_smul]
    _ = U a b := by
      simp_rw [←pauliEntry_sum,readTwo_right]
      exact spin_entry_read (fun x => U x b) a.1 a.2

#print axioms XuGap.NativeOriginalB7WickCartan947.wickCartesianStress_fromUpper
#print axioms XuGap.NativeOriginalB7WickCartan947.wickCartesianStress_restore
end XuGap.NativeOriginalB7WickCartan947

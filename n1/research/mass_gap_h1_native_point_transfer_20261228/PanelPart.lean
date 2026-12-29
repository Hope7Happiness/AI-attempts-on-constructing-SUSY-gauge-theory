import D4Bridge.DetectorRange
import D4Bridge.PrescribedExtension

/-! A single finite part commutes with all combinations of a finite list of measurements. The combinations vanishing on a chosen subspace form the obstruction space. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {S : Type} [Fintype S]
theorem part_combination (c : FinitePart) (a : ℝ → S → ℂ) (f : (S → ℂ) →ₗ[ℂ] ℂ) :
    c.value (fun t => f (a t)) = f (fun i => c.value (fun t => a t i)) := by
  have decomp (x : S → ℂ) : f x = ∑ i : S, x i * f (Pi.single i 1) := by
    have h : x = ∑ i : S, x i • (Pi.single i 1 : S → ℂ) := by
      ext k
      simp [Finset.sum_apply,Pi.single_apply]
    conv => lhs; rw [h]
    simp only [map_sum,map_smul,smul_eq_mul]
  have aeq : (fun t => f (a t)) =
      ∑ i : S, f (Pi.single i 1) • (fun t => a t i) := by
    funext t
    rw [decomp]
    simp only [Finset.sum_apply,Pi.smul_apply,smul_eq_mul,mul_comm]
  rw [aeq,decomp]
  simp only [map_sum,map_smul,smul_eq_mul,mul_comm]

def obstructionSpace (Q : Submodule ℂ (S → ℂ)) (a : ℝ → S → ℂ) :
    Submodule ℂ (ℝ → ℂ) :=
  (Q.dualAnnihilator).map (LinearMap.pi fun t => (Module.Dual.eval ℂ (S → ℂ)) (a t))

theorem obstruction_iff (Q : Submodule ℂ (S → ℂ)) (a : ℝ → S → ℂ) (c : FinitePart) :
    (fun i => c.value (fun t => a t i)) ∈ Q ↔
    ∀ f ∈ obstructionSpace Q a, c.value f = 0 := by
  rw [subspace_test]
  constructor
  · rintro h _ ⟨f,hf,rfl⟩
    exact (part_combination c a f).trans (h f ((Submodule.mem_dualAnnihilator f).mp hf))
  · intro h f hf
    rw [← part_combination]
    exact h _ ⟨f,(Submodule.mem_dualAnnihilator f).mpr hf,rfl⟩

#print axioms XuGap.NativeSchwartz.part_combination
#print axioms XuGap.NativeSchwartz.obstructionSpace
#print axioms XuGap.NativeSchwartz.obstruction_iff
end XuGap.NativeSchwartz

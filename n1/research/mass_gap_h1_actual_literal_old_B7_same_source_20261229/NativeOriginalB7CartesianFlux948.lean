import XuGap.NativeOriginalB7StressRowSum948
import XuGap.NativeOriginalB7WickStress948

noncomputable section
open scoped BigOperators ComplexConjugate
namespace XuGap.NativeSchwartz
open NativeOriginalB7WickCartan947
set_option maxHeartbeats 5000000
set_option synthInstance.maxHeartbeats 250000
variable {V W : Type} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W]

omit [Module ℂ W] in
private theorem swapOne {α β : Type} [Fintype α] [Fintype β]
    (f : α → β → W) : (∑ a, ∑ b, f a b) = ∑ b, ∑ a, f a b :=
  Finset.sum_comm

omit [Module ℂ W] in
private theorem swapDouble {α β γ : Type} [Fintype α] [Fintype β]
    [Fintype γ] (f : α → β → γ → W) :
    (∑ a, ∑ b, ∑ c, f a b c) = ∑ c, ∑ a, ∑ b, f a b c := by
  simp_rw [swapOne (fun b c => f _ b c)]
  exact Finset.sum_comm

omit [Module ℂ W] in
private theorem swapTriple {α β γ δ : Type} [Fintype α] [Fintype β]
    [Fintype γ] [Fintype δ] (f : α → β → γ → δ → W) :
    (∑ a, ∑ b, ∑ c, ∑ d, f a b c d) = ∑ d, ∑ a, ∑ b, ∑ c, f a b c d := by
  simp_rw [swapOne (fun c d => f _ _ c d)]
  simp_rw [swapOne (fun b d => ∑ c, f _ b c d)]
  exact Finset.sum_comm

theorem nativeStressRowSum_cartesian (φ : AnnularShape →ₗ[ℂ] V →ₗ[ℂ] W)
    (U : SpinStress V) :
    nativeStressRowSum φ U = ∑ ρ : Fin 4, ∑ l : Fin 4, ∑ μ : Fin 4, ∑ ν : Fin 4,
      wickStressFluxCoeff μ ν ρ l • φ (nativeCartesianMomentShape ρ l) (wickCartesianStress U μ ν) := by
  unfold nativeStressRowSum
  simp_rw [nativeWickXGrad, ← wickCartesianStress_restore U, map_sum,
    LinearMap.sum_apply, map_smul, LinearMap.smul_apply, Finset.smul_sum, smul_smul]
  calc
    _ = ∑ μ : Fin 4, ∑ ν : Fin 4, ∑ ρ : Fin 4, ∑ l : Fin 4,
          wickStressFluxCoeff μ ν ρ l • φ (nativeCartesianMomentShape ρ l) (wickCartesianStress U μ ν) := by
      rw [swapTriple]
      apply Finset.sum_congr rfl
      intro μ _
      rw [swapTriple]
      apply Finset.sum_congr rfl
      intro ν _
      rw [swapTriple]
      apply Finset.sum_congr rfl
      intro ρ _
      rw [swapTriple]
      apply Finset.sum_congr rfl
      intro l _
      unfold wickStressFluxCoeff
      simp_rw [Finset.sum_smul]
      apply Finset.sum_congr rfl
      intro a _
      apply Finset.sum_congr rfl
      intro b _
      apply Finset.sum_congr rfl
      intro c _
      congr 1
      cases a
      cases c
      ring
    _ = _ := by
      rw [swapTriple]
      calc
        _ = ∑ l : Fin 4, ∑ ρ : Fin 4, ∑ μ : Fin 4, ∑ ν : Fin 4,
              wickStressFluxCoeff μ ν ρ l • φ (nativeCartesianMomentShape ρ l) (wickCartesianStress U μ ν) := by
          apply Finset.sum_congr rfl
          intro l _
          exact swapDouble _
        _ = _ := Finset.sum_comm

#print axioms XuGap.NativeSchwartz.nativeStressRowSum_cartesian
end XuGap.NativeSchwartz

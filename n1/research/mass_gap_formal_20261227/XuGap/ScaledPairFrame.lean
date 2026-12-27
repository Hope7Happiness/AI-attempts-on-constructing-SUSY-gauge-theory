import XuGap.FarEndpoint

/-!
# Bounds from one family of smeared pairs

The equalities of scaled reads are deduced by uniqueness of limits.
The displayed limits in ScaledPairFrame concern products of the
individual rescaled fields in their original order.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

variable {P : ℝ → H →L[ℂ] H} {Ω : H}
    {S : ℝ} {A B : ℝ → ℝ → H →L[ℂ] H}

variable [CompleteSpace H] {χ : CompactTransfer} {v : Momentum}
    {R : ℝ} {w : ℂ} {Q : ℝ → H →L[ℂ] H}
    {M : ℝ → ℝ → ℝ → H →L[ℂ] H}
    {W Y Z : ℝ → ℝ → H →L[ℂ] H}
    {O V : Type} [Ring O] [Algebra ℂ O] [NormedAddCommGroup V] [NormedSpace ℝ V]

structure ScaledPairFrame (O V : Type) [Ring O] [Algebra ℂ O]
    [NormedAddCommGroup V] [NormedSpace ℝ V] (P : ℝ → H →L[ℂ] H) (Ω : H)
    (S : ℝ) (χ : CompactTransfer) (v : Momentum) (w : ℂ)
    (Q : ℝ → H →L[ℂ] H) (M : ℝ → ℝ → ℝ → H →L[ℂ] H)
    (W : ℝ → ℝ → H →L[ℂ] H) where
  p : ℝ → (H →L[ℂ] H) →L[ℂ] (H →L[ℂ] H)
  motion : ∀ E : ℝ, 0 < E → E ≤ 1 → ∀ s : ℝ, 0 < s → s ≤ S →
    MotionLimit O V w (p E) (bandAct (Q E) false) (log E⁻¹)
  move : ∀ E he hu s hs ht, (motion E he hu s hs ht).M = M E s
  far : ∀ E he hu s hs ht, (motion E he hu s hs ht).W = W E s
  even : ℝ → ℝ → Momentum → H →L[ℂ] H
  odd : ℝ → Momentum → H →L[ℂ] H
  k : ℝ
  l : ℝ
  fixed : ∀ t, 0 < t → EvenShellFamily (fun e => P (e / exp t)) Ω 2 k v (even t)
  terminal : ∀ E, 0 < E → E ≤ 1 → OddBoost 1 (3/2) l (odd E)
  inside : ∀ E he hu s hs ht, ∀ t ∈ Set.Ioc 0 (log E⁻¹),
    Tendsto (fun n => ((motion E he hu s hs ht).A n).scaledM t) atTop
      (𝓝 (shellRead χ.test (s*(exp t*E)) (even t (exp t*E))))
  endpt : ∀ E he hu s hs ht,
    Tendsto (fun n => ((motion E he hu s hs ht).A n).scaledW (log E⁻¹)) atTop
      (𝓝 (shellRead χ.test s (odd E)))

variable (d : ScaledPairFrame O V P Ω S χ v w Q M W)
include d

theorem ScaledPairFrame.radial (p : TransferPatch χ v R) :
    RadialShell P Ω S M := by
  apply radial_shell_estimate p d.fixed
  · intro E he hu s hs ht
    rw [← d.move E he hu s hs ht]
    exact (d.motion E he hu s hs ht).exactPart.integrable (log_radius he hu)
  intro E he hu s hs ht t h
  rw [← d.move E he hu s hs ht]
  exact (d.motion E he hu s hs ht).match_exact h (d.inside E he hu s hs ht t h)

theorem ScaledPairFrame.endpoint (p : TransferPatch χ v R)
    (hp : ∀ E, 0 < E → ‖P E‖ ≤ 1) :
    ShellEstimate P Ω S (7/2) (3/2) W := by
  apply far_shell_estimate p hp d.terminal
  intro E he hu s hs ht
  rw [← d.far E he hu s hs ht]
  exact (d.motion E he hu s hs ht).match_far (d.endpt E he hu s hs ht)

theorem ScaledPairFrame.end_bound (p : TransferPatch χ v R) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ E : ℝ, 0 < E → E ≤ 1 → ∀ s : ℝ, 0 < s → s ≤ S →
      ‖W E s‖ ≤ C * E^((9:ℝ)/2) * s^((3:ℝ)/2) := by
  apply far_shell_bound p d.terminal
  intro E he hu s hs ht
  rw [← d.far E he hu s hs ht]
  exact (d.motion E he hu s hs ht).match_far (d.endpt E he hu s hs ht)

#print axioms XuGap.ScaledPairFrame.radial
#print axioms XuGap.ScaledPairFrame.endpoint
#print axioms XuGap.ScaledPairFrame.end_bound

end XuGap

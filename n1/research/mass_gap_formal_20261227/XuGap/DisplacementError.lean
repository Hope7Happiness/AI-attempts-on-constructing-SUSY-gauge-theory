import XuGap.UnitTerms

/-!
# The three contributions to the error before taking the curl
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

def displacementError (Q : ℝ → H →L[ℂ] H)
    (Z : ℝ → ℝ → H →L[ℂ] H) (M : ℝ → ℝ → ℝ → H →L[ℂ] H)
    (Y W : ℝ → ℝ → H →L[ℂ] H) (E s : ℝ) :=
  bandAct (Q E) false (Z E s + radialSum M E s) + Y E s - W E s

variable (d : ScaledPairFrame O V P Ω S χ v w Q M W)
    (u : UnitTerms P Ω S χ v Z Y)
    (p : TransferPatch χ v R)

include d u p in
theorem displacement_estimate
    (hp : ∀ E, 0 < E → ‖P E‖ ≤ 1)
    (hq : ∀ E : ℝ, 0 < E → E ≤ 1 →
      ‖Q E‖ ≤ 2*√E ∧ Q E Ω = 0 ∧ Commute (P E) (Q E)) :
    ShellEstimate P Ω S (7/2) (1/2) (displacementError Q Z M Y W) := by
  have h := ((u.primitive p).add ((d.radial p).integrate hp)).variation Q false hq
  rw [show (3:ℝ)+1/2 = 7/2 by norm_num] at h
  have hy := (u.point_derivative p).weaken (c := 7/2) (d := 1/2) le_rfl (by norm_num)
  have hw := (d.endpoint p hp).weaken (c := 7/2) (d := 1/2) le_rfl (by norm_num)
  exact (h.add hy).sub hw

include d u p in
theorem displacement_remainder
    (hp : ∀ E, 0 < E → ‖P E‖ ≤ 1)
    (hq : ∀ E : ℝ, 0 < E → E ≤ 1 →
      ‖Q E‖ ≤ 2*√E ∧ Q E Ω = 0 ∧ Commute (P E) (Q E)) :
    ∃ C : ℝ, 0 ≤ C ∧
      (∀ E : ℝ, 0 < E → E ≤ 1 → ∀ s : ℝ, 0 < s → s ≤ S →
        ‖displacementError Q Z M Y W E s‖ ≤ C * E^((7:ℝ)/2) * √s) ∧
      ∀ s : ℝ, 0 < s → s ≤ S →
        Tendsto (fun E => ‖P E (displacementError Q Z M Y W E s Ω)‖ / E^((7:ℝ)/2))
          (𝓝[>] 0) (𝓝 0) := by
  have h := displacement_estimate d u p hp hq
  obtain ⟨C,hc,hb⟩ := h.bound
  exact ⟨C,hc,by simpa only [Real.sqrt_eq_rpow] using hb,h.strict⟩

#print axioms XuGap.displacement_estimate
#print axioms XuGap.displacement_remainder

end XuGap

import D4Bridge.MatchedRates
import D4Bridge.MovingReadings
import D4Bridge.SmoothEquivalence

/-! Compare actual smooth matrix readings with the local term at the origin. The energy index and the spacetime test index may be sent to infinity independently. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}


def observedError (C : MultipletChart Z F)
    (X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ) (K : ℝ → V) : Prop :=
  ∀ u v, measuredRate (fun t j => X u v t j - C.point (K t) u v)

theorem observed_error_iff (C : MultipletChart Z F) (M : ℝ → ℝ → H →L[ℂ] H)
    (X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ)
    (e : ∀ u v t, matched (X u v t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ)) (K : ℝ → V) :
    observedError C X K ↔ smoothRemainder C M K := by
  unfold observedError smoothRemainder
  exact forall_congr' (fun u => forall_congr' (fun v =>
    rates_iff (fun t => matched_minus (e u v t) (matched_local C (K t) u v))))

#print axioms XuGap.NativeSchwartz.observedError
#print axioms XuGap.NativeSchwartz.observed_error_iff
end XuGap.NativeSchwartz

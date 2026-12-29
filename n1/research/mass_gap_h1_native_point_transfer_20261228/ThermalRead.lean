import D4Bridge.ThermalBudget
import D4Bridge.MeasuredError

/-! Bounded heat-buffered matrix tests on a dense family of exterior states. Only the limiting values are estimated, with no uniform rate in the bump index. -/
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


variable {M : ℝ → ℝ → H →L[ℂ] H} {K : ℝ → V}
variable {X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ} {W : Set H}
def bufferedError (C : MultipletChart Z F) (W : Set H)
    (X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ) (K : ℝ → V) : Prop :=
  ∃ (m : ℕ) (b δ : ℝ), 0 ≤ b ∧ 0 < δ ∧ ∀ᶠ t in atTop, ∀ u ∈ W, ∀ v ∈ W,
    ∃ z : ℂ, Tendsto (fun j => X (J.buffered u) (J.buffered v) t j -
      C.point (K t) (J.buffered u) (J.buffered v)) atTop (𝓝 z) ∧
      ‖z‖ ≤ ‖weightedBuffer J m u‖ * (b * Real.exp (-δ*t)) * ‖weightedBuffer J m v‖

theorem thermal_limit (K : ℝ → V)
    (e : ∀ u v t, matched (X u v t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ))
    {t : ℝ} {f : rapidGraph J × rapidGraph J → ℂ}
    (lim : ∀ x y, Tendsto (graphEntry (C.residual M K t) x y) atTop (𝓝 (f (x,y))))
    (u v : H) :
    Tendsto (fun j => X (J.buffered u) (J.buffered v) t j -
      C.point (K t) (J.buffered u) (J.buffered v)) atTop
        (𝓝 (f (bufferedGraph J u,bufferedGraph J v))) := by
  obtain ⟨z,hz,hn⟩ := matched_minus (e (J.buffered u) (J.buffered v) t)
    (matched_local C (K t) (J.buffered u) (J.buffered v))
  have h := lim (bufferedGraph J u) (bufferedGraph J v)
  unfold graphEntry at h
  simp only [buffered_zero, MultipletChart.residual, Pi.sub_apply,
    ContinuousLinearMap.sub_apply, inner_sub_right] at h
  rwa [← tendsto_nhds_unique hn h]

#print axioms XuGap.NativeSchwartz.bufferedError
#print axioms XuGap.NativeSchwartz.thermal_limit
end XuGap.NativeSchwartz

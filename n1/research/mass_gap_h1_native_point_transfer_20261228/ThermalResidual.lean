import D4Bridge.ThermalRestore
import D4Bridge.ThermalSurface

/-! Each fixed-separation remainder has a bounded heat matrix. The energy order used to prove this may depend on the separation. -/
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
variable {X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ}
theorem residual_heat (a : AnnularCuts J M) (C : MultipletChart Z F) (K : ℝ → V)
    {t : ℝ} (ht : 0 ≤ t) :
    ∃ P : H →L[ℂ] H, ∀ u v, Tendsto (fun n : ℕ =>
      ⟪J.buffer u,C.residual M K t n (J.buffer v)⟫_ℂ) atTop (𝓝 ⟪u,P v⟫_ℂ) := by
  obtain ⟨_,_,h⟩ := a.bounds t ht
  obtain ⟨hg,he⟩ := h t ⟨ht,le_rfl⟩
  obtain ⟨G,hG⟩ := heat_growth hg he
  obtain ⟨_,_,hh⟩ := C.label_growth (K t)
  obtain ⟨L,hL⟩ := heat_growth (C.full_coherent (K t)) hh
  refine ⟨G-L,fun u v => ?_⟩
  simpa only [MultipletChart.residual, Pi.sub_apply, ContinuousLinearMap.sub_apply,
    inner_sub_right] using (hG u v).sub (hL u v)

theorem thermal_match (C : MultipletChart Z F) (K : ℝ → V)
    (e : ∀ u v t, matched (X u v t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ))
    (t : ℝ) (u v : H) :
    matched (fun j => X (J.buffered u) (J.buffered v) t j -
      C.point (K t) (J.buffered u) (J.buffered v))
      (fun n => ⟪J.buffer u,C.residual M K t n (J.buffer v)⟫_ℂ) := by
  have h := matched_minus (e (J.buffered u) (J.buffered v) t)
    (matched_local C (K t) (J.buffered u) (J.buffered v))
  simpa only [MultipletChart.residual, Pi.sub_apply, ContinuousLinearMap.sub_apply,
    inner_sub_right] using h

theorem measured_match {g h : ℕ → ℂ} (m : matched g h) (z : ℂ) :
    Tendsto g atTop (𝓝 z) ↔ Tendsto h atTop (𝓝 z) := by
  obtain ⟨w,hw,hw'⟩ := m
  constructor
  · intro h
    rwa [tendsto_nhds_unique h hw]
  · intro h
    rwa [tendsto_nhds_unique h hw']

#print axioms XuGap.NativeSchwartz.residual_heat
#print axioms XuGap.NativeSchwartz.thermal_match
#print axioms XuGap.NativeSchwartz.measured_match
end XuGap.NativeSchwartz

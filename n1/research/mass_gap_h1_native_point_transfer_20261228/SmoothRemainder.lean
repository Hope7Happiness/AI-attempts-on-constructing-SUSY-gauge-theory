import D4Bridge.GraphUniform

/-! For each fixed pair of smooth vectors only the eventual scalar errors are tested. The final energy threshold may depend on the vectors and the radius. -/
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
def smoothRemainder (C : MultipletChart Z F) (M : ℝ → ℝ → H →L[ℂ] H) (K : ℝ → V) : Prop :=
  ∀ x y : J.resolution.smooth, ∃ b δ : ℝ, 0 < δ ∧ ∀ᶠ t in atTop, ∀ᶠ n : ℕ in atTop,
    ‖⟪(x:H), M n (-t) (y:H)⟫_ℂ - ⟪(x:H), C.full (K t) n (y:H)⟫_ℂ‖ ≤ b * Real.exp (-δ*t)

theorem residual_limit (a : AnnularCuts J M) (C : MultipletChart Z F) (K : ℝ → V)
    (t : ℝ) (ht : 0 ≤ t) :
    ∃ f : rapidGraph J × rapidGraph J → ℂ, Continuous f ∧
      ∀ x y, Tendsto (graphEntry (C.residual M K t) x y) atTop (𝓝 (f (x,y))) := by
  obtain ⟨_,_,h⟩ := a.bounds t ht
  obtain ⟨hg,he⟩ := h t ⟨ht,le_rfl⟩
  obtain ⟨g,hg₁,hg₂⟩ := graph_limit hg he
  obtain ⟨_,_,hh⟩ := C.label_growth (K t)
  obtain ⟨p,hp,hp'⟩ := graph_limit (C.full_coherent (K t)) hh
  refine ⟨g-p,hg₁.sub hp,fun x y => ?_⟩
  refine ((hg₂ x y).sub (hp' x y)).congr' ?_
  filter_upwards with n
  simp only [graphEntry,MultipletChart.residual,Pi.sub_apply,ContinuousLinearMap.sub_apply,
    inner_sub_right]

theorem smooth_uniform (a : AnnularCuts J M) (h : smoothRemainder C M K) :
    CutRemainder C M K := by
  choose! T ht lim using residual_limit a C K
  apply graph_uniform (fun _ t => a.residual t) ht lim
  rintro ⟨x,y⟩
  obtain ⟨b,δ,hd,hb⟩ := h ⟨_,graph_smooth x⟩ ⟨_,graph_smooth y⟩
  refine ⟨b,δ,hd,?_⟩
  filter_upwards [hb,eventually_ge_atTop 0] with t ht' hp
  refine le_of_tendsto (lim t hp x y).norm ?_
  simpa only [graphEntry,MultipletChart.residual,Pi.sub_apply,ContinuousLinearMap.sub_apply,
    inner_sub_right] using ht'

#print axioms XuGap.NativeSchwartz.smoothRemainder
#print axioms XuGap.NativeSchwartz.residual_limit
#print axioms XuGap.NativeSchwartz.smooth_uniform
end XuGap.NativeSchwartz

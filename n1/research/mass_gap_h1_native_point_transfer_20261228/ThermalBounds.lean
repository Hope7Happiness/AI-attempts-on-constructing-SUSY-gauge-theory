import D4Bridge.ThermalRead

/-! Dense buffered comparisons and the cut estimate agree. The constants and energy order can be kept for every positive time on which the comparisons hold. -/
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
theorem cut_of_buffered (hW : Dense W) (a : AnnularCuts J M)
    (e : ∀ u v t, matched (X u v t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ))
    (h : bufferedError C W X K) : CutRemainder C M K := by
  obtain ⟨m,b,δ,hb,hδ,ht⟩ := h
  refine ⟨m,b,δ,hδ,?_⟩
  filter_upwards [ht,eventually_ge_atTop 0] with t h hp
  obtain ⟨f,hc,lim⟩ := residual_limit a C K t hp
  intro n
  apply thermal_budget hW (a.residual hp) hc lim (by positivity) _ (by positivity : 0 < 1+(n:ℝ))
  intro u hu v hv
  obtain ⟨z,hz,he⟩ := h u hu v hv
  rwa [← tendsto_nhds_unique hz (thermal_limit K e lim u v)]

theorem buffered_of_cut (W : Set H) (a : AnnularCuts J M)
    (e : ∀ u v t, matched (X u v t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ))
    (h : CutRemainder C M K) : bufferedError C W X K := by
  obtain ⟨m,b,δ,hd,hb⟩ := h
  refine ⟨m,max b 0,δ,le_max_right _ _,hd,?_⟩
  filter_upwards [hb,eventually_ge_atTop 0] with t ht hp
  obtain ⟨f,_,lim⟩ := residual_limit a C K t hp
  intro u _ v _
  refine ⟨_,thermal_limit K e lim u v,?_⟩
  refine le_of_tendsto (lim (bufferedGraph J u) (bufferedGraph J v)).norm ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have step : ‖J.lower m (C.residual M K t n)‖ ≤ max b 0 * Real.exp (-δ*t) := by
    apply le_trans _ (mul_le_mul_of_nonneg_right (le_max_left b 0) (Real.exp_pos _).le)
    obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
    simpa only [JointSpectrum.dampedCut,Nat.cast_succ,add_comm] using ht j
  rw [graphEntry,graph_lower _ _ m, mul_assoc]
  exact (norm_inner_le_norm _ _).trans
    (mul_le_mul_of_nonneg_left ((J.lower m _).le_of_opNorm_le step _) (norm_nonneg _))

theorem buffered_iff (hW : Dense W) (a : AnnularCuts J M)
    (e : ∀ u v t, matched (X u v t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ)) :
    bufferedError C W X K ↔ CutRemainder C M K :=
  ⟨cut_of_buffered hW a e,buffered_of_cut W a e⟩

#print axioms XuGap.NativeSchwartz.cut_of_buffered
#print axioms XuGap.NativeSchwartz.buffered_of_cut
#print axioms XuGap.NativeSchwartz.buffered_iff
end XuGap.NativeSchwartz

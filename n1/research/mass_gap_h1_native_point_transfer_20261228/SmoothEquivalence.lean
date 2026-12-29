import D4Bridge.GraphLifts
import D4Bridge.SmoothRemainder

/-! The converse uses only the lifted vectors. In particular, no joint cutoff or rate was added to the matrix element statement. -/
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
theorem smooth_of_uniform (h : CutRemainder C M K) : smoothRemainder C M K := by
  obtain ⟨m,b,δ,hd,hb⟩ := h
  intro x y
  obtain ⟨u,hu⟩ := lift_smooth J m x
  obtain ⟨v,hv⟩ := lift_smooth J m y
  refine ⟨‖u‖ * b * ‖v‖,δ,hd,?_⟩
  filter_upwards [hb] with t ht
  filter_upwards [eventually_gt_atTop 0] with n hn
  have step : ‖J.lower m (C.residual M K t n)‖ ≤ b * Real.exp (-δ*t) := by
    obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
    simpa only [JointSpectrum.dampedCut,Nat.cast_succ,add_comm] using ht j
  rw [← inner_sub_right,← hu,← hv,damp_inner]
  change ‖⟪u, J.lower m (C.residual M K t n) v⟫_ℂ‖ ≤ _
  refine (norm_inner_le_norm _ _).trans
    ((mul_le_mul_of_nonneg_left ((J.lower m _).le_of_opNorm_le step v) (norm_nonneg u)).trans ?_)
  exact le_of_eq (by ring)

theorem smooth_iff (a : AnnularCuts J M) :
    smoothRemainder C M K ↔ CutRemainder C M K :=
  ⟨smooth_uniform a,smooth_of_uniform⟩

#print axioms XuGap.NativeSchwartz.smooth_of_uniform
#print axioms XuGap.NativeSchwartz.smooth_iff
end XuGap.NativeSchwartz

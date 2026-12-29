import D4Bridge.SignalLimit
import D4Bridge.SurfaceProbes

/-! Local integrability follows on each compact logarithmic interval from the actual annular bounds and smooth vectors. The exponent may depend on the interval. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable [CompleteSpace H] {M : ℝ → ℝ → H →L[ℂ] H} {f : ℝ → ℂ} {u v : J.resolution.smooth}

theorem annular_signal (h : AnnularCuts J M)
    (e : ∀ t, Tendsto (fun n : ℕ => ⟪(u:H),M n (-t) (v:H)⟫_ℂ) atTop (𝓝 (f t))) :
    f ∈ integrableSignals := by
  intro T hT
  rw [intervalIntegrable_iff_integrableOn_Ioc_of_le hT]
  have ha : AEStronglyMeasurable f (volume.restrict (Ioc 0 T)) := by
    apply aestronglyMeasurable_of_tendsto_ae (atTop : Filter ℕ)
      (f := fun n t => ⟪(u:H),M (n+1:ℕ) (-t) (v:H)⟫_ℂ)
    · intro n
      have hm := (h.cont ((n+1:ℕ):ℝ) (by positivity)).comp continuous_neg
      exact (continuous_const.inner (𝕜 := ℂ) (hm.clm_apply continuous_const)).aestronglyMeasurable
    · exact Eventually.of_forall fun t => (e t).comp (tendsto_add_atTop_nat 1)
  obtain ⟨m,K,Hm⟩ := h.bounds _ hT
  obtain ⟨x,hx⟩ := lift_smooth J (m+2) u
  obtain ⟨y,hy⟩ := lift_smooth J (m+2) v
  let B := K + ∑' i, dampBill K m i
  have hi : IntegrableOn (fun _ => ‖x‖ * (B * ‖y‖)) (Ioc 0 T) volume :=
    integrableOn_const.mpr (Or.inr measure_Ioc_lt_top)
  refine hi.mono' ha ?_
  filter_upwards [ae_restrict_mem measurableSet_Ioc] with t ht
  obtain ⟨he,hg⟩ := Hm t ⟨ht.1.le,ht.2⟩
  obtain ⟨A,_,hr,hA⟩ := hg.realize he
  have eq : f t = ⟪x,A y⟫_ℂ := by
    refine tendsto_nhds_unique (e t) ((J.cut_inner A x y).congr' ?_)
    filter_upwards [eventually_gt_atTop 0] with n hn
    have hp : 0 < (n:ℝ) := by exact_mod_cast hn
    rw [← J.lower_restore A (m+2) hp,hr _ hp,← hx,← hy,damp_inner]
    rfl
  rw [eq]
  exact (norm_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left
    (A.le_of_opNorm_le hA y) (norm_nonneg x))

#print axioms XuGap.NativeSchwartz.annular_signal
end XuGap.NativeSchwartz

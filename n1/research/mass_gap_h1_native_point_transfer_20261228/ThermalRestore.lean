import D4Bridge.ThermalWords
import D4Bridge.ThermalUndo

/-! The heat matrix of a restored polynomial kernel and its inverse on every finite band. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable [CompleteSpace H] {m : ℕ}
variable {D : H →L[ℂ] H} {B : ℝ → H →L[ℂ] H} {b : ℝ}
theorem heat_restore (h : ∀ c, 0 < c → J.restore m D c = B c)
    (u v : H) : Tendsto (fun n : ℕ => ⟪J.buffer u,B n (J.buffer v)⟫_ℂ) atTop
      (𝓝 ⟪u,heatSandwich (weightedBuffer J m) D v⟫_ℂ) := by
  rw [heat_entry]
  refine (J.cut_inner D (weightedBuffer J m u) (weightedBuffer J m v)).congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have hp : 0 < (n:ℝ) := by exact_mod_cast hn
  rw [← J.lower_restore D m hp, h _ hp]
  have r (x : H) : J.damp m (weightedBuffer J m x) = J.buffer x :=
    DFunLike.congr_fun (damp_weighted J m) x
  rw [← r u,← r v,damp_inner]
  rfl

theorem heat_growth (a : CoherentSlice J physicalUnit B) (h : SliceGrowth B m b) :
    ∃ P : H →L[ℂ] H, ∀ u v,
      Tendsto (fun n : ℕ => ⟪J.buffer u,B n (J.buffer v)⟫_ℂ) atTop (𝓝 ⟪u,P v⟫_ℂ) := by
  obtain ⟨D,_,e,_⟩ := h.realize a
  exact ⟨_,heat_restore e⟩

theorem lowered_heat (a : CoherentSlice J physicalUnit B)
    (h : ∀ u v, Tendsto (fun n : ℕ => ⟪J.buffer u,B n (J.buffer v)⟫_ℂ) atTop
      (𝓝 ⟪u,heatSandwich (weightedBuffer J m) D v⟫_ℂ)) (e : ℝ) (he : 0 < e) :
    J.lower m (B e) = compressed (J.cut e) D := by
  ext v
  apply ext_inner_left ℂ
  intro u
  have w := h (heatPreimage J m e u) (heatPreimage J m e v)
  simp only [heat_entry,weighted_cut,heat_cut] at w
  conv_rhs => rw [compressed,ContinuousLinearMap.mul_apply,ContinuousLinearMap.mul_apply,
    ← (J.cut_band e).hermitian]
  refine tendsto_nhds_unique ?_ w
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [tendsto_natCast_atTop_atTop.eventually (eventually_ge_atTop e)] with n hn
  have ha : compressed (J.cut e) (B n) = B e := by
    simpa only [physicalUnit,mul_one] using a he hn
  rw [(J.cut_band e).hermitian,← ha]
  exact (damp_inner J m u (compressed (J.cut e) (B n) (J.damp m v))).symm

#print axioms XuGap.NativeSchwartz.heat_restore
#print axioms XuGap.NativeSchwartz.heat_growth
#print axioms XuGap.NativeSchwartz.lowered_heat
end XuGap.NativeSchwartz

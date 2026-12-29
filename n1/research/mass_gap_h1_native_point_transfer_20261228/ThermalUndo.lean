import D4Bridge.ThermalPowers
import D4Bridge.GraphDifference

/-! Undo the fixed heat time on the same finite energy cut, including the polynomial graph weight in its exact order. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable {A : ℝ → H →L[ℂ] H} {f : rapidGraph J × rapidGraph J → ℂ} {m : ℕ} {b e : ℝ}
theorem damping_injective (J : JointSpectrum H) (m : ℕ) : Function.Injective (J.damp m) := by
  intro u v h
  apply tendsto_nhds_unique (J.cut_tendsto u)
  refine (J.cut_tendsto v).congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have hp : (0:ℝ) < n := by exact_mod_cast hn
  rw [← J.power_cancel m hp,ContinuousLinearMap.mul_apply,ContinuousLinearMap.mul_apply,h]

def heatPreimage (J : JointSpectrum H) (m : ℕ) (e : ℝ) (x : H) :=
  J.read (undoBuffer e) (J.damp m x)

theorem heat_cut (J : JointSpectrum H) (m : ℕ) (e : ℝ) (x : H) :
    J.buffer (heatPreimage J m e x) = J.cut e (J.damp m x) :=
  DFunLike.congr_fun (J.buffer_undo e) (J.damp m x)

theorem weighted_cut (J : JointSpectrum H) (m : ℕ) (e : ℝ) (x : H) :
    weightedBuffer J m (heatPreimage J m e x) = J.cut e x := by
  apply damping_injective J m
  rw [← ContinuousLinearMap.mul_apply,damp_weighted,heat_cut]
  exact DFunLike.congr_fun (J.damp_cut m e).eq.symm x

theorem buffered_eval (a : CoherentSlice J physicalUnit A)
    (hf : ∀ x y, Tendsto (graphEntry A x y) atTop (𝓝 (f (x,y))))
    (m : ℕ) (he : 0 < e) (u v : H) :
    f (bufferedGraph J (heatPreimage J m e u),bufferedGraph J (heatPreimage J m e v)) =
      ⟪u,J.lower m (A e) v⟫_ℂ := by
  apply tendsto_nhds_unique (hf _ _)
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [tendsto_natCast_atTop_atTop.eventually (eventually_ge_atTop e)] with n hn
  have ha : compressed (J.cut e) (A n) = A e := by
    simpa only [physicalUnit,mul_one] using a he hn
  rw [graphEntry, buffered_zero, buffered_zero, heat_cut, heat_cut, (J.cut_band e).hermitian,← ha]
  exact (damp_inner J m u (compressed (J.cut e) (A n) (J.damp m v))).symm

#print axioms XuGap.NativeSchwartz.damping_injective
#print axioms XuGap.NativeSchwartz.heatPreimage
#print axioms XuGap.NativeSchwartz.heat_cut
#print axioms XuGap.NativeSchwartz.weighted_cut
#print axioms XuGap.NativeSchwartz.buffered_eval
end XuGap.NativeSchwartz

import D4Bridge.ThermalPowers
import D4Bridge.MatchedReadings

/-! A fixed positive heat time turns the actual same-index products into a norm-convergent sequence on the Hilbert space. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable [CompleteSpace H] {m : ℕ} {D : H →L[ℂ] H}
    {U : ℕ → CoreField J.resolution.smooth} {B : ℝ → H →L[ℂ] H} {b : ℝ}
def heatSandwich (L D : H →L[ℂ] H) := ContinuousLinearMap.adjoint L * D * L

theorem heat_entry (L D : H →L[ℂ] H) (x y : H) :
    ⟪x,heatSandwich L D y⟫_ℂ = ⟪L x,D (L y)⟫_ℂ := by
  rw [heatSandwich, ContinuousLinearMap.mul_apply, ContinuousLinearMap.mul_apply,
    ContinuousLinearMap.adjoint_inner_right]

theorem heat_kernel (h : ∀ j, SliceGrowth ((U j).corner physicalUnit) m b)
    (e : ∀ c, Tendsto (fun j => (U j).corner physicalUnit c) atTop (𝓝 (B c))) :
    ∃ (S : ℕ → H →L[ℂ] H) (L : H →L[ℂ] H), Tendsto S atTop (𝓝 L) ∧
      (∀ j u v, ⟪u,S j v⟫_ℂ = ⟪J.buffer u,((U j).act (J.buffered v) : H)⟫_ℂ) ∧
      ∀ u v, Tendsto (fun n : ℕ => ⟪J.buffer u,B n (J.buffer v)⟫_ℂ) atTop (𝓝 ⟪u,L v⟫_ℂ) := by
  obtain ⟨W,K,hW,hk,hr⟩ := core_kernels h e
  let k := m+2+1
  let Y := weightedBuffer J k
  have hd (x : H) : J.damp k (Y x) = (J.buffered x:H) :=
    DFunLike.congr_fun (damp_weighted J k) x
  refine ⟨fun j => heatSandwich Y (W j),heatSandwich Y K,?_,?_,?_⟩
  · exact (tendsto_const_nhds.mul hW).mul tendsto_const_nhds
  · intro j u v
    rw [heat_entry]
    exact (core_matrix (hk j) (hd u) (hd v)).symm
  · intro u v
    rw [heat_entry]
    refine (J.cut_inner K (Y u) (Y v)).congr' ?_
    filter_upwards [eventually_gt_atTop 0] with n hn
    have hp : 0 < (n:ℝ) := by exact_mod_cast hn
    rw [← J.lower_restore K k hp,hr _ hp]
    exact (damp_inner J k (Y u) (B n (J.damp k (Y v)))).symm.trans (by rw [hd,hd];rfl)

#print axioms XuGap.NativeSchwartz.heatSandwich
#print axioms XuGap.NativeSchwartz.heat_entry
#print axioms XuGap.NativeSchwartz.heat_kernel
end XuGap.NativeSchwartz

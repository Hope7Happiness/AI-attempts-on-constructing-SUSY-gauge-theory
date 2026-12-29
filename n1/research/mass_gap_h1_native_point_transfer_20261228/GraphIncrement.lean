import D4Bridge.GraphPatch

/-! Band limited increments with one common damping order fit the graph tube simultaneously for every cutoff. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
theorem damp_inner (J : JointSpectrum H) (m : ℕ) (x y : H) :
    ⟪J.damp m x,y⟫_ℂ = ⟪x,J.damp m y⟫_ℂ := by
  have h : (fun p => star (dampSymbol m p)) = dampSymbol m := by
    funext p
    simp [dampSymbol]
  exact (J.starLaw (dampSymbol_bounded m) x y).trans (by rw [h];rfl)

theorem graph_cost (J : JointSpectrum H) (e : ℝ) (he : 0 < e) {k m : ℕ} (h : k ≤ m)
    (u : H) : ‖J.powerCut k e (J.damp m u)‖ ≤ ‖u‖ := by
  obtain ⟨a,rfl⟩ := Nat.exists_eq_add_of_le h
  rw [J.damp_add,ContinuousLinearMap.mul_apply,← ContinuousLinearMap.mul_apply,
    J.power_cancel _ he]
  apply ((J.cut_band e).apply _).trans
  exact ((J.damp a).le_of_opNorm_le (J.damp_cost a) u).trans (by rw [one_mul])

def graphStep (x : rapidGraph J) (m : ℕ) {e : ℝ} (he : 0 < e) (u : H) : rapidGraph J :=
  ⟨fun k => x.val k + (graphRadius m : ℂ) • J.powerCut k e (J.damp m u),by
    intro k
    rw [map_add,map_smul,x.property k,← ContinuousLinearMap.mul_apply (J.damp k),
      J.damp_cancel _ he]
    rfl⟩

theorem step_inside (x : rapidGraph J) (m : ℕ) {e : ℝ} (he : 0 < e) (u : H)
    (hu : ‖u‖ ≤ 1) {k : ℕ} (hk : k ≤ m) :
    ‖(graphStep x m he u).val k - x.val k‖ ≤ graphRadius m := by
  simp only [graphStep,add_sub_cancel_left,norm_smul,Complex.norm_real,
    Real.norm_of_nonneg (graphRadius_pos m).le]
  exact mul_le_of_le_one_right (graphRadius_pos m).le ((graph_cost J e he hk u).trans hu)

#print axioms XuGap.NativeSchwartz.damp_inner
#print axioms XuGap.NativeSchwartz.graph_cost
#print axioms XuGap.NativeSchwartz.graphStep
#print axioms XuGap.NativeSchwartz.step_inside
end XuGap.NativeSchwartz

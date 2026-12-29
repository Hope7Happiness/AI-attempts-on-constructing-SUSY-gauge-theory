import D4Bridge.GraphLimit

/-! Subtracting the four shifted readings recovers a single damped matrix element exactly. Coherence is needed only on the two outer ends. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
theorem graph_difference {A : ℝ → H →L[ℂ] H} (a : CoherentSlice J physicalUnit A)
    (x y : rapidGraph J) (m : ℕ) {e : ℝ} (he : 0 < e) (u v : H) (n : ℕ) (h : e ≤ n) :
    graphEntry A (graphStep x m he u) (graphStep y m he v) n -
      graphEntry A (graphStep x m he u) y n -
      (graphEntry A x (graphStep y m he v) n - graphEntry A x y n) =
    (graphRadius m : ℂ)^2 * ⟪u,J.lower m (A e) v⟫_ℂ := by
  have ha : compressed (J.cut e) (A n) = A e := by
    simpa only [physicalUnit,mul_one] using a he h
  have hh : ⟪J.cut e (J.damp m u),A n (J.cut e (J.damp m v))⟫_ℂ =
      ⟪u,J.lower m (A e) v⟫_ℂ := by
    rw [(J.cut_band e).hermitian,← ha]
    exact damp_inner J m u (compressed (J.cut e) (A n) (J.damp m v))
  simp only [graphEntry,graphStep,JointSpectrum.powerCut,map_add,map_smul,inner_add_left,
    inner_add_right,inner_smul_left,inner_smul_right,Complex.conj_ofReal,hh]
  ring

theorem limit_difference {A : ℝ → H →L[ℂ] H} (a : CoherentSlice J physicalUnit A)
    {f : rapidGraph J × rapidGraph J → ℂ}
    (hf : ∀ x y, Tendsto (graphEntry A x y) atTop (𝓝 (f (x,y))))
    (x y : rapidGraph J) (m : ℕ) {e : ℝ} (he : 0 < e) (u v : H) :
    f (graphStep x m he u,graphStep y m he v) - f (graphStep x m he u,y) -
      (f (x,graphStep y m he v) - f (x,y)) =
    (graphRadius m : ℂ)^2 * ⟪u,J.lower m (A e) v⟫_ℂ := by
  apply tendsto_nhds_unique (((hf _ _).sub (hf _ _)).sub ((hf _ _).sub (hf _ _)))
  exact tendsto_const_nhds.congr' ((tendsto_natCast_atTop_atTop.eventually
    (eventually_ge_atTop e)).mono fun n hn => (graph_difference a x y m he u v n hn).symm)

#print axioms XuGap.NativeSchwartz.graph_difference
#print axioms XuGap.NativeSchwartz.limit_difference
end XuGap.NativeSchwartz

import D4Bridge.CornerWithWeights

/-! Remove the two energy cutoffs successively. The first limit uses the domain adjoint of the actual product, not strong convergence of an unbounded field. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable [CompleteSpace H] {m : ℕ} {D : H →L[ℂ] H} {A : CoreField J.resolution.smooth}
    {x y : J.resolution.smooth} {u v : H}
theorem core_matrix (hr : ∀ c, 0 < c → J.restore m D c = A.corner physicalUnit c)
    (hu : J.damp m u = (x:H)) (hv : J.damp m v = (y:H)) :
    ⟪(x:H),(A.act y : H)⟫_ℂ = ⟪u,D v⟫_ℂ := by
  have a : ∀ e : ℝ, 0 < e → ⟪J.cut e (x:H),(A.act y : H)⟫_ℂ = ⟪J.cut e u,D v⟫_ℂ := by
    intro e he
    let w := (J.input e).includeBand (x:H)
    change ⟪(w:H),(A.act y : H)⟫_ℂ = _
    refine (A.reverse.formal w y).symm.trans ?_
    have h₁ := (tendsto_const_nhds (x := (A.reverse.act w:H))).inner (𝕜 := ℂ)
      (J.cut_tendsto (y:H))
    have h₂ := (tendsto_const_nhds (x := J.cut e u)).inner (𝕜 := ℂ)
      ((D.continuous.tendsto v).comp (J.cut_tendsto v))
    apply tendsto_nhds_unique h₁
    refine h₂.congr' (Eventually.of_forall fun n => ?_)
    exact (pair_weights he n hr hu hv).symm.trans (A.reverse.formal w
      ((J.input n).includeBand (y:H))).symm
  apply tendsto_nhds_unique ((J.cut_tendsto (x:H)).inner (𝕜 := ℂ) tendsto_const_nhds)
  exact ((J.cut_tendsto u).inner (𝕜 := ℂ) tendsto_const_nhds).congr'
    ((eventually_gt_atTop 0).mono fun n hn => (a n (by exact_mod_cast hn)).symm)

#print axioms XuGap.NativeSchwartz.core_matrix
end XuGap.NativeSchwartz

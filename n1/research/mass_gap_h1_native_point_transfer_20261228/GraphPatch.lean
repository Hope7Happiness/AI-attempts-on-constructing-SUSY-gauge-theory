import D4Bridge.RapidGraph

/-! Every open patch on the graph contains a finite coordinate tube, with an explicit positive radius. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
def graphRadius (m : ℕ) : ℝ := 1 / ((m:ℝ)+1)

theorem graphRadius_pos (m : ℕ) : 0 < graphRadius m := by
  unfold graphRadius
  positivity

theorem graphRadius_anti : Antitone graphRadius := by
  intro i j le
  exact one_div_le_one_div_of_le (by positivity)
    (add_le_add (Nat.cast_le.mpr le : (i:ℝ) ≤ j) le_rfl)

theorem graph_tube (x : rapidGraph J) (S : Set (rapidGraph J)) (h : S ∈ 𝓝 x) :
    ∃ m : ℕ, ∀ u : rapidGraph J, (∀ k ≤ m, ‖u.val k - x.val k‖ ≤ graphRadius m) → u ∈ S := by
  by_contra! bad
  choose f hf hs using bad
  have hlim : Tendsto graphRadius atTop (𝓝 0) :=
    tendsto_one_div_add_atTop_nhds_zero_nat
  have a : Tendsto f atTop (𝓝 x) := by
    apply tendsto_subtype_rng.mpr
    apply tendsto_pi_nhds.mpr
    intro k
    rw [tendsto_iff_norm_sub_tendsto_zero]
    exact squeeze_zero' (Eventually.of_forall (fun n => norm_nonneg _))
      ((eventually_ge_atTop k).mono fun n hn => hf n k hn) hlim
  obtain ⟨n,hn⟩ := (a.eventually h).exists
  exact hs n hn

theorem graph_patch (S : Set (rapidGraph J × rapidGraph J)) (h : (interior S).Nonempty) :
    ∃ (x y : rapidGraph J) (m : ℕ), ∀ u v : rapidGraph J,
      (∀ k ≤ m, ‖u.val k - x.val k‖ ≤ graphRadius m) →
      (∀ k ≤ m, ‖v.val k - y.val k‖ ≤ graphRadius m) → (u,v) ∈ S := by
  obtain ⟨⟨x,y⟩,hxy⟩ := h
  rw [mem_interior_iff_mem_nhds,nhds_prod_eq] at hxy
  obtain ⟨A,hA,B,hB,hab⟩ := Filter.mem_prod_iff.mp hxy
  obtain ⟨i,hi⟩ := graph_tube x A hA
  obtain ⟨j,hj⟩ := graph_tube y B hB
  refine ⟨x,y,max i j,fun u v hu hv => hab ⟨hi u ?_,hj v ?_⟩⟩
  · exact fun k hk => (hu _ (hk.trans (le_max_left _ _))).trans (graphRadius_anti (le_max_left _ _))
  · exact fun k hk => (hv _ (hk.trans (le_max_right _ _))).trans (graphRadius_anti (le_max_right _ _))

#print axioms XuGap.NativeSchwartz.graphRadius
#print axioms XuGap.NativeSchwartz.graphRadius_pos
#print axioms XuGap.NativeSchwartz.graphRadius_anti
#print axioms XuGap.NativeSchwartz.graph_tube
#print axioms XuGap.NativeSchwartz.graph_patch
end XuGap.NativeSchwartz

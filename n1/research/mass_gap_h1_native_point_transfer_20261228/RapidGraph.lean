import XuGap.CutRemainder

/-! Realize all inverse energy weights as a closed subspace of a countable product. No domain topology is imposed on an unbounded field. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
def rapidGraph (J : JointSpectrum H) : Set (ℕ → H) :=
  {u | ∀ m, J.damp m (u m) = u 0}

theorem rapid_graph_closed (J : JointSpectrum H) : IsClosed (rapidGraph J) := by
  change IsClosed {u : ℕ → H | ∀ m, J.damp m (u m) = u 0}
  simp only [Set.setOf_forall]
  exact isClosed_iInter fun m => isClosed_eq
    ((J.damp m).continuous.comp (continuous_apply m)) (continuous_apply 0)

theorem graph_complete [CompleteSpace H] (J : JointSpectrum H) :
    CompleteSpace (rapidGraph J) := (rapid_graph_closed J).completeSpace_coe

def graphZero (J : JointSpectrum H) : rapidGraph J :=
  ⟨0,by intro m; simp⟩

theorem graph_band (J : JointSpectrum H) (m j : ℕ) :
    ‖J.resolution.band j * J.damp m‖ ≤ ((1+(j:ℝ))^m)⁻¹ := by
  change ‖J.read (sliceSymbol j) * J.read (dampSymbol m)‖ ≤ _
  rw [← J.mul (slice_bounded j) (dampSymbol_bounded m)]
  apply J.cost ((slice_bounded j).product (dampSymbol_bounded m))
  intro p
  unfold sliceSymbol
  split
  · rename_i h
    rw [one_mul]
    rcases h.1 with rfl|h
    · simpa using dampSymbol_unit p m
    exact dampSymbol_cost p m h.le (by positivity)
  rw [zero_mul,norm_zero]
  positivity

theorem graph_smooth (x : rapidGraph J) : x.val 0 ∈ J.resolution.smooth := by
  intro m
  refine ⟨‖x.val m‖,fun j => ?_⟩
  rw [← x.property m,← ContinuousLinearMap.mul_apply]
  have a := ((J.resolution.band j * J.damp m).le_of_opNorm_le (graph_band J m j) (x.val m))
  rw [← div_eq_inv_mul,le_div_iff₀ (by positivity : 0 < (1+(j:ℝ))^m),mul_comm] at a
  exact a

#print axioms XuGap.NativeSchwartz.rapidGraph
#print axioms XuGap.NativeSchwartz.rapid_graph_closed
#print axioms XuGap.NativeSchwartz.graph_complete
#print axioms XuGap.NativeSchwartz.graphZero
#print axioms XuGap.NativeSchwartz.graph_band
#print axioms XuGap.NativeSchwartz.graph_smooth
end XuGap.NativeSchwartz

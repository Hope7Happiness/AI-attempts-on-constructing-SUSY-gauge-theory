import D4Bridge.GraphIncrement
import XuGap.LocalDamping

/-! Each polynomially controlled coherent slice has a continuous scalar limit on the energy graph. Its order may vary freely between slices. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
def graphEntry (A : ℝ → H →L[ℂ] H) (x y : rapidGraph J) (n : ℕ) : ℂ :=
  ⟪x.val 0,A n (y.val 0)⟫_ℂ

theorem graph_lower (x y : rapidGraph J) (m : ℕ) (A : H →L[ℂ] H) :
    ⟪x.val 0,A (y.val 0)⟫_ℂ = ⟪x.val m,J.lower m A (y.val m)⟫_ℂ := by
  rw [← x.property m,← y.property m,damp_inner]
  rfl

variable [CompleteSpace H]

theorem graph_limit {A : ℝ → H →L[ℂ] H} {m : ℕ} {b : ℝ}
    (a : CoherentSlice J physicalUnit A) (h : SliceGrowth A m b) :
    ∃ f : rapidGraph J × rapidGraph J → ℂ, Continuous f ∧
      ∀ x y, Tendsto (graphEntry A x y) atTop (𝓝 (f (x,y))) := by
  obtain ⟨D,_,e,_⟩ := h.realize a
  let p : rapidGraph J → H := fun x => x.val (m+2)
  have hp : Continuous p := (continuous_apply _).comp continuous_subtype_val
  refine ⟨fun z => ⟪p z.1,D (p z.2)⟫_ℂ,
    (hp.comp continuous_fst).inner (D.continuous.comp (hp.comp continuous_snd)),?_⟩
  intro x y
  refine (J.cut_inner D (p x) (p y)).congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have hpos : 0 < (n:ℝ) := by exact_mod_cast hn
  rw [graphEntry,graph_lower x y (m+2),← e _ hpos,J.lower_restore _ _ hpos]

#print axioms XuGap.NativeSchwartz.graphEntry
#print axioms XuGap.NativeSchwartz.graph_lower
#print axioms XuGap.NativeSchwartz.graph_limit
end XuGap.NativeSchwartz

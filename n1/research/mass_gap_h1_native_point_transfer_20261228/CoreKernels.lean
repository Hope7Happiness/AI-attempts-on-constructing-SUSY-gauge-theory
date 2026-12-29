import D4Bridge.CoreMatrix
import D4Bridge.DampedConvergence

/-! Uniform growth of whole words and convergence of their outer corners give kernels converging in norm, with one common weight. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable [CompleteSpace H] {m : ℕ} {D : H →L[ℂ] H} {A : CoreField J.resolution.smooth}
    {x y : J.resolution.smooth} {u v : H}
variable {U : ℕ → CoreField J.resolution.smooth} {B : ℝ → H →L[ℂ] H} {b : ℝ}
theorem core_kernels (h : ∀ j, SliceGrowth ((U j).corner physicalUnit) m b)
    (e : ∀ c, Tendsto (fun j => (U j).corner physicalUnit c) atTop (𝓝 (B c))) :
    ∃ (W : ℕ → H →L[ℂ] H) (Y : H →L[ℂ] H), Tendsto W atTop (𝓝 Y) ∧
      (∀ j c, 0 < c → J.restore (m+2+1) (W j) c = (U j).corner physicalUnit c) ∧
      ∀ c, 0 < c → J.restore (m+2+1) Y c = B c := by
  have hB : SliceGrowth B m b :=
    ⟨(h 0).nonneg,fun n => le_of_tendsto (e _).norm (Eventually.of_forall fun j => (h j).poly n)⟩
  have a (j) : CoherentSlice J physicalUnit ((U j).corner physicalUnit) :=
    fun _ h => (U j).corner_nested physicalUnit h
  choose W _hw hW hK using fun j => (h j).realize (a j)
  obtain ⟨Y,_,hY,_⟩ := hB.realize (coherent_of_limit U e)
  refine ⟨fun j => J.lower 1 (W j),J.lower 1 Y,damped_convergence J hK ?_,?_,?_⟩
  · intro c hc
    have H := ((J.lower (m+2)).continuous.tendsto _).comp (e c)
    simp only [Function.comp_def,← hW _ _ hc,← hY _ hc,J.lower_restore _ _ hc] at H
    exact H
  · intro j c hc
    rw [J.raise_order _ _ _ hc,hW _ _ hc]
  · intro c hc
    rw [J.raise_order _ _ _ hc,hY _ hc]

#print axioms XuGap.NativeSchwartz.core_kernels
end XuGap.NativeSchwartz

import XuGap.OriginalC2PhysicalRay851
import XuGap.KernelLimit
import XuGap.SliceSpectrum

/-! The unique bounded weighted kernel of the literal fixed and rH
field. This is a readout of the same coherent cut family in the
actual rescaled joint spectrum; no independent weighted read. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
set_option maxHeartbeats 1000000
variable {H Λ ι:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {r:ℝ} {p:Bool}
    {D:GapScale→ℝ→H→L[ℂ]H}

omit [CompleteSpace H] in
/-- The rescaled cutoff equals the original physical c*e cutoff. -/
theorem originalC2RescaledCoherent (e:GapScale)
    {Q:ℝ→H→L[ℂ]H} (h:CoherentSlice J e Q):
    CoherentSlice (J.rescale e) physicalUnit Q := by
  intro c d hc hd
  simpa only [physicalUnit,mul_one,J.rescale_cut,mul_comm (e:ℝ)] using h hc hd

/-- Uniform source kernel, both bounded weighted reads and restoration
at every positive real cut on the same actual energy family. -/
theorem originalC2UniformSliceKernel (a:UniformSlice Z r p D):
    ∃ (m:ℕ) (K:ℝ),0≤K∧∀ e:GapScale,∃ Y:H→L[ℂ]H,
      Tendsto ((J.rescale e).dampedCut (m+2) (D e)) atTop (𝓝 Y) ∧
      (∀ c,0<c→(J.rescale e).restore (m+2) Y c=D e c) ∧
      ‖Y‖≤K+∑' i,dampBill K m i := by
  obtain ⟨m,K,h⟩:=a
  refine ⟨m,K,(Classical.choice (h physicalUnit)).growth.nonneg,fun e=>?_⟩
  obtain ⟨q⟩:=h e
  exact q.growth.realize (originalC2RescaledCoherent e q.compatible)

/-- Fixed integrated odd variation, with its two-stage local
approximation and the literal coherent cut family. -/
theorem originalC2FixedSliceKernel (e:GapScale) {Q:ℝ→H→L[ℂ]H}
    (a:SliceApprox Z e r p Q) (h:CoherentSlice J e Q):
    ∃ (m:ℕ) (K:ℝ),0≤K∧∃ Y:H→L[ℂ]H,
      Tendsto ((J.rescale e).dampedCut (m+2) Q) atTop (𝓝 Y) ∧
      (∀ c,0<c→(J.rescale e).restore (m+2) Y c=Q c) ∧
      ‖Y‖≤K+∑' i,dampBill K m i := by
  obtain ⟨m,K,g⟩:=a.growth
  exact ⟨m,K,g.nonneg,g.realize (originalC2RescaledCoherent e h)⟩

#print axioms XuGap.originalC2RescaledCoherent
#print axioms XuGap.originalC2UniformSliceKernel
#print axioms XuGap.originalC2FixedSliceKernel
end XuGap

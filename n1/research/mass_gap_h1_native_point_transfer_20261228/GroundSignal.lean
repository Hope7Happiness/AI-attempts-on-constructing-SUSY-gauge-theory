import D4Bridge.ProductSurface
import D4Bridge.ScalarProduct
import D4Bridge.DecayingSpan

/-! The empty exterior word is the vacuum. The energy zero projection makes the buffer the identity on this vector. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}

theorem empty_exterior (Z : ContinuumSector J Λ ι) :
    (Z.fields.vacuum : H) ∈ exteriorWords Z := ⟨[],rfl⟩

theorem buffer_ground (Z : ContinuumSector J Λ ι) :
    J.buffered (Z.fields.vacuum : H) = Z.fields.vacuum := by
  have e : J.buffer * J.cut 0 = J.cut 0 := by
    rw [JointSpectrum.buffer,JointSpectrum.cut,← J.mul bufferSymbol_bounded (energySymbol_bounded _)]
    congr 1
    funext p
    unfold energySymbol bufferSymbol
    split_ifs with hp
    · simp [max_eq_right hp]
    simp
  apply Subtype.ext
  change J.buffer (Z.fields.vacuum : H) = (Z.fields.vacuum : H)
  rw [← Z.ground,← ContinuousLinearMap.mul_apply,e]

theorem signal_limit {g : H → H → ℝ → ℕ → ℂ} (h : g ∈ energySignals Z)
    {x : H} (hx : x ∈ exteriorWords Z) {y : H} (hy : y ∈ exteriorWords Z) {f : ℝ → ℂ}
    (he : ∀ t, Tendsto (g x y t) atTop (𝓝 (f t))) :
    exponentialTail f := by
  obtain ⟨m,b,δ,hd,h⟩ := h
  let X := weightedBuffer J m x
  let Y := weightedBuffer J m y
  refine ⟨‖X‖ * b * ‖Y‖,δ,hd,?_⟩
  filter_upwards [show energySignal Z m b δ g from h] with t e
  obtain ⟨D,hD,hw⟩ := e
  rw [tendsto_nhds_unique (he t) (hw x hx y hy)]
  calc
    _ ≤ ‖X‖ * ‖D Y‖ := norm_inner_le_norm _ _
    _ ≤ ‖X‖ * (b * Real.exp (-δ*t) * ‖Y‖) :=
      mul_le_mul_of_nonneg_left ((D.le_opNorm Y).trans
        (mul_le_mul_of_nonneg_right hD (norm_nonneg _))) (norm_nonneg _)
    _ = _ := by ring

#print axioms XuGap.NativeSchwartz.empty_exterior
#print axioms XuGap.NativeSchwartz.buffer_ground
#print axioms XuGap.NativeSchwartz.signal_limit
end XuGap.NativeSchwartz

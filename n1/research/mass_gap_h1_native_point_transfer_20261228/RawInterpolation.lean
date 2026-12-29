import D4Bridge.PhysicalRows
import D4Bridge.EnergySurface

/-! Use a possibly nonmeasurable coefficient family only to verify linear consistency. The interpolation theorem will choose locally integrable representatives from the actual readings. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

theorem raw_interpolation {n : ℕ} {S : Set (SignalRow n)}
    (h : ∀ x ∈ S, usableRow x) {f : Fin n → ℝ → ℂ}
    (fit : ∀ x ∈ S, fitsRow f x) : sparseReadings S := by
  let a := plannedReadings (fun x : S => x.val.weights) (fun x => x.val.level)
    (m := 3) (fun i => (h _ i.property).1)
  apply (sparse_iff a _).mpr
  exact (interpolation_iff a (fun x : S => x.val.datum) error_tier_mono).mp
    ⟨channelMix f,fun i => fit i.val i.property⟩

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}

theorem word_observed {M : ℝ → ℝ → H →L[ℂ] H} {K : ℝ → V}
    {X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ}
    (a : AnnularCuts J M)
    (e : ∀ u v t, matched (X u v t) (fun n => ⟪(u:H),M n (-t) (v:H)⟫_ℂ))
    (h : wordEnergy C X K) : observedError C X K :=
  (observed_error_iff C M X e K).mpr (smooth_of_uniform (energy_cut a e h))

#print axioms XuGap.NativeSchwartz.raw_interpolation
#print axioms XuGap.NativeSchwartz.word_observed
end XuGap.NativeSchwartz

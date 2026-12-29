import XuGap.OriginalEnergyPairRestore851
import XuGap.CornerCoherence

/-! Recover the exact physical matrix at each finite exterior cut
from the original common smooth read. Only the fixed-separation limit
is used. Coherent corners ensure that on the chosen cut the tail is
already constant, so no exchange of radius and energy limits occurs. -/
noncomputable section
open Filter Topology
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  (S : JointSpectrum H)

theorem originalEnergy_read_from_cutLimit
    (M : ℝ → ℝ → H →L[ℂ] H)
    (read : ℝ → S.resolution.smooth → S.resolution.smooth → ℂ)
    (hcoh : ∀ t, CoherentSlice S physicalUnit (fun c => M c (-t)))
    (hlim : ∀ t (u v : S.resolution.smooth), Tendsto (fun n : ℕ => ⟪(u:H),M n (-t) (v:H)⟫_ℂ)
      atTop (𝓝 (read t u v))) :
    ∀ t c, 0 < c → ∀ u v : H,
      ⟪u,M c (-t) v⟫_ℂ =
        read t ((S.input c).includeBand u) ((S.input c).includeBand v) := by
  intro t c hc u v
  symm
  apply tendsto_nhds_unique (hlim t ((S.input c).includeBand u) ((S.input c).includeBand v))
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [eventually_ge_atTop (⌈c⌉₊ : ℕ)] with n hn
  have hcn : c ≤ (n:ℝ) := (Nat.le_ceil c).trans (by exact_mod_cast hn)
  have h := hcoh t hc hcn
  simp only [show (physicalUnit:ℝ)=1 by rfl,mul_one] at h
  change ⟪u,M c (-t) v⟫_ℂ=⟪S.cut c u,M n (-t) (S.cut c v)⟫_ℂ
  rw [← h]
  simp only [compressed,ContinuousLinearMap.mul_apply,(S.cut_band c).hermitian]

variable {V τ Λ ι : Type} [AddCommGroup V] [Module ℂ V] [CompleteSpace H]
  [Group Λ] [TopologicalSpace Λ] {Z : ContinuumSector S Λ ι}
  {F : PointMultiplet Z.fields.susy V τ} (C : MultipletChart Z F)

theorem originalEnergy_pair_restore_fromCutLimit
    (x : Spatial) (a b : V) (K : ℝ → V)
    (read : ℝ → S.resolution.smooth → S.resolution.smooth → ℂ)
    (hcoh : ∀ t, CoherentSlice S physicalUnit
      (fun c => C.linePair physicalUnit x (-x) a b (Real.exp (-t)) c))
    (hlim : ∀ t (u v : S.resolution.smooth), Tendsto
      (fun n : ℕ => ⟪(u:H),
        C.linePair physicalUnit x (-x) a b (Real.exp (-t)) n (v:H)⟫_ℂ)
      atTop (𝓝 (read t u v)))
    {m : ℕ} {B δ : ℝ}
    (hE : ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
      ‖D‖ ≤ B * Real.exp (-δ*t) ∧
      ∀ c, 0 < c → ∀ u v : H,
        read t ((S.input c).includeBand u) ((S.input c).includeBand v) =
          C.point (K t) ((S.input c).includeBand u) ((S.input c).includeBand v) +
          ⟪S.powerCut m c u, D (S.powerCut m c v)⟫_ℂ) :
    ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
      ‖D‖ ≤ B * Real.exp (-δ*t) ∧
      ∀ c, 0 < c →
        C.linePair physicalUnit x (-x) a b (Real.exp (-t)) c =
          C.full (K t) c + S.restore m D c :=
  originalEnergy_pair_restore C x a b K read
    (originalEnergy_read_from_cutLimit S
      (fun c t => C.linePair physicalUnit x (-x) a b (Real.exp t) c)
      read hcoh hlim) hE

#print axioms XuGap.originalEnergy_read_from_cutLimit
#print axioms XuGap.originalEnergy_pair_restore_fromCutLimit
end XuGap

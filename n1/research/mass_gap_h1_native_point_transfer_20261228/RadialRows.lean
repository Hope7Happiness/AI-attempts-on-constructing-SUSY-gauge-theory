import D4Bridge.SignalRows
import D4Bridge.RadialSignal

/-! Physical surface rows on the full smooth domain. The same local form evaluates the candidate directions for both parity components. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}


variable {M : ℝ → ℝ → H →L[ℂ] H} {K : ℝ → V}
variable {n : ℕ} {X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ}

def radialRow (C : MultipletChart Z F) (b : Bool) (Z₀ : Fin n → V)
    (X : J.resolution.smooth → J.resolution.smooth → ℝ → ℕ → ℂ)
    (u v : J.resolution.smooth) : SignalRow n where
  level := radialLevel b
  weights := fun j => C.formAt u v (Z₀ j)
  datum := radialSignal b (X u v)

theorem usable_radial (C : MultipletChart Z F) (b : Bool) (Z₀ : Fin n → V)
    (h : AnnularCuts J M)
    (e : ∀ u v t, matched (X u v t) (fun j => ⟪(u:H),M j (-t) (v:H)⟫_ℂ))
    (u v : J.resolution.smooth) : usableRow (radialRow C b Z₀ X u v) := by
  refine ⟨?_,_,radial_integrable b h (e u v),EventuallyEq.rfl⟩
  cases b <;> simp [radialRow,radialLevel]

theorem fits_radial (C : MultipletChart Z F) (b : Bool) (Z₀ : Fin n → V)
    (e : ∀ u v t, matched (X u v t) (fun j => ⟪(u:H),M j (-t) (v:H)⟫_ℂ))
    (c : Fin n → ℝ → ℂ)
    (hk : ∀ t, K t = SiteData.rate b t • ∑ j, c j t • Z₀ j) :
    (∀ u v, fitsRow c (radialRow C b Z₀ X u v)) ↔ observedError C X K := by
  have eq (u v : J.resolution.smooth) (t) :
      C.point (K t) u v = SiteData.rate b t *
        channelMix c (fun j => C.formAt u v (Z₀ j)) t := by
    change C.formAt u v (K t) = _
    rw [hk,map_smul,map_sum]
    simp only [map_smul,smul_eq_mul,channelMix,LinearMap.coe_mk,AddHom.coe_mk]
  unfold observedError
  refine forall_congr' fun u => forall_congr' fun v => ?_
  simp_rw [eq]
  exact radial_residual b _ _ (fun t => (signal_match (e u v) t).1)

#print axioms XuGap.NativeSchwartz.radialRow
#print axioms XuGap.NativeSchwartz.usable_radial
#print axioms XuGap.NativeSchwartz.fits_radial
end XuGap.NativeSchwartz

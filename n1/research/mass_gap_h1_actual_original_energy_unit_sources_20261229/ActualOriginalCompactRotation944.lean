import XuGap.ActualOriginalCompactDerivative944
noncomputable section
open Set
open scoped Classical SchwartzMap
namespace XuGap.NativeOriginalSpectatorSupports947

/-- Genuine pullback on each original compact profile by a spatial or
Euclidean orthogonal map, with support transformed exactly. -/
def actualProfilePullback (g : Momentum ≃ₗᵢ[ℝ] Momentum) (f : SpaceTest) : SpaceTest :=
  SchwartzMap.compCLMOfContinuousLinearEquiv ℂ g.toContinuousLinearEquiv f

theorem actualProfilePullback_support (g : Momentum ≃ₗᵢ[ℝ] Momentum) (f : SpaceTest) :
    actualProfileSupport (actualProfilePullback g f) = g ⁻¹' actualProfileSupport f := by
  change closure (Function.support ((⇑f : Momentum → ℂ) ∘ g)) = _
  rw [show Function.support ((⇑f : Momentum → ℂ) ∘ g) =
    g ⁻¹' Function.support (⇑f : Momentum → ℂ) from rfl]
  exact (g.toContinuousLinearEquiv.toHomeomorph.preimage_closure _).symm

/-- The literal original support margin survives every compact rotation.
One should retain this witness rather than invoke arbitrary new
numerical radii independently for infinitely many rotations. -/
theorem actualProfilePullback_margin (g : Momentum ≃ₗᵢ[ℝ] Momentum)
    {n : ℕ} (f : Fin n → SpaceTest) {ρ : ℝ}
    (hr : ∀ j z, z ∈ actualProfileSupport (f j) → ρ ≤ ‖z‖) :
    ∀ j z, z ∈ actualProfileSupport (actualProfilePullback g (f j)) → ρ ≤ ‖z‖ := by
  intro j z hz
  rw [actualProfilePullback_support] at hz
  simpa only [g.norm_map] using hr j (g z) hz

theorem actualProfilePullback_admitted (g : Momentum ≃ₗᵢ[ℝ] Momentum)
    {n : ℕ} (f : Fin n → SpaceTest) (h : admitted actualProfileSupport n f) :
    admitted actualProfileSupport n (fun j => actualProfilePullback g (f j)) := by
  refine ⟨?_,?_,?_⟩
  · intro j
    rw [actualProfilePullback_support]
    exact g.toContinuousLinearEquiv.toHomeomorph.isCompact_preimage.mpr (h.1 j)
  · intro j k hjk
    rw [actualProfilePullback_support,actualProfilePullback_support]
    exact (h.2.1 j k hjk).preimage _
  · obtain ⟨ρ,hρ,hr⟩ := h.2.2
    exact ⟨ρ,hρ,actualProfilePullback_margin g f hr⟩

open NativeOriginalSpectatorWord947
variable {V : Type} [AddCommGroup V] [Module ℂ V]
variable {sign : Module.End ℂ V}
/-- Rotate every actual exterior profile and every actual field label
together; original ordering and parity remain unchanged. For active
rotation U, use inverse Euclidean coordinate map g=U⁻¹. -/
def actualCompactRotatedWord
    (g : Momentum ≃ₗᵢ[ℝ] Momentum) (a : Module.End ℂ V)
    (hEven : ∀ v, sign (a v) = a (sign v))
    (w : Word (admitted actualProfileSupport) (sign:=sign)) :
    Word (admitted actualProfileSupport) (sign:=sign) where
  length := w.length
  atoms := fun k =>
    { parity := (w.atoms k).parity
      label := a (w.atoms k).label
      test := actualProfilePullback g (w.atoms k).test
      sign_eq := by rw [hEven,(w.atoms k).sign_eq]
                    cases (w.atoms k).parity <;> simp }
  safe := actualProfilePullback_admitted g (fun k => (w.atoms k).test) w.safe

theorem actualCompactRotatedWord_margin
    (g : Momentum ≃ₗᵢ[ℝ] Momentum) (a : Module.End ℂ V)
    (hEven : ∀ v, sign (a v) = a (sign v))
    (w : Word (admitted actualProfileSupport) (sign:=sign))
    {ρ : ℝ} (hr : ∀ k z, z ∈ actualProfileSupport (w.atoms k).test → ρ ≤ ‖z‖) :
    ∀ k z, z ∈ actualProfileSupport ((actualCompactRotatedWord g a hEven w).atoms k).test →
      ρ ≤ ‖z‖ :=
  actualProfilePullback_margin g (fun k => (w.atoms k).test) hr

#print axioms XuGap.NativeOriginalSpectatorSupports947.actualProfilePullback_support
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualProfilePullback_margin
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualProfilePullback_admitted
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualCompactRotatedWord
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualCompactRotatedWord_margin
end XuGap.NativeOriginalSpectatorSupports947

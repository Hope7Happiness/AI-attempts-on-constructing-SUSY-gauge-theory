import XuGap.ActualJointMeasureCharacters
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace
namespace XuGap
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  (S:JointSpectrum H) (g:FourMomentum→FourMomentum)
  (hg:Continuous g) (W:H≃ₗᵢ[ℂ]H)

include hg in
theorem actualBoundedSymbol_comp {f:FourMomentum→ℂ} (hf:BoundedSymbol f):
    BoundedSymbol (f ∘ g):=by
  obtain ⟨hm,C,hC⟩:=hf
  exact ⟨hm.comp hg.measurable,C,fun p=>hC (g p)⟩

include hg in
/-- The physical Lorentz covariance is needed only for translations.
All scalar spectral-event measures are then forced. -/
theorem actualSpectralMeasure_motion
    (hWave:∀ x:Momentum,∀ v:H,
      S.U (splitPosition x) (W v)=
        W (S.read (translationWave (splitPosition x) ∘ g) v))
    (v:H):S.μ (W v)=(S.μ v).map g:=by
  letI:=S.finite (W v)
  letI:=S.finite v
  apply actualJointMeasure_ext
  intro x
  have hf:=translationWave_bounded (splitPosition x)
  have hfg:=actualBoundedSymbol_comp g hg hf
  rw [integral_map hg.measurable.aemeasurable hf.1.aestronglyMeasurable,
    ←S.measure hf (W v)]
  change ⟪W v,S.U (splitPosition x) (W v)⟫_ℂ=
    ∫ p,(translationWave (splitPosition x) ∘ g) p ∂S.μ v
  rw [←S.measure hfg v,hWave,W.inner_map_map]

/-- Actual Poincare character covariance, expressed before any
all-symbol spectral motion structure. -/
theorem actualSpectralWave_of_Poincare (L:Momentum≃ₗ[ℝ]Momentum)
    (hDual:∀ x p,translationWave (splitPosition (L x)) (g p)=
      translationWave (splitPosition x) p)
    (hCov:∀ x:Momentum,∀ v:H,
      S.U (splitPosition (L x)) (W v)=W (S.U (splitPosition x) v)):
    ∀ x:Momentum,∀ v:H,S.U (splitPosition x) (W v)=
        W (S.read (translationWave (splitPosition x) ∘ g) v):=by
  intro x v
  have h:=hCov (L.symm x) v
  have he:translationWave (splitPosition x) ∘ g=
      translationWave (splitPosition (L.symm x)):=by
    funext p
    simpa only [L.apply_symm_apply] using hDual (L.symm x) p
  rw [he]
  simpa only [L.apply_symm_apply,JointSpectrum.U] using h

#print axioms XuGap.actualBoundedSymbol_comp
#print axioms XuGap.actualSpectralMeasure_motion
#print axioms XuGap.actualSpectralWave_of_Poincare
end XuGap

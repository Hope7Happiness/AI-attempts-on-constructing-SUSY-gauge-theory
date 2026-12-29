import XuGap.ActualSpectralMeasureMotion
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- The complex diagonal determines every bounded linear map. This
does not require the map to be symmetric/selfadjoint. -/
theorem actualOperator_of_diagonal_zero (D:H→L[ℂ]H)
    (h:∀ v:H,⟪v,D v⟫_ℂ=0):D=0:=by
  apply ContinuousLinearMap.ext
  intro v
  apply ext_inner_left ℂ
  intro u
  have ha:=h (u+v)
  rw [map_add,inner_add_left,inner_add_right,inner_add_right,h u,h v,
    zero_add,add_zero] at ha
  have hb:=h (u+Complex.I • v)
  rw [map_add,map_smul,inner_add_left,inner_add_right,inner_add_right] at hb
  simp only [inner_smul_right,inner_smul_left,Complex.conj_I,h u,h v,
    mul_zero,add_zero,zero_add] at hb
  have hc:Complex.I * (2*⟪u,D v⟫_ℂ)=0:=by
    linear_combination hb + Complex.I * ha
  have hz:⟪u,D v⟫_ℂ=0:=by
    exact (mul_eq_zero.mp ((mul_eq_zero.mp hc).resolve_left Complex.I_ne_zero)).resolve_left two_ne_zero
  rw [ContinuousLinearMap.zero_apply,inner_zero_right]
  exact hz

variable (S:JointSpectrum H) (g:FourMomentum→FourMomentum) (hg:Continuous g)
  (W:H≃ₗᵢ[ℂ]H)
  (hMeasure:∀ v:H,S.μ (W v)=(S.μ v).map g)

include hg hMeasure in
/-- Once scalar vector measures are transported, polarization gives
the exact all-bounded-symbol covariance required by SpectralMotion. -/
theorem actualSpectralRead_motion (f:FourMomentum→ℂ) (hf:BoundedSymbol f) (v:H):
    S.read f (W v)=W (S.read (f ∘ g) v):=by
  let D:H→L[ℂ]H:=W.symm.toLinearIsometry.toContinuousLinearMap.comp ((S.read f).comp W.toLinearIsometry.toContinuousLinearMap)-
    S.read (f ∘ g)
  have hD:∀ u:H,⟪u,D u⟫_ℂ=0:=by
    intro u
    have hfg:=actualBoundedSymbol_comp g hg hf
    have he:⟪W u,S.read f (W u)⟫_ℂ=⟪u,S.read (f ∘ g) u⟫_ℂ:=by
      rw [S.measure hf (W u),hMeasure,integral_map hg.measurable.aemeasurable
        hf.1.aestronglyMeasurable]
      change (∫ p,(f ∘ g) p ∂S.μ u)=⟪u,S.read (f ∘ g) u⟫_ℂ
      exact (S.measure hfg u).symm
    have hinner:⟪u,W.symm (S.read f (W u))⟫_ℂ=
        ⟪W u,S.read f (W u)⟫_ℂ:=by
      rw [←W.inner_map_map u (W.symm (S.read f (W u))),W.apply_symm_apply]
    change ⟪u,W.symm (S.read f (W u))-S.read (f ∘ g) u⟫_ℂ=0
    rw [inner_sub_right,hinner,he,sub_self]
  have hzero:=actualOperator_of_diagonal_zero D hD
  have he:=DFunLike.congr_fun hzero v
  change W.symm (S.read f (W v))-S.read (f ∘ g) v=0 at he
  have he':W.symm (S.read f (W v))=S.read (f ∘ g) v:=sub_eq_zero.mp he
  rw [←W.apply_symm_apply (S.read f (W v)),he']

/-- Actual original spectral motion from the genuine physical
Poincare representation, rather than an independently fitted spectral
implementer on a different sector. -/
def actualSpectralMotion_of_Poincare (L:Momentum≃ₗ[ℝ]Momentum)
    (hDual:∀ x p,translationWave (splitPosition (L x)) (g p)=
      translationWave (splitPosition x) p)
    (hCov:∀ x:Momentum,∀ v:H,
      S.U (splitPosition (L x)) (W v)=W (S.U (splitPosition x) v)):
    SpectralMotion S g where
  W := W
  continuous := hg
  implement := actualSpectralRead_motion S g hg W
    (actualSpectralMeasure_motion S g hg W (actualSpectralWave_of_Poincare S g W L hDual hCov))

#print axioms XuGap.actualOperator_of_diagonal_zero
#print axioms XuGap.actualSpectralRead_motion
#print axioms XuGap.actualSpectralMotion_of_Poincare
end XuGap

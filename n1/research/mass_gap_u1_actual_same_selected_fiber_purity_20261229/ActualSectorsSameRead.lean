import XuGap.ActualSectorsOppositeRead
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace
namespace XuGap
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  (S:JointSpectrum H)

theorem actualSectorsSameMeasurePairs (u v u' v':H)
    (h:∀ x:FourMomentum,⟪u,S.U x v⟫_ℂ=⟪u',S.U x v'⟫_ℂ):
    S.μ (u+v)+S.μ (u'-v')=S.μ (u-v)+S.μ (u'+v') ∧
    S.μ (u+Complex.I•v)+S.μ (u'-Complex.I•v')=
      S.μ (u-Complex.I•v)+S.μ (u'+Complex.I•v'):=by
  letI (w:H):IsFiniteMeasure (S.μ w):=S.finite w
  apply actualSectorsTwoMeasure_ext
  intro x
  simp only [actualSectorsChar_add]
  have e:=congrArg (fun w:ℂ=>4*w) (h x)
  change 4*⟪u,S.U x v⟫_ℂ=4*⟪u',S.U x v'⟫_ℂ at e
  rw [actualSectors_polarize,actualSectors_polarize] at e
  simp only [JointSpectrum.U,S.measure (translationWave_bounded _)] at e
  unfold actualSectorsChar
  linear_combination e

theorem actualSectorsSameRead (u v u' v':H)
    (h:∀ x:FourMomentum,⟪u,S.U x v⟫_ℂ=⟪u',S.U x v'⟫_ℂ)
    {f:FourMomentum→ℂ} (hf:BoundedSymbol f):
    ⟪u,S.read f v⟫_ℂ=⟪u',S.read f v'⟫_ℂ:=by
  letI (w:H):IsFiniteMeasure (S.μ w):=S.finite w
  obtain ⟨ha,hb⟩:=actualSectorsSameMeasurePairs S u v u' v' h
  have hc (a b c d:H) (hm:S.μ a+S.μ b=S.μ c+S.μ d):
      ⟪a,S.read f a⟫_ℂ+⟪b,S.read f b⟫_ℂ=
        ⟪c,S.read f c⟫_ℂ+⟪d,S.read f d⟫_ℂ:=by
    have he:=congrArg (fun m:Measure FourMomentum=>∫ p,f p ∂m) hm
    change (∫ p,f p ∂(S.μ a+S.μ b))=∫ p,f p ∂(S.μ c+S.μ d) at he
    rw [integral_add_measure (actualSectorsSymbol_integrable _ hf)
        (actualSectorsSymbol_integrable _ hf),
      integral_add_measure (actualSectorsSymbol_integrable _ hf)
        (actualSectorsSymbol_integrable _ hf)] at he
    rw [S.measure hf a,S.measure hf b,S.measure hf c,S.measure hf d]
    exact he
  have h₁:=hc _ _ _ _ ha
  have h₂:=hc _ _ _ _ hb
  have hp:=actualSectors_polarize (S.read f) u v
  have hq:=actualSectors_polarize (S.read f) u' v'
  have he:4*(⟪u,S.read f v⟫_ℂ-⟪u',S.read f v'⟫_ℂ)=0:=by
    linear_combination hp-hq+h₁-Complex.I*h₂
  exact sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_left (by norm_num))

variable [CompleteSpace H]
/-- Every bounded operator commuting with the original translations on
the same joint calculus commutes each actual bounded Borel read. -/
theorem actualSectorsReadComm (X:H→L[ℂ]H)
    (h:∀ x:FourMomentum,Commute X (S.U x))
    {f:FourMomentum→ℂ} (hf:BoundedSymbol f):Commute X (S.read f):=by
  apply ContinuousLinearMap.ext
  intro v
  apply ext_inner_left ℂ
  intro u
  change ⟪u,X (S.read f v)⟫_ℂ=⟪u,S.read f (X v)⟫_ℂ
  rw [←ContinuousLinearMap.adjoint_inner_left]
  apply actualSectorsSameRead S _ _ _ _ (fun x=>?_) hf
  rw [ContinuousLinearMap.adjoint_inner_left]
  exact congrArg (fun A:H→L[ℂ]H=>⟪u,A v⟫_ℂ) (h x).eq

#print axioms XuGap.actualSectorsSameMeasurePairs
#print axioms XuGap.actualSectorsSameRead
#print axioms XuGap.actualSectorsReadComm
end XuGap

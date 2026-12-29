import XuGap.ActualSectorsPolarization
import XuGap.FourGenerators
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace
namespace XuGap
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  (S:JointSpectrum H)

theorem actualSectorsOppositeRead (u v u' v':H)
    (h:∀ x:FourMomentum,⟪u,S.U x v⟫_ℂ=⟪u',S.U (-x) v'⟫_ℂ)
    {f:FourMomentum→ℂ} (hf:BoundedSymbol f):
    ⟪u,S.read f v⟫_ℂ=⟪u',S.read (f ∘ (fun p:FourMomentum=>-p)) v'⟫_ℂ:=by
  letI (w:H):IsFiniteMeasure (S.μ w):=S.finite w
  have hn:BoundedSymbol (f ∘ (fun p:FourMomentum=>-p)):=
    actualBoundedSymbol_comp _ continuous_neg hf
  obtain ⟨ha,hb⟩:=actualSectorsOppositeMeasurePairs S u v u' v' h
  have hc (a b c d:H)
      (hm:S.μ a+(S.μ b).map (fun p:FourMomentum=>-p)=
        S.μ c+(S.μ d).map (fun p:FourMomentum=>-p)):
      ⟪a,S.read f a⟫_ℂ+⟪b,S.read (f ∘ (fun p:FourMomentum=>-p)) b⟫_ℂ=
        ⟪c,S.read f c⟫_ℂ+⟪d,S.read (f ∘ (fun p:FourMomentum=>-p)) d⟫_ℂ:=by
    have he:=congrArg (fun m:Measure FourMomentum=>∫ p,f p ∂m) hm
    change (∫ p,f p ∂(S.μ a+(S.μ b).map (fun p:FourMomentum=>-p)))=
      ∫ p,f p ∂(S.μ c+(S.μ d).map (fun p:FourMomentum=>-p)) at he
    rw [integral_add_measure (actualSectorsSymbol_integrable _ hf)
        (actualSectorsSymbol_integrable _ hf),
      integral_add_measure (actualSectorsSymbol_integrable _ hf)
        (actualSectorsSymbol_integrable _ hf),
      integral_map measurable_neg.aemeasurable hf.1.aestronglyMeasurable,
      integral_map measurable_neg.aemeasurable hf.1.aestronglyMeasurable] at he
    rw [S.measure hf a,S.measure hn b,S.measure hf c,S.measure hn d]
    exact he
  have h₁:=hc _ _ _ _ ha
  have h₂:=hc _ _ _ _ hb
  have hp:=actualSectors_polarize (S.read f) u v
  have hq:=actualSectors_polarize (S.read (f ∘ (fun p:FourMomentum=>-p))) u' v'
  have he:4*(⟪u,S.read f v⟫_ℂ-⟪u',S.read (f ∘ (fun p:FourMomentum=>-p)) v'⟫_ℂ)=0:=by
    linear_combination hp-hq+h₁-Complex.I*h₂
  exact sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_left (by norm_num))

theorem actualSectorsOppositeHighZero (u v u' v':H)
    (h:∀ x:FourMomentum,⟪u,S.U x v⟫_ℂ=⟪u',S.U (-x) v'⟫_ℂ):
    ⟪u,v-S.cut 0 v⟫_ℂ=0:=by
  let f:=fun p:FourMomentum=>1-energySymbol 0 p
  have h1:BoundedSymbol (fun _:FourMomentum=>(1:ℂ)):=⟨measurable_const,1,fun _=>by simp⟩
  have hf:BoundedSymbol f:=h1.diff (energySymbol_bounded _)
  have hn:BoundedSymbol (f ∘ (fun p:FourMomentum=>-p)):=
    actualBoundedSymbol_comp _ continuous_neg hf
  have hz:S.read (f ∘ (fun p:FourMomentum=>-p)) v'=0:=by
    apply S.future_zero hn
    intro p hp
    have hp0:0≤p.1:=(norm_nonneg p.2).trans hp
    simp [f,energySymbol,hp0]
  have he:=actualSectorsOppositeRead S u v u' v' h hf
  rw [hz,inner_zero_right] at he
  change ⟪u,S.read (fun p=>1-energySymbol 0 p) v⟫_ℂ=0 at he
  rw [S.sub h1 (energySymbol_bounded _),S.one,ContinuousLinearMap.sub_apply,
    ContinuousLinearMap.one_apply] at he
  exact he

#print axioms XuGap.actualSectorsOppositeRead
#print axioms XuGap.actualSectorsOppositeHighZero
end XuGap

import XuGap.ActualJointMeasureCharacters
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace ComplexConjugate
namespace XuGap

def actualSectorsChar (μ:Measure FourMomentum) (x:FourMomentum):ℂ:=
  ∫ p,translationWave x p ∂μ

theorem actualSectorsSymbol_integrable (μ:Measure FourMomentum) [IsFiniteMeasure μ]
    {f:FourMomentum→ℂ} (hf:BoundedSymbol f):Integrable f μ:=by
  obtain ⟨hm,C,hC⟩:=hf
  exact (integrable_const (μ:=μ) C).mono' hm.aestronglyMeasurable
    (Eventually.of_forall hC)

theorem actualSectorsChar_add (μ ν:Measure FourMomentum)
    [IsFiniteMeasure μ] [IsFiniteMeasure ν] (x:FourMomentum):
    actualSectorsChar (μ+ν) x=actualSectorsChar μ x+actualSectorsChar ν x:=by
  exact integral_add_measure (actualSectorsSymbol_integrable μ (translationWave_bounded x))
    (actualSectorsSymbol_integrable ν (translationWave_bounded x))

theorem actualSectorsChar_conj (μ:Measure FourMomentum) (x:FourMomentum):
    star (actualSectorsChar μ x)=actualSectorsChar μ (-x):=by
  simp only [actualSectorsChar,Complex.star_def,←integral_conj]
  apply integral_congr_ae
  exact Eventually.of_forall fun p=>translationWave_neg x p

/-- The original opposite-cone argument needs mixed spectral uniqueness.
Resolve two real finite-measure differences using conjugation at the
opposite translation, rather than introducing complex vector measures. -/
theorem actualSectorsTwoMeasure_ext (a b c d:Measure FourMomentum)
    [IsFiniteMeasure a] [IsFiniteMeasure b] [IsFiniteMeasure c] [IsFiniteMeasure d]
    (h:∀ x:FourMomentum,actualSectorsChar a x-actualSectorsChar b x-
      Complex.I*(actualSectorsChar c x-actualSectorsChar d x)=0):
    a=b ∧ c=d:=by
  have hc(x:FourMomentum):actualSectorsChar a x-actualSectorsChar b x+
      Complex.I*(actualSectorsChar c x-actualSectorsChar d x)=0:=by
    have e:=congrArg star (h (-x))
    simp only [star_sub,star_mul,actualSectorsChar_conj,neg_neg,star_zero,
      Complex.star_def,Complex.conj_I] at e
    linear_combination e
  have h₁(x:FourMomentum):actualSectorsChar a x=actualSectorsChar b x:=by
    have e:2*(actualSectorsChar a x-actualSectorsChar b x)=0:=by
      linear_combination h x+hc x
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left (by norm_num))
  have h₂(x:FourMomentum):actualSectorsChar c x=actualSectorsChar d x:=by
    have e:Complex.I*2*(actualSectorsChar c x-actualSectorsChar d x)=0:=by
      linear_combination hc x-h x
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left
      (mul_ne_zero Complex.I_ne_zero (by norm_num)))
  exact ⟨actualJointMeasure_ext a b (fun x=>h₁ (splitPosition x)),
    actualJointMeasure_ext c d (fun x=>h₂ (splitPosition x))⟩

#print axioms XuGap.actualSectorsSymbol_integrable
#print axioms XuGap.actualSectorsChar_add
#print axioms XuGap.actualSectorsChar_conj
#print axioms XuGap.actualSectorsTwoMeasure_ext
end XuGap

import XuGap.ActualSectorsMixedMeasure
import XuGap.ActualSpectralMeasureMotion
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  (S:JointSpectrum H)

/-- Polarization of an arbitrary complex bounded operator, not just a
selfadjoint observable. -/
theorem actualSectors_polarize (D:H→L[ℂ]H) (u v:H):
    4*⟪u,D v⟫_ℂ=
      (⟪u+v,D (u+v)⟫_ℂ-⟪u-v,D (u-v)⟫_ℂ)-
      Complex.I*(⟪u+Complex.I•v,D (u+Complex.I•v)⟫_ℂ-
        ⟪u-Complex.I•v,D (u-Complex.I•v)⟫_ℂ):=by
  simp only [map_add,map_sub,map_smul,inner_add_left,inner_add_right,
    inner_sub_left,inner_sub_right,inner_smul_left,inner_smul_right,Complex.conj_I]
  ring_nf
  rw [Complex.I_sq]
  ring

theorem actualSectorsWave_negMomentum (x p:FourMomentum):
    translationWave (-x) p=translationWave x (-p):=by
  simp only [translationWave,timePhase,Prod.fst_neg,Prod.snd_neg,inner_neg_left,inner_neg_right]
  congr 2
  ring

theorem actualSectorsChar_negMap (μ:Measure FourMomentum) (x:FourMomentum):
    actualSectorsChar (μ.map (fun p:FourMomentum=>-p)) x=actualSectorsChar μ (-x):=by
  rw [actualSectorsChar,actualSectorsChar,
    integral_map measurable_neg.aemeasurable (translationWave_bounded x).1.aestronglyMeasurable]
  exact integral_congr_ae (Eventually.of_forall fun p=>(actualSectorsWave_negMomentum x p).symm)

/-- Equality of mixed matrix translation characters with opposite sign
forces equality of the same two genuine positive-measure pairs. -/
theorem actualSectorsOppositeMeasurePairs (u v u' v':H)
    (h:∀ x:FourMomentum,⟪u,S.U x v⟫_ℂ=⟪u',S.U (-x) v'⟫_ℂ):
    S.μ (u+v)+(S.μ (u'-v')).map (fun p:FourMomentum=>-p)=
      S.μ (u-v)+(S.μ (u'+v')).map (fun p:FourMomentum=>-p) ∧
    S.μ (u+Complex.I•v)+(S.μ (u'-Complex.I•v')).map (fun p:FourMomentum=>-p)=
      S.μ (u-Complex.I•v)+(S.μ (u'+Complex.I•v')).map (fun p:FourMomentum=>-p):=by
  letI (w:H):IsFiniteMeasure (S.μ w):=S.finite w
  apply actualSectorsTwoMeasure_ext
  intro x
  simp only [actualSectorsChar_add,actualSectorsChar_negMap]
  have e:=congrArg (fun w:ℂ=>4*w) (h x)
  change 4*⟪u,S.U x v⟫_ℂ=4*⟪u',S.U (-x) v'⟫_ℂ at e
  rw [actualSectors_polarize,actualSectors_polarize] at e
  simp only [JointSpectrum.U,S.measure (translationWave_bounded _)] at e
  unfold actualSectorsChar
  linear_combination e

#print axioms XuGap.actualSectors_polarize
#print axioms XuGap.actualSectorsWave_negMomentum
#print axioms XuGap.actualSectorsChar_negMap
#print axioms XuGap.actualSectorsOppositeMeasurePairs
end XuGap

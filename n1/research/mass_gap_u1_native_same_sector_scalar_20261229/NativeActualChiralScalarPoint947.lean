import XuGap.ActualFaithfulLabelForms
import XuGap.ActualFaithfulScalarAnchors
import XuGap.VectorCovariance

namespace XuGap
noncomputable section
open MeasureTheory
open scoped InnerProductSpace SchwartzMap
variable {H ι L : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [Group L] [TopologicalSpace L] {S : JointSpectrum H}
  (Z : ContinuumSector S L ι) (K : ActualOperators8Labels Z.fields)
  (A : ActualFreeFZAnchors Z.fields) (L₀ : ActualFreeLabelClosure Z.fields)
  (B : ActualFreeScalarAnchors Z A)

/-- The actual normalized unshifted scalar anchor is the literal
original M+ label, not its centered fluctuation in a selected sector. -/
theorem actualFaithfulScalar_point_label (i : ι)
    (hLabel : B.scalar = Finsupp.single i 1) (u v : S.resolution.smooth) :
    (actualFaithfulChart Z K A L₀).point (actualFaithfulScalar Z K A B) u v =
      (Z.fields.form i).read 0 u v := by
  have he : actualFaithfulScalar Z K A B = actualFaithfulLabel Z K A i := by
    unfold actualFaithfulScalar actualFaithfulLabel
    rw [hLabel]
  rw [he]
  exact actualFaithfulLabel_full_read Z K A L₀ i 0 u v

/-- Original Sectors Values supplies one actual normalized compact
smear mean. Translation of the literal true vacuum fixes the point
mean on the same sector and same field, not an independent hSame. -/
theorem actualFaithfulScalar_vacuum_fromOriginal
    (i : ι) (hLabel : B.scalar = Finsupp.single i 1)
    (v : ℂ) (f : SpaceTest) (hf : HasCompactSupport (⇑f : Momentum → ℂ))
    (hmass : (∫ x, f x) = 1)
    (hRead : ⟪(Z.fields.vacuum:H),((Z.fields.smear i f).act Z.fields.vacuum : H)⟫_ℂ = v) :
    (actualFaithfulChart Z K A L₀).point (actualFaithfulScalar Z K A B)
      Z.fields.vacuum Z.fields.vacuum = v := by
  have hv (x : Momentum) : S.translate x Z.fields.vacuum = Z.fields.vacuum :=
    Subtype.ext (S.fixed_of_ground Z.ground (splitPosition x))
  have he (x : Momentum) : (Z.fields.form i).read x Z.fields.vacuum Z.fields.vacuum =
    (Z.fields.form i).read 0 Z.fields.vacuum Z.fields.vacuum := by
    have h := Z.translate i 0 x Z.fields.vacuum Z.fields.vacuum
    simpa only [zero_add,hv] using h
  have hm := Z.fields.sample i f hf Z.fields.vacuum Z.fields.vacuum
  simp_rw [he] at hm
  rw [integral_mul_const,hmass,one_mul] at hm
  rw [actualFaithfulScalar_point_label Z K A L₀ B i hLabel,←hm,hRead]

end
end XuGap
#print axioms XuGap.actualFaithfulScalar_point_label
#print axioms XuGap.actualFaithfulScalar_vacuum_fromOriginal


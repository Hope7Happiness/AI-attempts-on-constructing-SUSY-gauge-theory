import XuGap.ContinuumSector
import XuGap.HookWord

/-!
# Products of the actual compact smears and their common translation law

All products act on the same smooth submodule. The reversed product
in the bra needs no bounded extension to the full Hilbert space.
-/
noncomputable section
open Filter Topology Set
open scoped InnerProductSpace
namespace XuGap
variable {H ι : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] {R : UnitResolution H} (F : ContinuumFields R ι)

def ContinuumFields.operatorWord : List (F.fields univ) → Module.End ℂ R.smooth
  | [] => 1
  | A :: l => A.val.act * ContinuumFields.operatorWord l

def ContinuumFields.adjointWord : List (F.fields univ) → Module.End ℂ R.smooth
  | [] => 1
  | A :: l => ContinuumFields.adjointWord l * A.val.back

theorem ContinuumFields.word_apply (l : List (F.fields univ)) :
    F.operatorWord l F.vacuum = F.word l := by
  induction l with
  | nil => rfl
  | cons A l ih =>
    rw [operatorWord,Module.End.mul_apply,ih,word]

theorem ContinuumFields.word_adjoint (l : List (F.fields univ)) (u v : R.smooth) :
    ⟪(F.operatorWord l u : H),(v : H)⟫_ℂ = ⟪(u : H),(F.adjointWord l v : H)⟫_ℂ := by
  induction l generalizing v with
  | nil => rfl
  | cons A l ih =>
    rw [operatorWord,adjointWord,Module.End.mul_apply,Module.End.mul_apply,A.val.formal,ih]

theorem ContinuumFields.word_dense (h : F.cyclic) :
    Dense (↑(Submodule.span ℂ (range fun l => (F.word l : H))) : Set H) := by
  have hh := F.cyclic_hilbert h
  unfold generated at hh
  rw [Submodule.map_span,← range_comp] at hh
  exact hh

variable {D : TripleIndex → HookFn →ₗ[ℝ] Module.End ℂ R.smooth}

def ContinuumFields.compactLaw
    (D : TripleIndex → HookFn →ₗ[ℝ] Module.End ℂ R.smooth) : Prop :=
  ∀ i (f : SpaceTest), HasCompactSupport (⇑f : Momentum → ℂ) →
    TranslatesOn D F.susy.P (F.smear i f).act

theorem ContinuumFields.translate_word (h : F.compactLaw D) (l : List (F.fields univ)) :
    TranslatesOn D F.susy.P (F.operatorWord l) := by
  induction l with
  | nil => exact Eventually.of_forall fun _ _ => Commute.one_right _
  | cons A l ih =>
    obtain ⟨i,f,hf,_,he⟩ := A.property
    have ha : TranslatesOn D F.susy.P A.val.act := he.symm ▸ h i f hf
    filter_upwards [ha,ih] with t ht ht'
    intro j
    exact (ht j).mul_right (ht' j)

#print axioms XuGap.ContinuumFields.word_apply
#print axioms XuGap.ContinuumFields.word_adjoint
#print axioms XuGap.ContinuumFields.word_dense
#print axioms XuGap.ContinuumFields.translate_word

end XuGap

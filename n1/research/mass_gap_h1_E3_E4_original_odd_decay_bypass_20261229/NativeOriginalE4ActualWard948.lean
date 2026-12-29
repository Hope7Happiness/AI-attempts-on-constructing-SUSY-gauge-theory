import XuGap.ActualTaggedChartRepresents
import D4Bridge.ChartBracket
import XuGap.WardSpin

/-! Ordinary original compact Ward locality follows by actual phased
charge actions on the complete tagged field space, not a postulate. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1600000
variable {H W L : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] [AddCommGroup W] [Module ℂ W] [Group L]
  [TopologicalSpace L] {S : JointSpectrum H}
  (Z : ContinuumSector S L (Bool×W))
  (K : ActualOperators8Labels Z.fields) (A : ActualFreeFZAnchors Z.fields)
  (L₀ : ActualFreeLabelClosure Z.fields)
  (e : ActualFaithfulFieldSpace Z.fields K A≃ₗ[ℂ]W)
  (hRead : ∀ f p v,(actualFaithfulPointMultiplet Z.fields K A).smear f p v =
    (Z.fields.smear (p,e v) f.val).act)
  (hParity : ∀ i, Z.fields.parity i=i.1)
local notation "F" => actualFaithfulPointMultiplet Z.fields K A
local notation "C" => actualFaithfulChart Z K A L₀

include L₀ hRead hParity in
theorem nativeE4ActualWardLocality : WardLocality Z.fields := by
  intro z O i f hf hs
  rcases i with ⟨p,w⟩
  let v := e.symm w
  let u := (((F).Q 0 v + z • (F).Q 1 v) + ((F).bar 0 v + conj z • (F).bar 1 v))
  have h := spin_read C z p f v
  change descentPhase • gradedAction (Z.fields.susy.spin z) p ((C).readTest p f v) = (C).readTest (!p) f u at h
  rw [actualTaggedChart_readTest Z K A L₀ e hRead p v f hf,
    actualTaggedChart_readTest Z K A L₀ e hRead (!p) u f hf] at h
  rw [show e v=w from e.apply_symm_apply w] at h
  have ph : descentPhase≠0 := Complex.exp_ne_zero _
  have hdiff :
      gradedDiff (Z.fields.susy.spin z) (Z.fields.smear (p,w) f).act p =
        descentPhase⁻¹ • (Z.fields.smear (!p,e u) f).act := by
    have hA : gradedDiff (Z.fields.susy.spin z) (Z.fields.smear (p,w) f).act p =
        gradedAction (Z.fields.susy.spin z) p (Z.fields.smear (p,w) f).act := by
      cases p <;> rfl
    rw [hA,←h,inv_smul_smul₀ ph]
  rw [hParity,hdiff]
  apply Submodule.smul_mem
  apply Submodule.subset_span
  exact ⟨Z.fields.smear (!p,e u) f,⟨(!p,e u),f,hf,hs,rfl⟩,rfl⟩

#print axioms XuGap.NativeSchwartz.nativeE4ActualWardLocality
end XuGap.NativeSchwartz

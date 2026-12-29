import XuGap.ActualCommonMeasuredStressIdentify
import XuGap.ActualStressNormalizationFromOriginal
import XuGap.ActualTaggedChartRepresents
import D4Bridge.CurrentCartesian
import D4Bridge.EvenStress
import XuGap.DensityLine
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace
namespace XuGap.NativeSchwartz
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)
  (e:ActualFaithfulFieldSpace Z.fields K A≃ₗ[ℂ] W)
  (hRead:∀ t p v,(actualFaithfulPointMultiplet Z.fields K A).smear t p v=
    (Z.fields.smear (p,e v) t.val).act)
  (U:SpinStress W) {κ:ℝ}

omit [AddCommGroup W] [Module ℂ W] in
/-- Exact existing signed Pauli conservation of fzStress, used directly
rather than importing the larger current-measurement closure. -/
theorem actualFZStress_nativeConservation (κ:ℝ):(actualFaithfulPointMultiplet Z.fields K A).stressConserved (fzStress (actualFaithfulPointMultiplet Z.fields K A) κ):=by
  intro j
  have e₀ (k:HookIdx) (v:ActualFaithfulFieldSpace Z.fields K A):
      (actualFaithfulPointMultiplet Z.fields K A).axisEnd k v=currentPartial (actualFaithfulPointMultiplet Z.fields K A) k v:=(actualFaithfulPointMultiplet Z.fields K A).axis_eval _ _
  simp only [upperStress,map_smul,e₀,Complex.ofReal_mul,mul_smul,←Finset.smul_sum,
    current_conservation (actualFaithfulPointMultiplet Z.fields K A) κ j,smul_zero]

omit [AddCommGroup W] [Module ℂ W] in
theorem actualFZStress_upperEven (j k:HookIdx):
    SingleParity (actualFaithfulPointMultiplet Z.fields K A) false (upperStress (fzStress (actualFaithfulPointMultiplet Z.fields K A) κ) j k):=by
  intro f
  have h (x y:SpinSlot):(actualFaithfulPointMultiplet Z.fields K A).smear f true (fzStress (actualFaithfulPointMultiplet Z.fields K A) κ x y)=0:=fz_even (actualFaithfulPointMultiplet Z.fields K A) κ f x y
  simp only [Bool.not_false,upperStress,readTwo,map_smul,pauliRead_map,h,pauliRead_zero,smul_zero]

include hRead in
theorem actualFZStress_originalMatch (he:fzStress (actualFaithfulPointMultiplet Z.fields K A) κ=actualPullSpinStress e U) (j k:HookIdx):
    (actualFaithfulChart Z K A L₀).represents (false,upperStress U j k) (upperStress (fzStress (actualFaithfulPointMultiplet Z.fields K A) κ) j k):=by
  have h:=actualTaggedChart_evenRepresents Z K A L₀ e hRead
    (upperStress (fzStress (actualFaithfulPointMultiplet Z.fields K A) κ) j k) (actualFZStress_upperEven Z K A (κ:=κ) j k)
  have hh:e (upperStress (fzStress (actualFaithfulPointMultiplet Z.fields K A) κ) j k)=upperStress U j k:=by
    rw [he,actualPullSpinStress_upper]
  rwa [hh] at h

include hRead in
theorem actualFZStress_originalNormalization
    (he:fzStress (actualFaithfulPointMultiplet Z.fields K A) κ=actualPullSpinStress e U)
    (hWard:ActualOriginalStressWard (Z:=Z) (fun j=>(false,upperStress U j 0))):
    StressNormalization (actualFaithfulChart Z K A L₀) (fzStress (actualFaithfulPointMultiplet Z.fields K A) κ):=
  actualStressNormalization_fromOriginal (actualFaithfulChart Z K A L₀) (fzStress (actualFaithfulPointMultiplet Z.fields K A) κ) (fun j=>(false,upperStress U j 0))
    (fun x y t=>fz_even (actualFaithfulPointMultiplet Z.fields K A) κ t x y)
    (actualFZStress_nativeConservation Z K A κ)
    (fun j=>actualFZStress_originalMatch Z K A L₀ e hRead U he j 0) hWard

#print axioms XuGap.NativeSchwartz.actualFZStress_nativeConservation
#print axioms XuGap.NativeSchwartz.actualFZStress_upperEven
#print axioms XuGap.NativeSchwartz.actualFZStress_originalMatch
#print axioms XuGap.NativeSchwartz.actualFZStress_originalNormalization
end XuGap.NativeSchwartz

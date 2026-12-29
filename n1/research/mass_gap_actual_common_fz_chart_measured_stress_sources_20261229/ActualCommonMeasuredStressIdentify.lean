import XuGap.ActualCommonMeasuredStressBlocks
import XuGap.ActualFaithfulChart
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ContDiff SchwartzMap
namespace XuGap.NativeSchwartz
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)
  (e:ActualFaithfulFieldSpace Z.fields K A≃ₗ[ℂ] W)
variable (Q bar:Fin 2→Module.End ℂ W) (D:Fin 2→Fin 2→Module.End ℂ W)
  (J:Fin 2→Fin 2→W)
  (hQ:∀ i v,e ((actualFaithfulPointMultiplet Z.fields K A).Q i v)=Q i (e v))
  (hb:∀ i v,e ((actualFaithfulPointMultiplet Z.fields K A).bar i v)=bar i (e v))
  (hd:∀ i j v,e ((actualFaithfulPointMultiplet Z.fields K A).deriv i j v)=D i j (e v))
  (hJ:∀ i j,e ((actualFaithfulPointMultiplet Z.fields K A).J i j)=J i j)
  (U:SpinStress W) {κ:ℝ}

/-- Full measured common FZ source, not just an equal-dotted slice.
The phase-normalized actions Q,bar and the common mixed derivative
are the same as those registered through the faithful quotient. -/
def ActualCommonFullStressBlocks:Prop:=
  (∀ x y,U x y=U y x) ∧
  (∀ i k,(Complex.I*κ:ℂ) • U (i,0) (k,0)=
    (1/2:ℂ) • ((Q k (bar 0 (J i 0))-D k 0 (J i 0))+
      (Q i (bar 0 (J k 0))-D i 0 (J k 0)))) ∧
  (∀ i k,(Complex.I*κ:ℂ) • U (i,0) (k,1)=
    actualCommonStressMixed Q bar D J i k-spinEpsilon i k •
      ((2:ℂ) • (actualCommonStressMixed Q bar D J 0 1-actualCommonStressMixed Q bar D J 1 0))) ∧
  (∀ i k,(Complex.I*κ:ℂ) • U (i,1) (k,1)=
    (1/2:ℂ) • ((Q k (bar 1 (J i 1))-D k 1 (J i 1))+
      (Q i (bar 1 (J k 1))-D i 1 (J k 1))))

include hQ hb hd hJ in
theorem actualCommonFullStress_identify (hk:κ≠0)
    (h:ActualCommonFullStressBlocks Q bar D J U (κ:=κ)):
    fzStress (actualFaithfulPointMultiplet Z.fields K A) κ=actualPullSpinStress e U:=by
  apply actualFzStress_from_fullOriginalBlocks (U:=actualPullSpinStress e U) hk
  · intro x y
    exact congrArg e.symm (h.1 x y)
  · intro i k
    apply e.injective
    rw [map_smul,actualPullSpinStress,LinearEquiv.apply_symm_apply]
    rw [actualCommonStress_pp_read e (actualFaithfulPointMultiplet Z.fields K A).fields Q bar D J hQ (hb 0) (fun a=>hd a 0) (fun a=>hJ a 0)]
    exact h.2.1 i k
  · intro i k
    apply e.injective
    rw [map_smul,actualPullSpinStress,LinearEquiv.apply_symm_apply]
    rw [actualCommonStress_pm_read e (actualFaithfulPointMultiplet Z.fields K A).fields Q bar D J hQ (hb 1) (hb 0)
      (fun a=>hd a 0) (fun a=>hd a 1) (fun a=>hJ a 0) (fun a=>hJ a 1)]
    exact h.2.2.1 i k
  · intro i k
    apply e.injective
    rw [map_smul,actualPullSpinStress,LinearEquiv.apply_symm_apply]
    rw [actualCommonStress_mm_read e (actualFaithfulPointMultiplet Z.fields K A).fields Q bar D J hQ (hb 1) (fun a=>hd a 1) (fun a=>hJ a 1)]
    exact h.2.2.2 i k


#print axioms XuGap.NativeSchwartz.actualCommonFullStress_identify
end XuGap.NativeSchwartz

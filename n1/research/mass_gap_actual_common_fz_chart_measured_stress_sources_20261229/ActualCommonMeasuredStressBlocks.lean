import XuGap.ActualMeasuredFZStressBlocks
import XuGap.StressEntry
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ContDiff
namespace XuGap.NativeSchwartz
variable {V W:Type} [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W]
  (e:V≃ₗ[ℂ]W) (U:SpinStress W)

def actualPullSpinStress:SpinStress V:=fun x y=>e.symm (U x y)

theorem actualPullSpinStress_upper (j k:Fin 4):
    e (upperStress (actualPullSpinStress e U) j k)=upperStress U j k:=by
  change e.toLinearMap (upperStress (actualPullSpinStress e U) j k)=upperStress U j k
  simp only [upperStress,map_smul,readTwo,pauliRead_map]
  simp only [actualPullSpinStress,LinearEquiv.coe_coe,LinearEquiv.apply_symm_apply]

variable (R:RotationFields V) (Q qbar:Fin 2→Module.End ℂ W)
  (D:Fin 2→Fin 2→Module.End ℂ W) (J:Fin 2→Fin 2→W)
  (hQ:∀ i v,e (R.Q i v)=Q i (e v))
  (hq:∀ v,e (R.q v)=qbar 1 (e v))
  (hq':∀ v,e (R.q' v)=qbar 0 (e v))
  (hp:∀ i v,e (R.p i v)=D i 0 (e v))
  (hd:∀ i v,e (R.d i v)=D i 1 (e v))
  (hj:∀ i,e (R.j i)=J i 0)
  (hl:∀ i,e (R.l i)=J i 1)

def actualCommonStressMixed (i k:Fin 2):W:=
  (1/2:ℂ) • ((Q k (qbar 1 (J i 0))-D k 1 (J i 0))+
    (Q i (qbar 0 (J k 1))-D i 0 (J k 1)))

include hQ hq hq' hp hd hj hl in
theorem actualCommonStress_mixed_read (i k:Fin 2):
    e (R.mixed i k)=actualCommonStressMixed Q qbar D J i k:=by
  simp only [RotationFields.mixed,actualCommonStressMixed,map_smul,map_add,map_sub,hQ,hq,hq',hp,hd,hj,hl]

include hQ hq' hp hj in
theorem actualCommonStress_pp_read (i k:Fin 2):
    e (R.Tpp i k)=(1/2:ℂ) • ((Q k (qbar 0 (J i 0))-D k 0 (J i 0))+
      (Q i (qbar 0 (J k 0))-D i 0 (J k 0))):=by
  simp only [RotationFields.Tpp,RotationFields.A,map_smul,map_add,map_sub,hQ,hq',hp,hj]

include hQ hq hd hl in
theorem actualCommonStress_mm_read (i k:Fin 2):
    e (R.Tmm i k)=(1/2:ℂ) • ((Q k (qbar 1 (J i 1))-D k 1 (J i 1))+
      (Q i (qbar 1 (J k 1))-D i 1 (J k 1))):=by
  simp only [RotationFields.Tmm,map_smul,map_add,map_sub,hQ,hq,hd,hl]

include hQ hq hq' hp hd hj hl in
theorem actualCommonStress_pm_read (i k:Fin 2):
    e (R.Tpm i k)=actualCommonStressMixed Q qbar D J i k-
      spinEpsilon i k • ((2:ℂ) • (actualCommonStressMixed Q qbar D J 0 1-
        actualCommonStressMixed Q qbar D J 1 0)):=by
  simp only [RotationFields.Tpm,RotationFields.metricTrace,map_smul,map_sub,
    actualCommonStress_mixed_read e R Q qbar D J hQ hq hq' hp hd hj hl]

#print axioms XuGap.NativeSchwartz.actualPullSpinStress_upper
#print axioms XuGap.NativeSchwartz.actualCommonStress_mixed_read
#print axioms XuGap.NativeSchwartz.actualCommonStress_pp_read
#print axioms XuGap.NativeSchwartz.actualCommonStress_mm_read
#print axioms XuGap.NativeSchwartz.actualCommonStress_pm_read
end XuGap.NativeSchwartz

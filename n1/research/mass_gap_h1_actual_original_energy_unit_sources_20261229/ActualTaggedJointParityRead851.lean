import XuGap.ActualTaggedCommonEquivWard
import XuGap.ActualCommonParityProject

noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap
set_option maxHeartbeats 1000000
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] [MeasurableSpace L]
  {S:JointSpectrum H} (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (reader:OriginalRealCompactTest→Bool→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (read:∀ f p w,reader f p w=(Z.fields.smear (p,w) f.val).act)
  (hTag:∀ i,Z.fields.parity i=i.1)
  (π:Bool→Module.End ℂ W)
  (hSum:∀ w,π false w+π true w=w)
  (hProj:∀ f p t w,reader f t (π p w)=if p=t then reader f t w else 0)
  (detect:∀ w:W,(∀ f t,reader f t w=0)→w=0)
local notation "E" => actualTaggedCommonEquiv Z K A reader read hTag π hSum hProj detect
local notation "V0" => ActualFaithfulFieldSpace Z.fields K A
local notation "F0" => actualFaithfulPointMultiplet Z.fields K A
variable (Γ:Module.End ℂ W) (hΓ:Γ*Γ=1)
  (Rall:OriginalRealCompactTest→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (hReader:∀ f p,reader f p=actualCommonTaggedRead Γ Rall f p)

include hReader in
omit [MeasurableSpace L] in
theorem actualTaggedJointParity_read (f:OriginalRealCompactTest) (p:Bool) (v:V0):
    (F0).smear f p v=actualCommonTaggedRead Γ Rall f p (E v) := by

  exact (actualTaggedCommonEquiv_smear Z K A reader read hTag π hSum hProj detect f p v).trans
    (((read f p (E v)).symm).trans (congrArg (fun z:W→ₗ[ℂ]Module.End ℂ S.resolution.smooth=>z (E v)) (hReader f p)))
#print axioms XuGap.actualTaggedJointParity_read
end XuGap

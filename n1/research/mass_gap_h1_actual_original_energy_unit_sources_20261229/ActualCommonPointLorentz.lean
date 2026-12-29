import XuGap.NativeCommonPointLorentz947
import XuGap.ActualCommonChartCovarianceFromMix
import XuGap.ActualTaggedCoreChargeIntertwines

/-! Same original normalized tagged quotient. Field form covariance is
obtained from the literal primary field mix, and physical core charge
covariance from the actual compact Ward on the common smooth graph.
The descent phase is retained on the labeled point multiplet. -/
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] [MeasurableSpace L]
  {S:JointSpectrum H} (Z:ContinuumSector S L (Bool×W))
  (K:ActualOperators8Labels Z.fields) (A:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)
  (reader:OriginalRealCompactTest→Bool→W→ₗ[ℂ]Module.End ℂ S.resolution.smooth)
  (read:∀ f p w,reader f p w=(Z.fields.smear (p,w) f.val).act)
  (e:ActualFaithfulFieldSpace Z.fields K A≃ₗ[ℂ]W)
  (a:L→*Module.End ℂ W)
  (hMix:∀ g p w,(Z.mix g (p,w)).sum (fun j c=>c•j.2)=a g w)
  (hParity:∀ g p w j,j∈(Z.mix g (p,w)).support→j.1=p)
  (hRead:∀ t p v,(actualFaithfulPointMultiplet Z.fields K A).smear t p v=
    (Z.fields.smear (p,e v) t.val).act)
  (B:SpinKinematics Z.action)
  (q bar:Fin 2→Module.End ℂ W) (J:Fin 2→Fin 2→W)
  (hTag:∀ i,Z.fields.parity i=i.1)
  (hq:∀ i p w,K.qLabel i (p,w)=(!p,q i w))
  (hQ:∀ i v,e ((actualFaithfulPointMultiplet Z.fields K A).Q i v)=(descentPhase•q i) (e v))
  (hBar:∀ i v,e ((actualFaithfulPointMultiplet Z.fields K A).bar i v)=(descentPhase•bar i) (e v))
  (hJ:∀ i j,e ((actualFaithfulPointMultiplet Z.fields K A).J i j)=J i j)
  (hAxial:∀ g u d,a g (commonAxial J u d)=commonAxial J (B.matrix g u) (dottedMap (B.matrix g) d))
  (hLeft:∀ g u w,a g (spinEval u q w)=spinEval (B.matrix g u) q (a g w))
  (hRight:∀ g u w,a g (spinEval u bar w)=spinEval (dottedMap (B.matrix g) u) bar (a g w))

theorem commonPolar_phase (z:ℂ) (q:Fin 2→Module.End ℂ W) (u:WeylPair) (w:W) :
    commonPolar (fun i=>z•q i) u w = z•spinEval u q w := by
  simp only [commonPolar,spinEval,LinearMap.add_apply,LinearMap.smul_apply,smul_add,smul_smul]
  rw [mul_comm (u 0) z,mul_comm (u 1) z]

def actualCommonPointLorentz (hc:Z.fields.cyclic) :
    PointLorentz (actualFaithfulChart Z K A L₀) B :=
  let C:=actualFaithfulChart Z K A L₀
  PointLorentz.fromFaithfulCommon C B e a (fun i=>descentPhase•q i) (fun i=>descentPhase•bar i) J
    hQ hBar hJ
    (fun g w u v=>by
      change (Z.fields.form (C.label false (e.symm w))).read 0 u v+
        (Z.fields.form (C.label true (e.symm w))).read 0 u v =
        (Z.fields.form (C.label false (e.symm (a g w)))).read 0 (Z.action.transform g u) (Z.action.transform g v)+
        (Z.fields.form (C.label true (e.symm (a g w)))).read 0 (Z.action.transform g u) (Z.action.transform g v)
      have h:=actualCommonChart_covariance_fromMix Z reader read a hMix hParity K A L₀ e
        (commonPullAction e a) (commonPullAction_read e a) hRead g (e.symm w) u v
      simpa [C, commonPullAction, commonPullEnd] using h)
    hAxial
    (fun g u w=>by simp only [commonPolar_phase,map_smul,hLeft])
    (fun g u w=>by simp only [commonPolar_phase,map_smul,hRight])
    (fun g u v=>actualTaggedCoreCharge_intertwines Z K reader read a hMix hParity hTag q hq
      g u (B.matrix g u) (hLeft g u) hc v)

#print axioms XuGap.commonPolar_phase
#print axioms XuGap.actualCommonPointLorentz
end XuGap

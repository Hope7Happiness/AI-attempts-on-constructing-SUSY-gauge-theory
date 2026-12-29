import XuGap.ActualFZStressOriginalNormalization
import XuGap.ActualFaithfulChartReality
import XuGap.ActualFaithfulChartAllTests
import XuGap.ActualContinuumSmearShift
import D4Bridge.ChartBracket
import D4Bridge.CurrentReality
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace SchwartzMap
namespace XuGap.NativeSchwartz
variable {V τ:Type} [AddCommGroup V] [Module ℂ V]
  {H:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {L ι:Type} [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  {Z:ContinuumSector S L ι} {F:PointMultiplet Z.fields.susy V τ}
  (C:MultipletChart Z F)

/-- All charge, grade, translated test and normalized physical stress
counterparts on ONE H1 sector and ONE common faithful chart.
No independently chosen P/Q or momentum limit. -/
structure ActualNormalizedChart (κ:ℝ) (M:V→ₛₗ[starRingEnd ℂ]V):Prop where
  nonzero : κ≠0
  real : C.realTests
  all : C.allTests
  names : C.exhausts
  labelParity : ∀ p v,Z.fields.parity (C.label p v)=p
  momentum : ∀ j,IsTranslationGenerator S j (Z.fields.susy.P j)
  grade : ∀ x,Commute Z.fields.grade.sign (S.U x)
  chargeMove : ∀ i x v,Z.fields.susy.Q i (S.translate x v)=S.translate x (Z.fields.susy.Q i v)
  chargeAdjMove : ∀ i x v,Z.fields.susy.bar i (S.translate x v)=S.translate x (Z.fields.susy.bar i v)
  qRead : ∀ p f i v,C.readTest (!p) f (F.Q i v)=
    Z.fields.susy.undotted i p (C.readTest p f v)
  barRead : ∀ p f i v,C.readTest (!p) f (F.bar i v)=
    Z.fields.susy.dotted i p (C.readTest p f v)
  dRead : ∀ p f i j v,C.readTest p f (F.deriv i j v)=
    Z.fields.susy.deriv i j (C.readTest p f v)
  parityRead : ∀ p (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ) → ∀ v,
    Z.fields.grade.core * C.readTest p f v * Z.fields.grade.core =
      if p then -C.readTest p f v else C.readTest p f v
  moveRead : ∀ p (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ) → ∀ v y,
    C.readTest p (actualTestShift y f) v=S.shiftCore y (C.readTest p f v)
  dagger : FieldDagger F M
  stressReal : ∀ x y,M (fzStress F κ x y)=fzStress F κ x.swap y.swap
  stressIdentity : F.rightHook.StressIdentity (fzStress F κ) (Complex.I*κ)
  norm : StressNormalization C (fzStress F κ)

theorem actualNormalizedChart_of_stress {κ:ℝ} {M:V→ₛₗ[starRingEnd ℂ]V}
    (hk:κ≠0) (real:C.realTests) (all:C.allTests) (names:C.exhausts)
    (label:∀ p v,Z.fields.parity (C.label p v)=p)
    (dagger:FieldDagger F M) (norm:StressNormalization C (fzStress F κ)):ActualNormalizedChart C κ M where
  nonzero:=hk
  real:=real
  all:=all
  names:=names
  labelParity:=label
  momentum:=Z.generators
  grade:=Z.grading
  chargeMove:=Z.charge
  chargeAdjMove:=Z.chargeAdj
  qRead p f i v:=(read_pair_Q C p v f i).1
  barRead p f i v:=(read_pair_Q C p v f i).2
  dRead p f i j v:=by
    simp only [MultipletChart.readTest,LinearMap.add_apply,LinearMap.smul_apply,F.hd,map_add,map_smul]
  parityRead:=by
    intro p f hf v
    rw [show C.readTest p f v=(Z.fields.smear (C.label p v) f).act from C.sample f hf p v]
    rw [CoreField.grade_twice _ (Z.fields.odd_even _ f),label]
  moveRead p f hf v y:=by
    rw [show C.readTest p (actualTestShift y f) v=
      (Z.fields.smear (C.label p v) (actualTestShift y f)).act from
        C.sample _ (actualTestShift_compact f hf y) p v,
      show C.readTest p f v=(Z.fields.smear (C.label p v) f).act from C.sample f hf p v]
    exact actualContinuumSmear_shift Z _ f hf y
  dagger:=dagger
  stressReal:=fz_dagger dagger κ
  stressIdentity:=fz_identity F hk
  norm:=norm

variable (Z) (ZK:ActualOperators8Labels Z.fields) (ZA:ActualFreeFZAnchors Z.fields)
  (L₀:ActualFreeLabelClosure Z.fields)

/-- For the actual original faithful chart, all three coverage clauses and
label parity are derived from the exact original compact sample itself. -/
theorem actualFaithfulNormalizedChart {κ:ℝ}
    {M:ActualFaithfulFieldSpace Z.fields ZK ZA→ₛₗ[starRingEnd ℂ]
      ActualFaithfulFieldSpace Z.fields ZK ZA}
    (hk:κ≠0) (dagger:FieldDagger (actualFaithfulPointMultiplet Z.fields ZK ZA) M)
    (norm:StressNormalization (actualFaithfulChart Z ZK ZA L₀) (fzStress (actualFaithfulPointMultiplet Z.fields ZK ZA) κ)):
    ActualNormalizedChart (actualFaithfulChart Z ZK ZA L₀) κ M:=
  actualNormalizedChart_of_stress (actualFaithfulChart Z ZK ZA L₀) hk
    (actualFaithfulChart_realTests Z ZK ZA L₀)
    (actualFaithfulChart_allTests Z ZK ZA L₀)
    (actualFaithfulChart_exhausts Z ZK ZA L₀)
    (fun p v=>L₀.parity p (actualFaithfulRep Z ZK ZA v)) dagger norm

#print axioms XuGap.NativeSchwartz.actualNormalizedChart_of_stress
#print axioms XuGap.NativeSchwartz.actualFaithfulNormalizedChart
end XuGap.NativeSchwartz

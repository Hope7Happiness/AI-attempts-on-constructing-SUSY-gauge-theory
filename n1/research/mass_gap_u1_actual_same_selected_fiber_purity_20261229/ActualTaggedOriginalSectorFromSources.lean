import XuGap.ActualTaggedOriginalSector
import XuGap.ActualOriginalGraphCyclic
import XuGap.ActualTranslationGeneratorFromDerivative
import XuGap.ActualPresectorChargeMove
import XuGap.ActualPresectorGradeCenter
import XuGap.ActualPresectorVacuum
noncomputable section
open Filter Topology Set
open scoped InnerProductSpace
namespace XuGap
variable {H W L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  (F:ContinuumFields S.resolution (Bool×W)) (A:LorentzAction S L)
  (a:L→*Module.End ℂ W)

/-- Construct the same original selected continuum sector directly from
its Hilbert cyclic compact word representation, original raw Stone
generators, and literal original translation/Lorentz compact covariance.
In particular there is no separate graph-cyclicity, point covariance,
translation-charge covariance, or physical grading matching premise. -/
def actualTaggedOriginalSector_fromSources
    (hDense:Dense (↑(F.generated.map S.resolution.smooth.subtype):Set H))
    (hVac:∀ t:ℝ,S.U (t•coordinateAxis 0) F.vacuum=F.vacuum)
    (hInv:∀ v:H,(∀ x:Momentum,S.U (splitPosition x) v=v)→
      v∈Submodule.span ℂ ({(F.vacuum:H)}:Set H))
    (fixed:∀ g,(A.motion g).W F.vacuum=F.vacuum)
    (hGen:∀ j,∀ v:S.resolution.smooth,HasDerivAt (fun t:ℝ=>S.U (t•coordinateAxis j) v)
      (Complex.I • (F.susy.P j v:H)) 0)
    (z:L) (hCenter:∀ g:L,z*g=g*z)
    (hPosition:∀ x:Momentum,A.position z x=x)
    (hCenterAtom:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
      ∀ v:S.resolution.smooth,
        (A.motion z).W ((F.smear i f).act v:H)=
          if F.parity i then -((F.smear i f).act (A.transform z v):H)
          else ((F.smear i f).act (A.transform z v):H))
    (hTrans:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
      ∀ (y:Momentum) (v:S.resolution.smooth),
        S.translate y ((F.smear i f).act v)=
          (F.smear i (actualTestShift y f)).act (S.translate y v))
    (hCov:∀ g i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→∀ v:S.resolution.smooth,
      A.transform g ((F.smear i f).act v)=
        (F.smear (i.1,a g i.2) (actualShapePush (A.position g) f)).act (A.transform g v)):
    ContinuumSector S L (Bool×W):=
  let gen:=fun j=>actualTranslationGenerator_of_derivative S j (F.susy.P j) (hGen j)
  let ground:=actualPresector_ground_of_fixed S (F.susy.P 0) (gen 0) F.vacuum hVac
  let r:=IsTranslationGenerator.cutoff (gen 0)
  actualTaggedOriginalSector F A a
    (actualGraphCyclic_from_originalHilbert F ground hTrans hDense)
    ground
    (actualPresector_unique_from_invariantSpan S F.vacuum F.normalized hInv)
    fixed gen
    (actualPresectorGrade_move F A z (fixed z) hCenterAtom hDense hPosition)
    (actualPresectorGrade_lorentz F A z (fixed z) hCenterAtom hDense hCenter)
    (actualPresectorQ_move S F.susy r gen)
    (actualPresectorBar_move S F.susy r gen)
    hTrans hCov
#print axioms XuGap.actualTaggedOriginalSector_fromSources
end XuGap

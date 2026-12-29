import XuGap.ActualPrimaryBareFiber
import XuGap.ActualPrimarySameFiber
noncomputable section
open MeasureTheory Filter Topology Set
namespace XuGap
variable {I W L:Type} [MeasurableSpace I]
  [AddCommGroup W] [Module ℂ W] [Group L] [TopologicalSpace L]
  (μ:Measure I)
  (H:I→Type) [∀ l,NormedAddCommGroup (H l)] [∀ l,InnerProductSpace ℂ (H l)]
  [∀ l,CompleteSpace (H l)]
  (S:∀ l,JointSpectrum (H l))
  (F:∀ l,ContinuumFields (S l).resolution (Bool×W))
  (T:∀ l,ActualOriginalPoincareFiber (L:=L) (S l))
  (a:L→*Module.End ℂ W) (z:L)
  (w:∀ l,ℕ→List ((F l).fields univ))

/-- The actual original countable compact word roster and common Eq12
supply rank-one, Hilbert density and scalar field commutant. Native
hGood is derived, not postulated. Original direct-integral realization,
global Eq12 and fiberwise actual word totality are still source inputs. -/
theorem actualPrimaryEq12SameFiber_good
    (c:ℕ→I→ℂ)
    (hBare:∀ᵐ l ∂μ,ActualPrimaryBareFiber (F l) (T l) a z)
    (hDense:∀ᵐ l ∂μ,Dense (↑(Submodule.span ℂ
      (range (fun n=>((F l).word (w l n):H l)))):Set (H l)))
    (hEq:∀ n,∀ᵐ l ∂μ,(S l).cut 0 ((F l).word (w l n):H l)=c n l•((F l).vacuum:H l)):
    ∀ᵐ l ∂μ,ActualSelectedFiberSource (F l) (T l).action a z:=by
  have hRank:=actualSectorsRankOneAE μ H S (fun l=>((F l).vacuum:H l))
    (fun l n=>((F l).word (w l n):H l)) c hDense hEq
  filter_upwards [hBare,hDense,hRank] with l hB hD hR
  have hR':∀ v:H l,(∀ x:Momentum,(S l).U (splitPosition x) v=v)→
      v∈Submodule.span ℂ ({((F l).vacuum:H l)}:Set (H l)):=by
    intro v hv
    apply hR v
    intro x
    simpa only [actualJointMeasure_splitVector] using hv (jointVector x)
  exact (hB.rankOne (actualOriginalWordCountable_dense (F l) (w l) hD) hR').good

variable [IsProbabilityMeasure μ]
theorem actualPrimaryEq12SelectSameFiber
    (c:ℕ→I→ℂ)
    (hBare:∀ᵐ l ∂μ,ActualPrimaryBareFiber (F l) (T l) a z)
    (hDense:∀ᵐ l ∂μ,Dense (↑(Submodule.span ℂ
      (range (fun n=>((F l).word (w l n):H l)))):Set (H l)))
    (hEq:∀ n,∀ᵐ l ∂μ,(S l).cut 0 ((F l).word (w l n):H l)=c n l•((F l).vacuum:H l))
    (P:I→Prop) (hP:∀ᵐ l ∂μ,P l):
    ∃ l,∃ Zl:ContinuumSector (S l) L (Bool×W),
      Zl.fields=F l ∧
      (∀ g:L,(Zl.action.motion g).W=(T l).W g) ∧
      (∀ g:L,Zl.action.momentum g=(T l).G g) ∧
      (∀ g:L,Zl.action.position g=(T l).P g) ∧ P l ∧
      (∃ v:(S l).resolution.smooth,v≠0∧Zl.fields.grade.core v=-v) ∧
      (∀ X:H l→L[ℂ]H l,GraphComm (S l).resolution.dense (Zl.fields.fields univ) X→
        ∃ c:ℂ,X=c•1):=by
  obtain ⟨l,Zl,hF,hA,hP,hOdd,hPure⟩:=
    actualSelectFiberSameMeasure μ H S F (fun l=>(T l).action) a z
      (actualPrimaryEq12SameFiber_good μ H S F T a z w c hBare hDense hEq) P hP
  refine ⟨l,Zl,hF,?_,?_,?_,hP,hOdd,hPure⟩
  · intro g
    rw [hA,(T l).sameW]
  · intro g
    rw [hA,(T l).sameG]
  · intro g
    rw [hA,(T l).sameP]

#print axioms XuGap.actualPrimaryEq12SameFiber_good
#print axioms XuGap.actualPrimaryEq12SelectSameFiber
end XuGap

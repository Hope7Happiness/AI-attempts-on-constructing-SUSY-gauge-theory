import XuGap.ActualFarGridScalarLimit
import XuGap.FourGenerators
noncomputable section
open Filter Topology MeasureTheory Finset
open scoped InnerProductSpace
namespace XuGap

def actualFarShift (n:ℕ):FourMomentum:=
  (3*((n:ℝ)+1))•coordinateAxis 1
def actualFarPoint (n:ℕ) (j:Fin 4→Fin (actualFarN n)):FourMomentum:=
  actualFarShift n+∑ a:Fin 4,(((j a:ℕ):ℝ)/((n:ℝ)+1))•coordinateAxis a

def actualFarSymbol (n:ℕ) (p:FourMomentum):ℂ:=
  translationWave (actualFarShift n) p*∏ a:Fin 4,actualFarMean n (component a p)

def actualZeroMomentumSymbol (p:FourMomentum):ℂ:=if p=0 then 1 else 0


theorem actualFarSymbol_bound (n:ℕ) (p:FourMomentum):‖actualFarSymbol n p‖≤1:=by
  rw [actualFarSymbol,norm_mul,translationWave_norm,one_mul,norm_prod]
  exact Finset.prod_le_one (fun i _=>norm_nonneg _) (fun i _=>actualFarMean_norm _ _)

theorem actualZeroMomentumSymbol_bounded:BoundedSymbol actualZeroMomentumSymbol:=by
  refine ⟨Measurable.ite (measurableSet_singleton 0) measurable_const measurable_const,1,?_⟩
  intro p
  unfold actualZeroMomentumSymbol
  split <;> simp

theorem actualFarComponent_detect (p:FourMomentum) (h:∀ a:Fin 4,component a p=0):p=0:=by
  apply Prod.ext
  · exact (component_zero p).symm.trans (h 0)
  · ext j
    exact (component_succ j p).symm.trans (h j.succ)

#print axioms XuGap.actualFarSymbol_bound
#print axioms XuGap.actualZeroMomentumSymbol_bounded
#print axioms XuGap.actualFarComponent_detect
end XuGap

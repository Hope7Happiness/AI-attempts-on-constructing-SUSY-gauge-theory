import XuGap.ActualGraphPlateau
import XuGap.ActualRiemannSymbolLimit
noncomputable section
open Filter Topology MeasureTheory
namespace XuGap

def actualGraphRiemannTest (K:ℕ):TimeTest:=timeDilate timeLow ((K:ℝ)+1)

def actualGraphRiemannSymbol (K n:ℕ):FourMomentum→ℂ:=
  actualFiniteTimeSymbol (actualRiemannNumber n)
    (actualRiemannCoeff (actualGraphRiemannTest K) n) (actualRiemannTime n)

theorem actualGraphRiemann_bounded (K n:ℕ):BoundedSymbol (actualGraphRiemannSymbol K n):=
  actualFiniteTimeSymbol_bounded (actualRiemannNumber n)
    (actualRiemannCoeff (actualGraphRiemannTest K) n) (actualRiemannTime n)

theorem actualGraphRiemann_limit (K:ℕ) (p:FourMomentum):
    Tendsto (fun n:ℕ=>actualGraphRiemannSymbol K n p) atTop
      (𝓝 (actualGraphPlateau ((K:ℝ)+1) p)):=by
  have hk:0<(K:ℝ)+1:=by positivity
  have hf:timeFreq (actualGraphRiemannTest K) p.1=actualGraphPlateau ((K:ℝ)+1) p:=
    actualGraphPlateau_freq (K:=(K:ℝ)+1) hk p
  rw [←hf]
  exact actualRiemannSymbol_tendsto (actualGraphRiemannTest K) p

def actualGraphRiemannError (K:ℕ):ℝ:=(∫ t:ℝ,‖actualGraphRiemannTest K t‖)+1

theorem actualGraphRiemannError_nonneg (K:ℕ):0≤actualGraphRiemannError K:=by
  unfold actualGraphRiemannError
  positivity

theorem actualGraphRiemannError_bound (K n:ℕ) (p:FourMomentum):
    ‖actualGraphRiemannSymbol K n p-actualGraphPlateau ((K:ℝ)+1) p‖≤
      actualGraphRiemannError K:=by
  have ha:‖actualGraphRiemannSymbol K n p‖≤∫ t:ℝ,‖actualGraphRiemannTest K t‖:=
    actualRiemannSymbol_uniform (actualGraphRiemannTest K) n p
  have hb:‖actualGraphPlateau ((K:ℝ)+1) p‖≤1:=actualGraphPlateau_unit ((K:ℝ)+1) p
  exact (norm_sub_le _ _).trans (add_le_add ha hb)

#print axioms XuGap.actualGraphRiemann_bounded
#print axioms XuGap.actualGraphRiemann_limit
#print axioms XuGap.actualGraphRiemannError_nonneg
#print axioms XuGap.actualGraphRiemannError_bound
end XuGap

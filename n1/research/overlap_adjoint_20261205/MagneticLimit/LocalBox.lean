import CellEssential

/-!
# Continuum pair on the unit test and the exact partition into smooth mesh profiles
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators
set_option maxHeartbeats 1200000
set_option maxRecDepth 4000

open Finset
open XuGap.ActualFiniteSU2OverlapU01 (Config Site Op Slot SU2 advance coord)
open XuGap.ActualMagneticSignedPaths (Step stepVector opposite stepVector_opposite opposite_opposite)
open XuGap.ActualNativeTorusWeight (torusShift torusShift_add torusShift_zero)
open XuGap.ActualNativeSpinColorLift
open XuGap.ActualMagneticPathTransport (displacement)
open XuGap.ActualNativeFinitePath (gridPath)
open XuGap.ActualNativeHaarWeights (Index indexLength)
open XuGap.MagneticSpin947 (Spin)
open XuGap.ActualNativeBandKernel (KOp KOp_weighted_summable KOp_weighted_uniform)
variable {n : ℕ} [NeZero n] {A : Config n} {δ D B C r : ℝ} {u v : Fields n}
open XuGap.NativePTransitions947 (Vec)
open XuGap.MagneticMixedDerivatives947 (e)
variable {m : ℕ} [NeZero m] {ε : ℝ}
open Module Submodule
variable {s : Selection} {K : ℕ} {F : Op n} {G : Op (n*m)}
open MeasureTheory Filter Topology
open XuGap.NativeGridCells947 (Position corner gridCell unitCell unitMeasure gridCell_cover
  gridCell_corner_distance gridCell_subset unitMeasure_probability)
open XuGap.NativeGridStep947 (step step_on_cell step_memLp step_norm_sq_integral)
local instance : IsProbabilityMeasure unitMeasure := unitMeasure_probability
variable {x y : CellSpace}
open scoped ComplexConjugate
open scoped ENNReal
variable {h k : C(UnitBox,ℝ)}
open XuGap.MagneticMixedDerivatives947 (MagCoord)
open scoped ContDiff
variable {i j : Fin 4}
theorem unit_coefficient (x y : CellSpace) : cellCoeff 1 x y = ⟪x,y⟫_ℂ := by
  have t : cellProduct 1 y = y := by
    apply Lp.ext
    filter_upwards [product_ae 1 y] with z e
    simpa using e
  rw [cellCoeff,t]

theorem cell_unit_pair (a : FixedLines s x y) : continuumPair 1 1 x y = 2 := by
  have m : ⟪x,y⟫_ℂ = 0 := by rw [←inner_conj_symm,a.uv,map_zero]
  have k : ⟪cellPartner x,y⟫_ℂ = 0 := by rw [←inner_conj_symm,a.uj,map_zero]
  simp only [continuumPair,unit_coefficient,m,k,inner_self_eq_norm_sq_to_K,a.un,a.vn]
  norm_num

theorem local_product_add (h k : C(UnitBox,ℝ)) (x : CellSpace) :
    cellProduct (h+k) x = cellProduct h x + cellProduct k x := by
  apply Lp.ext
  filter_upwards [product_ae h x,product_ae k x,product_ae (h+k) x,
    Lp.coeFn_add (cellProduct h x) (cellProduct k x)] with z a b c d
  rw [c,d,Pi.add_apply,a,b,ContinuousMap.add_apply,Complex.ofReal_add,add_smul]

theorem local_coefficient_sum {ι : Type} (t : Finset ι) (v : ι → C(UnitBox,ℝ)) (x y : CellSpace) :
    cellCoeff (∑ i ∈ t, v i) x y = ∑ i ∈ t, cellCoeff (v i) x y := by
  classical
  induction t using Finset.induction_on with
  | empty =>
    have a : cellProduct 0 y = 0 := by
      apply Lp.ext
      filter_upwards [product_ae 0 y,Lp.coeFn_zero (E:=Fiber) (p:=2) (μ:=unitMeasure)] with z b c
      rw [b,c]
      simp
    simp [cellCoeff,a]
  | @insert i t hi ih =>
    rw [sum_insert hi,sum_insert hi,←ih,cellCoeff,local_product_add,inner_add_right]
    rfl

theorem local_pair_total {ι : Type} [Fintype ι] (a : FixedLines s x y)
    (v : ι → C(UnitBox,ℝ)) (q : ∑ i, v i = 1) :
    ∑ i, ∑ j, (continuumPair (v i) (v j) x y).re = 2 := by
  have b (u w : CellSpace) : ∑ i, cellCoeff (v i) u w = cellCoeff 1 u w := by
    rw [←local_coefficient_sum,q]
  have e : ∑ i, ∑ j, continuumPair (v i) (v j) x y = continuumPair 1 1 x y := by
    simp only [continuumPair,sum_add_distrib,sum_sub_distrib,←mul_sum,←sum_mul,sum_neg_distrib,b]
  simp only [←Complex.re_sum,e,cell_unit_pair a]
  norm_num

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.unit_coefficient
#print axioms XuGap.MagneticGrid.cell_unit_pair
#print axioms XuGap.MagneticGrid.local_product_add
#print axioms XuGap.MagneticGrid.local_coefficient_sum
#print axioms XuGap.MagneticGrid.local_pair_total

import EdgeResidual

/-!
# The exact partition of a finer four-torus into cells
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

def tileGrid (n m : ℕ) : Site n × Site m ≃ Site (n*m) where
  toFun p := (nativeIndex (n*m)).symm fun i =>
    finProdFinEquiv (coord p.1 i, coord p.2 i)
  invFun y := ((nativeIndex n).symm fun i => (finProdFinEquiv.symm (coord y i)).1,
    (nativeIndex m).symm fun i => (finProdFinEquiv.symm (coord y i)).2)
  left_inv p := by
    change ((nativeIndex n).symm fun i => (finProdFinEquiv.symm
      ((nativeIndex (n*m)) _ i)).1, (nativeIndex m).symm fun i =>
      (finProdFinEquiv.symm ((nativeIndex (n*m)) _ i)).2) = _
    simp only [Equiv.apply_symm_apply,Equiv.symm_apply_apply]
    rfl
  right_inv y := by
    change (nativeIndex (n*m)).symm (fun i => finProdFinEquiv
      ((nativeIndex n) _ i,(nativeIndex m) _ i)) = _
    simp only [Equiv.apply_symm_apply,Prod.mk.eta]
    rfl

omit [NeZero n] [NeZero m] in
theorem tile_coord (x : Site n) (r : Site m) (i : Fin 4) :
    coord (tileGrid n m (x,r)) i = finProdFinEquiv (coord x i,coord r i) := by
  exact congrFun ((nativeIndex (n*m)).apply_symm_apply
    (fun j => finProdFinEquiv (coord x j,coord r j))) i

def baseSite (m : ℕ) [NeZero m] (x : Site n) := tileGrid n m (x,0)

omit [NeZero n] in
theorem base_coord (m : ℕ) [NeZero m] (x : Site n) (i : Fin 4) :
    (coord (baseSite m x) i).val = m*(coord x i).val := by
  rw [baseSite,tile_coord]
  have a : coord (0:Site m) i = 0 := by fin_cases i <;> rfl
  rw [a]
  exact zero_add _

theorem base_vertex (m : ℕ) [NeZero m] (x : Site n) :
    vertex (baseSite m x) = vertex x := by
  funext i
  simp only [vertex,base_coord,Nat.cast_mul]
  have hm : (m:ℝ) ≠ 0 := by exact_mod_cast NeZero.ne m
  have hn : (n:ℝ) ≠ 0 := by exact_mod_cast NeZero.ne n
  field_simp
  ring

omit [NeZero n] in
theorem base_injective (m : ℕ) [NeZero m] : Function.Injective (baseSite (n:=n) m) :=
  fun _ _ h => congrArg Prod.fst ((tileGrid n m).injective h)

omit [NeZero n] [NeZero m] in
theorem tile_sites (f : Site (n*m) → ℝ) :
    ∑ y, f y = ∑ r : Site m, ∑ x : Site n, f (tileGrid n m (x,r)) := by
  rw [←Equiv.sum_comp (tileGrid n m),Fintype.sum_prod_type,sum_comm]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.tile_coord
#print axioms XuGap.MagneticGrid.base_coord
#print axioms XuGap.MagneticGrid.base_vertex
#print axioms XuGap.MagneticGrid.base_injective
#print axioms XuGap.MagneticGrid.tile_sites

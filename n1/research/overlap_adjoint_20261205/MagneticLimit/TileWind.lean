import TileAxis

/-!
# The last segment carries the entire winding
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

theorem axis_wind (x : Site n) (i : Fin 4) {j : ℕ} (h : j < m) :
    wind (axisSite (baseSite m x) i j) i =
    if j+1=m then wind x i else 0 := by
  have u : m*((coord x i).val+1) ≤ n*m := by
    rw [mul_comm n]
    exact Nat.mul_le_mul_left m (coord x i).isLt
  rw [wind,coord_middle x i h,wind]
  by_cases r : j+1=m
  · rw [if_pos r,add_assoc,r,←Nat.mul_succ,mul_comm n]
    simp only [Nat.mul_right_inj (NeZero.ne m)]
  · rw [Nat.mul_succ] at u
    rw [if_neg r,if_neg (by omega)]

theorem axis_vertex (x : Site n) (i : Fin 4) {j : ℕ} (h : j < m) :
    vertex (axisSite (baseSite m x) i j) =
      vertex x + (((j:ℝ)*((n*m:ℕ):ℝ)⁻¹) • e i) := by
  funext k
  by_cases b : i=k
  · subst k
    change (((coord (axisSite (baseSite m x) i j) i).val:ℝ) / _) = _
    rw [coord_middle x i h]
    simp only [vertex,e,Pi.single_eq_same,Pi.add_apply,Pi.smul_apply,smul_eq_mul,mul_one,
      Nat.cast_add,Nat.cast_mul]
    have hm : (m:ℝ) ≠ 0 := by exact_mod_cast NeZero.ne m
    have hn : (n:ℝ) ≠ 0 := by exact_mod_cast NeZero.ne n
    field_simp
    ring
  · have g : coord (axisSite (baseSite m x) i j) k = coord (baseSite m x) k := by
      rw [axis_coord,if_neg b]
    rw [Pi.add_apply,Pi.smul_apply,show e i k = 0 from Pi.single_eq_of_ne (Ne.symm b) 1,
      smul_zero,add_zero,←base_vertex m x]
    exact congrArg (fun r : Fin (n*m) => (r.val:ℝ)/((n*m:ℕ):ℝ)) g

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.axis_wind
#print axioms XuGap.MagneticGrid.axis_vertex

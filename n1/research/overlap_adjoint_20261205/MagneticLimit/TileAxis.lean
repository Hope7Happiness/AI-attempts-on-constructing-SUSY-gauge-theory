import TileSample

/-!
# Subdivision along one oriented coarse edge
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

def axisSite (x : Site n) (i : Fin 4) : ℕ → Site n
  | 0 => x
  | j+1 => advance (axisSite x i j) i

theorem axis_coord (x : Site n) (i k : Fin 4) (j : ℕ) :
    coord (axisSite x i j) k =
      if i=k then coord x k + (j : Fin n) else coord x k := by
  induction j with
  | zero => simp [axisSite]
  | succ j ih =>
    rw [axisSite,coord_next,ih,Nat.cast_succ]
    split <;> simp [add_assoc]

theorem coord_shifted (x : Site n) (m : ℕ) [NeZero m] (i : Fin 4) (j : ℕ) :
    (coord (axisSite (baseSite m x) i j) i).val =
    (m*(coord x i).val + j) % (n*m) := by
  rw [axis_coord,if_pos rfl,Fin.val_add,base_coord,Fin.val_natCast,Nat.add_mod_mod]

theorem coord_middle (x : Site n) (i : Fin 4) {j : ℕ} (h : j < m) :
    (coord (axisSite (baseSite m x) i j) i).val = m*(coord x i).val + j := by
  rw [coord_shifted,Nat.mod_eq_of_lt]
  exact (Nat.add_lt_add_left h _).trans_le (by
    rw [←Nat.mul_succ,mul_comm n]
    exact Nat.mul_le_mul_left m (coord x i).isLt)

theorem axis_end (x : Site n) (m : ℕ) [NeZero m] (i : Fin 4) :
    axisSite (baseSite m x) i m = baseSite m (advance x i) := by
  apply (nativeIndex (n*m)).injective
  funext k
  change coord _ k = coord _ k
  apply Fin.ext
  rw [base_coord,coord_next]
  by_cases p : i=k
  · subst k
    rw [if_pos rfl,coord_shifted,←Nat.mul_succ,mul_comm n,Nat.mul_mod_mul_left]
    have a : (coord x i + 1).val = ((coord x i).val+1)%n := by
      rw [Fin.val_add,Fin.val_one',Nat.add_mod_mod]
    rw [a]
  · rw [axis_coord,if_neg p,if_neg p,base_coord]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.axis_coord
#print axioms XuGap.MagneticGrid.coord_shifted
#print axioms XuGap.MagneticGrid.coord_middle
#print axioms XuGap.MagneticGrid.axis_end

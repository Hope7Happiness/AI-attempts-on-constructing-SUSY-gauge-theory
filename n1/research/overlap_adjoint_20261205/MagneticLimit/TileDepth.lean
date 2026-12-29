import TileVariation

/-!
# A path within a cell to every residue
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
open XuGap.NativePTransitions947 (Shift)
variable {r₀ : Site m} {i : Fin 4}

def tileDepth (r : Site m) := ∑ i, (coord r i).val

omit [NeZero m] in
theorem tile_depth_le (r : Site m) : tileDepth r ≤ 4*m := by
  unfold tileDepth
  exact (sum_le_sum (fun i _ => (coord r i).isLt.le)).trans_eq (by simp)

theorem tile_prev (r : Site m) (h : r ≠ 0) :
    ∃ (t : Site m) (i : Fin 4), (coord t i).val+1 < m ∧ advance t i = r ∧
      tileDepth r = tileDepth t + 1 := by
  obtain ⟨i,b⟩ : ∃ i, (coord r i).val ≠ 0 := by
    by_contra! k
    apply h
    apply (nativeIndex m).injective
    funext i
    apply Fin.ext
    change (coord r i).val = (coord (0:Site m) i).val
    rw [k]
    fin_cases i <;> rfl
  let j : Fin m := ⟨(coord r i).val-1,by have := (coord r i).isLt;omega⟩
  let t := (nativeIndex m).symm (Function.update (coord r) i j)
  have e (k : Fin 4) : coord t k = Function.update (coord r) i j k :=
    congrFun ((nativeIndex m).apply_symm_apply _) k
  have y : (coord t i).val + 1 = (coord r i).val := by
    rw [e,Function.update_self]
    exact Nat.sub_add_cancel (by omega)
  have a := y.trans_lt (coord r i).isLt
  refine ⟨t,i,a,?_,?_⟩
  · apply (nativeIndex m).injective
    funext k
    change coord (advance t i) k = coord r k
    rw [coord_next]
    by_cases p : i=k
    · subst k
      rw [if_pos rfl]
      apply Fin.ext
      rwa [Fin.val_add,Fin.val_one',Nat.add_mod_mod,Nat.mod_eq_of_lt a]
    rw [if_neg p,e,Function.update_of_ne (Ne.symm p)]
  · rw [tileDepth,tileDepth,←add_sum_erase _ _ (mem_univ i),
      ←add_sum_erase _ (fun k => (coord t k).val) (mem_univ i)]
    have f : ∑ k ∈ univ.erase i, (coord r k).val = ∑ k ∈ univ.erase i, (coord t k).val := by
      refine sum_congr rfl fun k hk => ?_
      rw [e,Function.update_of_ne (mem_erase.mp hk).1]
    rw [f,←y]; omega

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.tile_depth_le
#print axioms XuGap.MagneticGrid.tile_prev

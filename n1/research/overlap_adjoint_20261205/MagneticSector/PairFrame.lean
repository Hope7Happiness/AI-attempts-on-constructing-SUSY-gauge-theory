import PairEnd

/-!
# Filling the four missing columns of the ordered frame
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
variable {n m k r K : ℕ} {P : Submodule ℂ (Fields n)}
variable {u v w t : Fields n} {f g : Site n → ℝ}

variable [NeZero n] {U : Config n} {B D β : ℝ} {s : Selection}
variable {d : Band U B} {T : BandSlope d}
open Matrix
variable {Z : Reading d m} {c : ℝ}

theorem right_complete (o : Ordered Z) (p : Z.D.det ≠ 0)
    (hu : u ∈ missing d.F) (hv : v ∈ missing d.F) (nu : ‖u‖ = 1) (nv : ‖v‖ = 1)
    (a : ⟪v,u⟫_ℂ = 0) (b : ⟪v,gridJ physicalJ u⟫_ℂ = 0) :
    ‖filled (fourColumns u v ++ columns Z.R)‖ = 1 := by
  apply filled_norm
  · intro x hx
    rcases List.mem_append.mp hx with h|h
    · simp only [fourColumns,List.mem_cons,List.not_mem_nil,or_false] at h
      rcases h with rfl|rfl|rfl|rfl <;> simp [fieldJ_norm,nu,nv]
    · obtain ⟨i,rfl⟩ := List.mem_ofFn.mp h
      exact right_norm o i
  · refine List.pairwise_append.mpr ⟨paired_list a b,?_,?_⟩
    · apply List.pairwise_ofFn.mpr
      intro i j h
      rw [o.coordinate,Pi.single_eq_of_ne h.ne]
    · intro x hx y hy
      apply ((missing d.F).mem_orthogonal y).mp (right_clear p y hy)
      simp only [fourColumns,List.mem_cons,List.not_mem_nil,or_false] at hx
      rcases hx with rfl|rfl|rfl|rfl
      · exact hu
      · exact graph_partner d hu
      · exact hv
      · exact graph_partner d hv

omit [NeZero n] in
theorem slot_one (nu : ‖u‖ = 1) (nv : ‖v‖ = 1)
    (a : ⟪v,u⟫_ℂ = 0) (b : ⟪v,gridJ physicalJ u⟫_ℂ = 0) :
    slotPair 1 1 (asSite u) (asSite (gridJ physicalJ u)) (asSite v)
      (asSite (gridJ physicalJ v)) = 2 := by
  obtain ⟨e,f,g,h⟩ := j_cross a b
  simp only [slotPair,grid_inner,inner_self_eq_norm_sq_to_K,nu,nv,e,f,g,h]
  norm_num

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.right_complete
#print axioms XuGap.MagneticGrid.slot_one

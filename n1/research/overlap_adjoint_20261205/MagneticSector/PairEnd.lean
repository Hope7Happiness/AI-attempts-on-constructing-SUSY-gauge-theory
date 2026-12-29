import WideOriginal

/-!
# Norm-one end frames for the exact coefficient on the full four-mode sector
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

theorem left_metric (Z : Reading d m) (x y : Fin m → ℂ) :
    ⟪Z.L x,Z.L y⟫_ℂ = ⟪Z.R x,Z.R y⟫_ℂ := by
  rw [inner_eq_sum_norm_sq_div_four,inner_eq_sum_norm_sq_div_four]
  simp only [←map_smul,←map_add,←map_sub,Z.same]

theorem left_filled (o : Ordered Z) (h : d.C₀ = 0) :
    ‖filled (graphColumns Z)‖ = 1 := by
  have e (x) : onFields (d.H+d.C₀) (Z.L x) = Z.L x := by
    have a : Z.L x ∈ occupied d.H := by rw [←Z.source]; exact LinearMap.mem_range_self _ _
    obtain ⟨u,b⟩ := a
    rw [h,add_zero,←b,onFields_mul,d.hh]
  rw [graphColumns,columns,List.map_ofFn]
  simp only [Function.comp_def,e]
  apply filled_norm
  · intro v hv
    obtain ⟨i,rfl⟩ := List.mem_ofFn.mp hv
    rw [←Z.same,right_norm o]
  · apply List.pairwise_ofFn.mpr
    intro i j a
    rw [left_metric,o.coordinate,Pi.single_eq_of_ne a.ne]

omit [NeZero n] in
theorem j_self (u : Fields n) : ⟪u,gridJ physicalJ u⟫_ℂ = 0 := by
  have a := field_anti (gridJ physicalJ u) u
  rw [field_square,inner_neg_left,inner_conj_symm] at a
  linear_combination -a/2

omit [NeZero n] in
theorem j_cross (a : ⟪v,u⟫_ℂ = 0) (b : ⟪v,gridJ physicalJ u⟫_ℂ = 0) :
    ⟪u,v⟫_ℂ = 0 ∧ ⟪u,gridJ physicalJ v⟫_ℂ = 0 ∧
    ⟪gridJ physicalJ u,v⟫_ℂ = 0 ∧ ⟪gridJ physicalJ u,gridJ physicalJ v⟫_ℂ = 0 := by
  have t : ⟪u,v⟫_ℂ = 0 := by rw [←inner_conj_symm,a,map_zero]
  have q := field_anti v (gridJ physicalJ u)
  rw [field_square,inner_neg_right,b,map_zero,neg_eq_zero] at q
  exact ⟨t,by rw [←inner_conj_symm,q,map_zero],by rw [←inner_conj_symm,b,map_zero],
    by rw [field_anti,t,map_zero]⟩

omit [NeZero n] in
theorem paired_list (a : ⟪v,u⟫_ℂ = 0) (b : ⟪v,gridJ physicalJ u⟫_ℂ = 0) :
    (fourColumns u v).Pairwise fun x y => ⟪x,y⟫_ℂ = 0 := by
  obtain ⟨e,f,g,h⟩ := j_cross a b
  simp only [fourColumns,List.pairwise_cons,List.mem_cons,List.not_mem_nil,or_false,
    forall_eq_or_imp,forall_eq,implies_true,j_self,e,f,g,h,
    and_self,true_and]
  exact ⟨fun _ h => h.elim, List.Pairwise.nil⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.left_metric
#print axioms XuGap.MagneticGrid.left_filled
#print axioms XuGap.MagneticGrid.j_self
#print axioms XuGap.MagneticGrid.j_cross
#print axioms XuGap.MagneticGrid.paired_list

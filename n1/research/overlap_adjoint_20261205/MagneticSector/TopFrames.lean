import TopLine

/-!
# Unit bounds on both end frames of a bare compression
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

theorem bare_columns (o : Ordered Z) (e : d.C₀ = 0)
    (a : Roster (occupied d.H) k) :
    ∃ z : ℂ, ‖z‖ ≤ 1 ∧ filled (graphColumns Z) = z • a.ket := by
  have h : d.F = d.H := by
    rw [Band.F,e,empty_graph _ d.hH d.hh]
  have g : graphColumns Z = columns Z.L := by
    rw [graphColumns,e,add_zero]
    refine Eq.trans ?_ (List.map_id (columns Z.L))
    apply List.map_congr_left
    intro x hx
    have p : x ∈ occupied d.H := by
      obtain ⟨j,rfl⟩ := List.mem_ofFn.mp hx
      rw [←Z.source]
      exact LinearMap.mem_range_self _ _
    obtain ⟨u,rfl⟩ := p
    rw [onFields_mul,d.hh]
    rfl
  rw [g]
  apply roster_dominates a
  · rw [←h,reading_size d Z,columns,List.length_ofFn]
  · intro v hv
    obtain ⟨i,rfl⟩ := List.mem_ofFn.mp hv
    rw [←Z.source]
    exact LinearMap.mem_range_self _ _
  · intro v hv
    obtain ⟨i,rfl⟩ := List.mem_ofFn.mp hv
    rw [←Z.same,right_norm o]

theorem bare_end (o : Ordered Z) (a : Roster (physicalPlus n) k) (l : List (Fields n))
    (p : ∀ x ∈ l, x ∈ physicalPlus n) (b : ∀ x ∈ l, ‖x‖ ≤ 1)
    (t : l.length + m = 6*n^4) :
    ∃ z : ℂ, ‖z‖ ≤ 1 ∧ filled (l++columns Z.R) = z • a.ket := by
  apply roster_dominates a
  · rw [List.length_append,columns,List.length_ofFn,physicalPlus_rank,t]
  · intro x hx
    exact (List.mem_append.mp hx).elim (p x) (right_plus o x)
  · intro x hx
    rcases List.mem_append.mp hx with h|h
    · exact b x h
    obtain ⟨i,rfl⟩ := List.mem_ofFn.mp h
    exact (right_norm o i).le

omit [NeZero n] in
theorem end_norm (x y : State n) {z r : ℂ} (p : ‖z‖ ≤ 1) (q : ‖r‖ ≤ 1) :
    ‖⟪z • x,r • y⟫_ℂ‖ ≤ ‖⟪x,y⟫_ℂ‖ := by
  rw [inner_smul_left,inner_smul_right,norm_mul,norm_mul,Complex.norm_conj]
  exact (mul_le_of_le_one_left (by positivity) p).trans
    (mul_le_of_le_one_left (by positivity) q)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.bare_columns
#print axioms XuGap.MagneticGrid.bare_end
#print axioms XuGap.MagneticGrid.end_norm

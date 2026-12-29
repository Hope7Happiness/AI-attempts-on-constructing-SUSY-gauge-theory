import WideRead

/-!
# A common radius for both magnetic insertions at all later cutoffs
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
variable {C : ℝ}
open scoped Matrix.L2OpNorm
open XuGap.NativePTransitions947 (Mat)
variable {A : Config n} {ρ : ℝ}

def meshSlope := 4*fineCost*uniform_color.choose + vacuumPath

theorem slope_positive : 0 < meshSlope := by
  have h := uniform_color.choose_spec.1
  have a := fine_nonneg
  have t : 0 < vacuumPath := uniform_price.choose_spec.1
  unfold meshSlope
  positivity

omit [NeZero n] in
theorem mesh_split (C ρ : ℝ) (n : ℕ) :
    meshCost C ρ n = fineCost*uniform_color.choose*C + meshSlope*ρ*n := by
  unfold meshCost meshSlope
  ring

def narrow (s : Selection) (ρ : ℝ) :=
  0 < ρ ∧ 4*flatPrice*meshSlope*ρ ≤ 1 ∧ 128*meshSlope*ρ ≤ s.ε

theorem narrow_exists (s : Selection) : ∃ M : ℕ, 0 < M ∧ narrow s (M:ℝ)⁻¹ := by
  obtain ⟨M,h⟩ := exists_nat_gt
    (max (4*flatPrice*meshSlope) (128*meshSlope/s.ε))
  have a := (max_lt_iff.mp h).1
  have b := (max_lt_iff.mp h).2
  have h₀ := flatPrice_pos
  have hp := slope_positive
  have e := s.shift.1
  have u : 0 < (M:ℝ) := lt_trans (by positivity) a
  refine ⟨M,by exact_mod_cast u,inv_pos.mpr u,?_,?_⟩
  · rw [←div_eq_mul_inv,div_le_one u]
    exact a.le
  rw [←div_eq_mul_inv,div_le_iff₀ u,mul_comm s.ε]
  exact ((div_lt_iff₀ e).mp b).le

omit [NeZero n] in
theorem flat_after (a : narrow s ρ) :
    ∃ N : ℕ, ∀ n : ℕ, N ≤ n → flatLate (meshCost 0 ρ n) vacuumPath n := by
  obtain ⟨M,b⟩ := exists_nat_gt (2*flatPrice*(vacuumPath+1))
  refine ⟨max 8 M,?_⟩
  intro n h
  rw [mesh_split]
  have p := a.1
  have u := slope_positive
  have v : 0 < vacuumPath := uniform_price.choose_spec.1
  have z := b.le.trans (Nat.cast_le (α:=ℝ) |>.mpr (by omega : M ≤ n))
  rw [mul_zero,zero_add]
  exact ⟨by omega,by positivity,v.le,
    by linarith only [z,mul_le_mul_of_nonneg_right a.2.1 (Nat.cast_nonneg (α:=ℝ) n)]⟩

omit [NeZero n] in
theorem marked_after (p : PatchChoice) (a : narrow p.s ρ) :
    ∃ L : ℕ, ∀ i l : ℕ, L ≤ l → wideTime p.s (meshCost (chartPrice p.s) ρ (32*3^i*3^l))
      (32*3^i*3^l) (3^p.j) := by
  obtain ⟨l₀,y⟩ := original_sizes p.s 0 p.j p.probes
  obtain ⟨M,b⟩ := exists_nat_gt
    (64*(2*(fineCost*uniform_color.choose*chartPrice p.s)+p.s.D+
      (response_taylor p.s.ε).choose)/p.s.ε)
  obtain ⟨k,d⟩ := pow_unbounded_of_one_lt (max M readers_norm.choose) (by decide : 1<(3:ℕ))
  refine ⟨max k l₀,?_⟩
  intro i l h
  have w : 3^k ≤ (3:ℕ)^l := Nat.pow_le_pow_right (by decide) (by omega)
  have q : max M readers_norm.choose ≤ 32*3^i*3^l :=
    d.le.trans (w.trans (Nat.le_mul_of_pos_left _ (by positivity)))
  refine ⟨y i l (by omega),by omega,?_⟩
  have z := (div_lt_iff₀ p.s.shift.1).mp
    (b.trans_le (Nat.cast_le.mpr (show M ≤ 32*3^i*3^l by omega)))
  have a₀ := fine_nonneg
  have a₁ := uniform_color.choose_spec.1
  have a₂ := chart_positive p.s
  have a₃ := slope_positive
  have a₄ := a.1
  have a₅ := p.s.hD
  rw [mesh_split,abs_of_nonneg (by positivity)]
  linarith only [z,mul_le_mul_of_nonneg_right a.2.2 (Nat.cast_nonneg (α:=ℝ) (32*3^i*3^l))]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.slope_positive
#print axioms XuGap.MagneticGrid.mesh_split
#print axioms XuGap.MagneticGrid.narrow_exists
#print axioms XuGap.MagneticGrid.flat_after
#print axioms XuGap.MagneticGrid.marked_after

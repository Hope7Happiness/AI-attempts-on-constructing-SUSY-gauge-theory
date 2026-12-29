import WilsonBand

/-!
# A contraction into the prescribed top line without choosing a phase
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

theorem filled_contraction (l : List (Fields n)) (u : ∀ x ∈ l, ‖x‖ ≤ 1) :
    ‖filled l‖ ≤ 1 := by
  induction l with
  | nil => exact (vacuum_norm n).le
  | cons x l ih =>
    exact (insert_norm x (filled l)).trans (mul_le_one₀ (u _ List.mem_cons_self)
      (norm_nonneg _) (ih fun y a => u y (List.mem_cons_of_mem _ a)))

theorem roster_line (a : Roster P k) (v : Fin (2*k) → Fields n) (p : ∀ i, v i ∈ P) :
    ∃ c : ℂ, filled (List.ofFn v) = c • a.ket := by
  let T := Fintype.linearCombination ℂ a.v
  have r : LinearMap.range T = P := by rw [Fintype.range_linearCombination];exact a.full
  have e (j : Fin (2*k)) : v j ∈ LinearMap.range T := r.symm ▸ p j
  choose z hz using (show ∀ j, ∃ t, T t = v j from e)
  let M : Matrix (Fin (2*k)) (Fin (2*k)) ℂ := fun i j => z j i
  refine ⟨M.det,?_⟩
  have g := slater_det T M
  have h : columns T = List.ofFn a.v := by
    simp [columns,T,Fintype.linearCombination_apply_single]
  rw [h] at g
  change filled (List.ofFn fun j => T (z j)) = _ at g
  simp only [hz] at g
  exact g

theorem roster_dominates (a : Roster P k) (l : List (Fields n))
    (e : l.length = finrank ℂ P) (p : ∀ x ∈ l, x ∈ P) (u : ∀ x ∈ l, ‖x‖ ≤ 1) :
    ∃ c : ℂ, ‖c‖ ≤ 1 ∧ filled l = c • a.ket := by
  have h := e.trans (roster_size a)
  let y := l.get ∘ (Fin.cast h.symm)
  have t : List.ofFn y = l := by
    unfold y
    exact List.ext_getElem (by simpa using h.symm) fun i h₁ h₂ => by simp [Function.comp_def]
  obtain ⟨c,g⟩ := roster_line a y (fun j => p (y j) (List.get_mem l _))
  rw [t] at g
  refine ⟨c,?_,g⟩
  have z := filled_contraction l u
  rwa [g,norm_smul,roster_norm,mul_one] at z

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.filled_contraction
#print axioms XuGap.MagneticGrid.roster_line
#print axioms XuGap.MagneticGrid.roster_dominates

import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-!
# The Green operator of finitely many commuting occupation projections

No completeness of the polynomial Fock space or boundedness of a
bosonic creation operator on the full graded sum is required.
-/
noncomputable section
open scoped InnerProductSpace
namespace Overlap.Fermion

variable {ι H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

structure Occupations (P : ι → Module.End ℂ H) : Prop where
  square : ∀ i x, P i (P i x) = P i x
  permute : ∀ i j x, P i (P j x) = P j (P i x)
  hermitian : ∀ i x y, ⟪P i x,y⟫_ℂ = ⟪x,P i y⟫_ℂ

variable (P : ι → Module.End ℂ H)

/-- The integer r is the antifield degree before applying the Green operator. -/
def lap : List ι → ℕ → Module.End ℂ H
  | [], r => (r : ℂ) • 1
  | i :: s, r => lap s r + P i

def green : List ι → ℕ → H → H
  | [], r, x => (r:ℂ)⁻¹ • x
  | i :: s, r, x => green s r (x - P i x) + green s (r+1) (P i x)

def harmonic : List ι → ℕ → H → H
  | [], r, x => if r = 0 then x else 0
  | i :: s, r, x => harmonic s r (x - P i x)

theorem lap_next (s : List ι) (r : ℕ) (x : H) :
    lap P s (r+1) x = lap P s r x + x := by
  induction s with
  | nil => simp [lap,add_smul]
  | cons i s h =>
    simp only [lap,LinearMap.add_apply,h]
    abel

theorem harmonic_pos (s : List ι) (r : ℕ) (x : H) :
    harmonic P s (r+1) x = 0 := by
  induction s generalizing x with
  | nil => simp [harmonic]
  | cons i s h => exact h _

theorem green_eigen (T : Module.End ℂ H) (p : ∀ i y, T (P i y) = P i (T y))
    {c : ℂ} (s : List ι) (r : ℕ) (x : H) (hx : T x = c • x) :
    T (green P s r x) = c • green P s r x := by
  induction s generalizing r x with
  | nil => rw [green,map_smul,hx,smul_comm]
  | cons i s h =>
    rw [green,map_add,smul_add]
    have a : T (P i x) = c • P i x := by rw [p,hx,map_smul]
    exact congrArg₂ (· + ·) (h r _ (by rw [map_sub,hx,a,smul_sub])) (h (r+1) _ a)

variable {P} (p : Occupations P)

include p in
theorem Occupations.split_green (i : ι) (s : List ι) (r : ℕ) (x : H) :
    P i (green P s r (x - P i x)) = 0 ∧
    P i (green P s (r+1) (P i x)) = green P s (r+1) (P i x) := by
  constructor
  · simpa only [zero_smul] using green_eigen P (P i) (p.permute i)
      (c := 0) s r (x - P i x) (by rw [map_sub,p.square,sub_self,zero_smul])
  · simpa only [one_smul] using green_eigen P (P i) (p.permute i)
      (c := 1) s (r+1) (P i x) (by rw [p.square,one_smul])

include p in
theorem Occupations.lap_green (s : List ι) (r : ℕ) (x : H) :
    lap P s r (green P s r x) = x - harmonic P s r x := by
  induction s generalizing r x with
  | nil =>
    by_cases h : r = 0
    · simp [h,lap,harmonic,green]
    have h' : (r:ℂ) ≠ 0 := by exact_mod_cast h
    simp [lap,harmonic,green,h,smul_smul,h']
  | cons i s h =>
    obtain ⟨a,b⟩ := p.split_green i s r x
    have e := h (r+1) (P i x)
    rw [lap_next,harmonic_pos,sub_zero] at e
    rw [lap,green,LinearMap.add_apply,map_add,map_add,a,b,h r,harmonic]
    rw [add_assoc,zero_add,e]
    abel

include p in
theorem Occupations.pythagoras (i : ι) (x y : H) (a : P i x = 0) (b : P i y = y) :
    ‖x + y‖^2 = ‖x‖^2 + ‖y‖^2 := by
  have e := p.hermitian i x y
  rw [a,b,inner_zero_left] at e
  simpa only [pow_two] using norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y e.symm

def gapFactor (r : ℕ) : ℝ := max 1 (r:ℝ)

theorem gapFactor_pos (r : ℕ) : 0 < gapFactor r :=
  lt_of_lt_of_le zero_lt_one (le_max_left _ _)

include p in
theorem Occupations.green_bound (s : List ι) (r : ℕ) (x : H) :
    gapFactor r ^ 2 * ‖green P s r x‖^2 ≤ ‖x‖^2 := by
  induction s generalizing r x with
  | nil =>
    cases r with
    | zero => simp [green]
    | succ r =>
      have hr : 1 ≤ ((r+1 : ℕ) : ℝ) := by simp
      have hn : ((r+1 : ℕ) : ℝ) ≠ 0 := by positivity
      rw [green,norm_smul,norm_inv,Complex.norm_natCast,gapFactor,max_eq_right hr,
        mul_pow,← mul_assoc,← mul_pow,mul_inv_cancel₀ hn,one_pow,one_mul]
  | cons i s h =>
    obtain ⟨a,b⟩ := p.split_green i s r x
    have d : ‖x‖^2 = ‖x - P i x‖^2 + ‖P i x‖^2 := by
      simpa only [sub_add_cancel] using p.pythagoras i (x - P i x) (P i x)
        (by rw [map_sub,p.square,sub_self]) (p.square i x)
    have g : gapFactor r ≤ gapFactor (r+1) :=
      max_le_max le_rfl (by exact_mod_cast Nat.le_succ r)
    rw [green,p.pythagoras i _ _ a b,mul_add,d]
    exact add_le_add (h r _) ((mul_le_mul_of_nonneg_right
      (pow_le_pow_left₀ (gapFactor_pos _).le g 2) (sq_nonneg _)).trans (h (r+1) _))

#print axioms Overlap.Fermion.Occupations
#print axioms Overlap.Fermion.lap
#print axioms Overlap.Fermion.green
#print axioms Overlap.Fermion.harmonic
#print axioms Overlap.Fermion.lap_next
#print axioms Overlap.Fermion.harmonic_pos
#print axioms Overlap.Fermion.green_eigen
#print axioms Overlap.Fermion.Occupations.split_green
#print axioms Overlap.Fermion.Occupations.lap_green
#print axioms Overlap.Fermion.Occupations.pythagoras
#print axioms Overlap.Fermion.gapFactor
#print axioms Overlap.Fermion.gapFactor_pos
#print axioms Overlap.Fermion.Occupations.green_bound

end Overlap.Fermion

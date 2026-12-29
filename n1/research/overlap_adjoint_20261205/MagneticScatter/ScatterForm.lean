import PairCriterion

/-!
# Symmetric two-source form and its configuration marginal
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped BigOperators
open Finset
set_option maxHeartbeats 1250000
variable {ι : Type*} [Fintype ι] {W : ι → ι → ℝ}

def oneEnd (W : ι → ι → ℝ) (i : ι) := ∑ j, W i j

def bothEnds (W : ι → ι → ℝ) := ∑ i, oneEnd W i

def siteForm (W : ι → ι → ℝ) (f g : ι → ℝ) :=
  ∑ i, ∑ j, f i*g j*W i j

structure PairSign (W : ι → ι → ℝ) : Prop where
  pos : ∀ i j, 0 ≤ W i j
  sym : ∀ i j, W i j = W j i
  cov : ∀ f, bothEnds W * siteForm W f f ≤ siteForm W f 1 ^ 2

theorem end_nonneg (p : ∀ i j, 0 ≤ W i j) (i : ι) : 0 ≤ oneEnd W i :=
  sum_nonneg fun j _ => p i j

theorem ends_nonneg (p : ∀ i j, 0 ≤ W i j) : 0 ≤ bothEnds W :=
  sum_nonneg fun i _ => end_nonneg p i

theorem end_dominates (p : ∀ i j, 0 ≤ W i j) (i j : ι) :
    W i j ≤ oneEnd W i ∧ oneEnd W i ≤ bothEnds W :=
  ⟨single_le_sum (fun k _ => p i k) (mem_univ j),
   single_le_sum (fun k _ => end_nonneg p k) (mem_univ i)⟩

theorem form_one (W : ι → ι → ℝ) : siteForm W 1 1 = bothEnds W := by
  simp [siteForm,bothEnds,oneEnd]

theorem form_sym (s : ∀ i j, W i j = W j i) (f g : ι → ℝ) :
    siteForm W f g = siteForm W g f := by
  rw [siteForm,siteForm,sum_comm]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [s j i,mul_comm (f j)]

theorem form_comb (W : ι → ι → ℝ) (a b : ℝ) (f g h : ι → ℝ) :
    siteForm W (fun i => a*f i + b*g i) h =
      a * siteForm W f h + b * siteForm W g h := by
  simp only [siteForm,mul_sum,←sum_add_distrib]
  exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring

theorem form_square (s : ∀ i j, W i j = W j i) (a b : ℝ) (f g : ι → ℝ) :
    siteForm W (fun i => a*f i + b*g i) (fun i => a*f i + b*g i) =
    a^2 * siteForm W f f + 2*a*b * siteForm W f g + b^2 * siteForm W g g := by
  rw [form_comb,form_sym s f,form_sym s g,form_comb,form_comb,form_sym s g f]
  ring

variable [DecidableEq ι]

theorem form_basis (W : ι → ι → ℝ) (i : ι) (f : ι → ℝ) :
    siteForm W (Pi.single i 1) f = ∑ j, f j * W i j := by
  rw [siteForm,sum_eq_single i]
  · simp
  · intro j _ h
    simp [Pi.single_eq_of_ne h]
  simp

theorem form_basis_one (W : ι → ι → ℝ) (i : ι) :
    siteForm W (Pi.single i 1) 1 = oneEnd W i := by
  simp [form_basis,oneEnd]

theorem form_basis_eq (W : ι → ι → ℝ) (i j : ι) :
    siteForm W (Pi.single i 1) (Pi.single j 1) = W i j := by
  rw [form_basis,sum_eq_single j]
  · simp
  · intro k _ h
    simp [Pi.single_eq_of_ne h]
  simp

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.end_nonneg
#print axioms XuGap.MagneticGrid.ends_nonneg
#print axioms XuGap.MagneticGrid.end_dominates
#print axioms XuGap.MagneticGrid.form_one
#print axioms XuGap.MagneticGrid.form_sym
#print axioms XuGap.MagneticGrid.form_comb
#print axioms XuGap.MagneticGrid.form_square
#print axioms XuGap.MagneticGrid.form_basis
#print axioms XuGap.MagneticGrid.form_basis_one
#print axioms XuGap.MagneticGrid.form_basis_eq

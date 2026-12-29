import Rows
import Mathlib.Data.Matrix.ConjTranspose
import Mathlib.Tactic.NoncommRing

/-!
# The massless half-overlap and its quantum Euler differential

V is the polarity of the gapped Hermitian Wilson kernel.
The Majorana compatibility is for the adjoint regulator. There is
no invertibility hypothesis on D or 1-D.
-/
noncomputable section
open scoped Matrix ComplexConjugate
namespace Overlap.Fermion

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

structure HalfOverlap (Γ V C B D : Matrix ι ι ℂ) : Prop where
  chir : Γ * Γ = 1
  chir_star : Γᴴ = Γ
  polar : V * V = 1
  polar_star : Vᴴ = V
  half : D + D = 1 + Γ * V
  charge : C * D = Dᵀ * C
  left : B * C = 1
  right : C * B = 1
  skew : Cᵀ = -C
  unit : Cᴴ * C = 1

variable {Γ V C B D : Matrix ι ι ℂ} (h : HalfOverlap Γ V C B D)
include h

theorem HalfOverlap.circle : D * Dᴴ + (1-D) * (1-D)ᴴ = 1 := by
  have e : (D + D - 1) * (D + D - 1)ᴴ = 1 := by
    rw [h.half,add_sub_cancel_left,Matrix.conjTranspose_mul,h.chir_star,h.polar_star,
      mul_assoc,← mul_assoc V,h.polar,one_mul,h.chir]
  let y := D * Dᴴ + (1-D) * (1-D)ᴴ - 1
  have f : y + y = (D + D - 1) * (D + D - 1)ᴴ - 1 := by
    simp only [y,Matrix.conjTranspose_sub,Matrix.conjTranspose_add,Matrix.conjTranspose_one]
    noncomm_ring
  rw [e,sub_self,← two_smul ℂ,smul_eq_zero] at f
  exact sub_eq_zero.mp (f.resolve_left (by norm_num))

theorem HalfOverlap.dual : B = Cᴴ := by
  calc
    _ = Cᴴ * C * B := by rw [h.unit,one_mul]
    _ = _ := by rw [mul_assoc,h.right,mul_one]

theorem HalfOverlap.skew_dual : Bᵀ = -B := by
  have e := congrArg Matrix.transpose h.right
  rw [Matrix.transpose_mul,h.skew,Matrix.transpose_one] at e
  have f := congrArg (fun y => y * B) e
  dsimp only at f
  rw [mul_neg,neg_mul,mul_assoc,h.right,mul_one,one_mul] at f
  exact neg_eq_iff_eq_neg.mp f

theorem HalfOverlap.swap : D * B = B * Dᵀ := by
  calc
    _ = B * (C * D) * B := by rw [← mul_assoc B C,h.left,one_mul]
    _ = _ := by rw [h.charge,mul_assoc B,mul_assoc Dᵀ,h.right,mul_one]

theorem HalfOverlap.row_iso :
    D * ((1-D) * B)ᵀ + (1-D) * B * Dᵀ = 0 := by
  rw [Matrix.transpose_mul,h.skew_dual,Matrix.transpose_sub,Matrix.transpose_one,
    neg_mul,sub_mul 1 D B,one_mul,sub_mul,← h.swap]
  noncomm_ring

theorem HalfOverlap.row_unit :
    D * Dᴴ + (1-D) * B * ((1-D) * B)ᴴ = 1 := by
  have e : B * Bᴴ = 1 := by
    rw [h.dual,Matrix.conjTranspose_conjTranspose,h.unit]
  rw [Matrix.conjTranspose_mul,mul_assoc (1-D),← mul_assoc B,e,one_mul,h.circle]

theorem HalfOverlap.canonical : Canonical D ((1-D) * B : Matrix ι ι ℂ) := by
  let K := (1-D) * B
  constructor
  · intro i j
    have e : D * Kᵀ + K * Dᵀ = 0 := h.row_iso
    have f := congrArg (fun M : Matrix ι ι ℂ => M i j) e
    simp only [Matrix.add_apply,Matrix.mul_apply,Matrix.transpose_apply,Matrix.zero_apply] at f
    change (∑ t, D i t * K j t) + (∑ t, D j t * K i t) = 0
    simpa only [mul_comm (K i _) (D j _)] using f
  · intro i j
    have e : D * Dᴴ + K * Kᴴ = 1 := h.row_unit
    have f := congrArg (fun M : Matrix ι ι ℂ => M i j) e
    simp only [Matrix.add_apply,Matrix.mul_apply,Matrix.conjTranspose_apply,
      Matrix.one_apply] at f
    exact f

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  {e a b c : ι → Module.End ℂ H}

/-- Solve every positive-degree cycle with the original overlap rows. -/
theorem HalfOverlap.solve (f : Frame e a b c) {s : List ι} (hs : s.Nodup)
    {r : ℕ} {x : H} (hx : total (channels c b) s x = ((r+1 : ℕ) : ℂ) • x)
    (dx : total (channels (euler e a D ((1-D) * B : Matrix ι ι ℂ)) b) s x = 0) :
    ∃ y, total (channels (euler e a D ((1-D) * B : Matrix ι ι ℂ)) b) s y = x ∧
      total (channels c b) s y = ((r+2 : ℕ) : ℂ) • y ∧
      ((r+1 : ℕ) : ℝ) * ‖y‖^2 ≤ ‖x‖^2 :=
  f.solve h.canonical hs hx dx

#print axioms Overlap.Fermion.HalfOverlap
#print axioms Overlap.Fermion.HalfOverlap.circle
#print axioms Overlap.Fermion.HalfOverlap.dual
#print axioms Overlap.Fermion.HalfOverlap.skew_dual
#print axioms Overlap.Fermion.HalfOverlap.swap
#print axioms Overlap.Fermion.HalfOverlap.row_iso
#print axioms Overlap.Fermion.HalfOverlap.row_unit
#print axioms Overlap.Fermion.HalfOverlap.canonical
#print axioms Overlap.Fermion.HalfOverlap.solve

end Overlap.Fermion

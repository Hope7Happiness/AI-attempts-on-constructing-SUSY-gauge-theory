import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Abel

/-!
# A finite perturbation of a contraction

In the application d is the entire differential, h is the fermion
homotopy, p is the fermion projection. The lowering operator r is
the anticommutator of h with the link differential.
-/
namespace Overlap.Fermion
variable {R : Type*} [Ring R]

def inverseSum (r : R) : ℕ → R
  | 0 => 1
  | n + 1 => inverseSum r n + (-r)^(n+1)

theorem inverseSum_left (r : R) (n : ℕ) :
    (1+r) * inverseSum r n = 1 - (-r)^(n+1) := by
  induction n with
  | zero => simp [inverseSum]
  | succ n ih =>
    rw [inverseSum,mul_add,ih,pow_succ' (-r) (n+1)]
    noncomm_ring

theorem inverseSum_right (r : R) (n : ℕ) :
    inverseSum r n * (1+r) = 1 - (-r)^(n+1) := by
  induction n with
  | zero => simp [inverseSum]
  | succ n ih =>
    rw [inverseSum,add_mul,ih,pow_succ (-r) (n+1)]
    noncomm_ring

structure Perturbation (d h p r : R) : Prop where
  differential : d * d = 0
  contraction : d * h + h * d = 1 + r - p
  homotopy : h * h = 0
  project : p * p = p
  annihilate : p * h = 0
  kill : h * p = 0
  boundary : p * d * h = 0

variable {d h p r u : R} (m : Perturbation d h p r)
  (le : (1+r)*u = 1) (ri : u*(1+r) = 1)
include m

theorem Perturbation.comm_h : h * (1+r) = (1+r) * h := by
  have f : 1 + r = d*h + h*d + p := (sub_add_cancel _ _).symm.trans
    (congrArg (· + p) m.contraction.symm)
  rw [f,mul_add,add_mul,m.kill,m.annihilate,add_zero,add_zero,
    mul_add,add_mul,← mul_assoc h h,m.homotopy,zero_mul,add_zero,
    mul_assoc d,m.homotopy,mul_zero,zero_add,mul_assoc]

theorem Perturbation.left_p : p * (1+r) = p := by
  have f := congrArg (fun z => p*z) m.contraction
  dsimp only at f
  rw [mul_add,← mul_assoc,← mul_assoc,m.boundary,m.annihilate,zero_mul,add_zero,
    mul_sub,m.project] at f
  exact sub_eq_zero.mp f.symm

include le in
theorem Perturbation.keep : p * u = p := by
  calc
    _ = p * (1+r) * u := by rw [m.left_p]
    _ = p := by rw [mul_assoc,le,mul_one]

include le ri in
theorem Perturbation.move : h * u = u * h := by
  calc
    _ = u * (1+r) * (h*u) := by rw [ri,one_mul]
    _ = _ := by
      rw [mul_assoc,← mul_assoc (1+r),← m.comm_h,mul_assoc h,le,mul_one]

include le ri in
theorem Perturbation.lift :
    d * (u*h) + (u*h) * d = 1 - u*p := by
  have a : p * d * (u*h) = 0 := by
    rw [← m.move le ri,← mul_assoc,m.boundary,zero_mul]
  have b : p * (u*h) = 0 := by rw [← mul_assoc,m.keep le,m.annihilate]
  have e : (1+r)*d = d*(1+r) + p*d - d*p := by
    have f : 1+r = d*h + h*d + p := (sub_add_cancel _ _).symm.trans
      (congrArg (· + p) m.contraction.symm)
    rw [f,add_mul,add_mul,mul_assoc h,m.differential,mul_zero,add_zero,
      mul_add,mul_add,← mul_assoc d d,m.differential,zero_mul,zero_add,mul_assoc d h]
    abel
  suffices f : (1+r)*(d * (u*h) + (u*h) * d) = (1+r)*(1 - u*p) by
    simpa only [← mul_assoc,ri,one_mul] using congrArg (fun y => u*y) f
  rw [mul_add,← mul_assoc (1+r) d,e,sub_mul,add_mul,a,mul_assoc d p,b,mul_zero,
    sub_zero,add_zero,mul_assoc d,← mul_assoc (1+r) u,le,one_mul,
    ← mul_assoc (1+r),← mul_assoc (1+r) u,le,one_mul,
    mul_sub,mul_one,← mul_assoc (1+r) u,le,one_mul,m.contraction]

include le ri in
theorem Perturbation.strong :
    (u*p)*(u*p) = u*p ∧ (u*h)*(u*h) = 0 ∧ (u*p)*(u*h) = 0 ∧
    (u*h)*(u*p) = 0 ∧ d*(u*p) = (u*p)*d ∧ p*d = p*d*p := by
  have pc : d*(u*p) = u*p*d := by
    have f : u*p = 1 - (d * (u*h) + u*h * d) := by rw [m.lift le ri,sub_sub_cancel]
    rw [f,mul_sub,sub_mul,mul_one,one_mul,mul_add,add_mul,← mul_assoc d d,
      m.differential,zero_mul,zero_add,mul_assoc (u*h) d,m.differential,mul_zero,
      add_zero,mul_assoc d (u*h)]
  refine ⟨?_,?_,?_,?_,pc,?_⟩
  · rw [← mul_assoc,mul_assoc u p,m.keep le,mul_assoc,m.project]
  · rw [← mul_assoc,mul_assoc u h,m.move le ri,mul_assoc,mul_assoc,m.homotopy,
      mul_zero,mul_zero]
  · rw [← mul_assoc,mul_assoc u p,m.keep le,mul_assoc,m.annihilate,mul_zero]
  · rw [← mul_assoc,mul_assoc u h,m.move le ri,mul_assoc,mul_assoc,m.kill,mul_zero,
      mul_zero]
  · have f := congrArg (fun y => p*y) pc
    dsimp only at f
    rw [← mul_assoc p d,← mul_assoc p (u*p),← mul_assoc p u,m.keep le,m.project] at f
    calc
      _ = p*d*(u*p) := f.symm
      _ = p*d*p := by
        conv_rhs => lhs; rw [← f]
        rw [mul_assoc (p*d) (u*p) p,mul_assoc u p p,m.project]

theorem Perturbation.finite (n : ℕ) (nil : (-r)^(n+1) = 0) :
    let u := inverseSum r n
    d * (u*h) + (u*h)*d = 1 - u*p ∧
    (u*p)*(u*p) = u*p ∧ (u*h)*(u*h) = 0 ∧ (u*p)*(u*h) = 0 ∧
    (u*h)*(u*p) = 0 ∧ d*(u*p) = (u*p)*d ∧ p*d = p*d*p := by
  have l := inverseSum_left r n
  have b := inverseSum_right r n
  rw [nil,sub_zero] at l b
  exact ⟨m.lift l b,m.strong l b⟩

#print axioms Overlap.Fermion.inverseSum
#print axioms Overlap.Fermion.inverseSum_left
#print axioms Overlap.Fermion.inverseSum_right
#print axioms Overlap.Fermion.Perturbation
#print axioms Overlap.Fermion.Perturbation.comm_h
#print axioms Overlap.Fermion.Perturbation.left_p
#print axioms Overlap.Fermion.Perturbation.keep
#print axioms Overlap.Fermion.Perturbation.move
#print axioms Overlap.Fermion.Perturbation.lift
#print axioms Overlap.Fermion.Perturbation.strong
#print axioms Overlap.Fermion.Perturbation.finite

end Overlap.Fermion

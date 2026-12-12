import Lean
import WardFirstMoments

/-!
# Shell counting and norm bounds for compensated Ward-kernel truncation

Completes Stage 2 of `lean/README.md` over exact integer arithmetic:
1. Hypercubic shell bound `(2*r + 1)^d - (2*r - 1)^d <= 2*d * (2*r + 1)^(d - 1)`
   for every dimension `d >= 1` and radius `r >= 1`, plus the exact 4D lattice
   shell identity `(2*r + 1)^4 - (2*r - 1)^4 = 64*r^3 + 16*r`.
2. Exact `l^1` mass bound for the first-moment-preserving dipole stencil of
   `WardFirstMoments` (`stencil_l1_bound`) and bounded-signal operator-error
   bound (`compensated_linf_error_bound`) for the compensated kernel difference.
3. Universal support lower bound `|moment A j| <= R * l1Mass A` for any
   correction kernel `A` supported in `|n_j| <= R` (formalizing the sharpness
   mechanism behind the logarithmic penalty in `WardFirstMoments.md`).
4. Pointwise Taylor remainder bound on functions `f = affine + rem` with
   axis remainder bound `|rem(+-r e_j)| <= M_rem` and tail remainder bound
   `|eval tail rem| <= T_rem`, after clearing `2*r`.
-/

namespace ShellTruncation
open WardFirstMoments

/-- Inductive step for `a^d - b^d <= d * (a - b) * a^(d - 1)` on `0 <= b <= a`. -/
theorem pow_sub_pow_le (a b d : Nat) (hba : b ≤ a) :
    a ^ (d + 1) - b ^ (d + 1) ≤ (d + 1) * (a - b) * a ^ d := by
  induction d with
  | zero =>
    simp
  | succ d ih =>
    have hpow : b ^ (d + 1) ≤ a ^ (d + 1) := Nat.pow_le_pow_left hba (d + 1)
    have h1 : a ^ (d + 2) - b ^ (d + 2)
        = a * (a ^ (d + 1) - b ^ (d + 1)) + (a - b) * b ^ (d + 1) := by
      have ha : a ^ (d + 2) = a * a ^ (d + 1) := by
        rw [Nat.pow_succ, Nat.mul_comm]
      have hb : b ^ (d + 2) = b * b ^ (d + 1) := by
        rw [Nat.pow_succ, Nat.mul_comm]
      rw [ha, hb, Nat.mul_sub_left_distrib, Nat.sub_mul]
      have hmid : b * b ^ (d + 1) ≤ a * b ^ (d + 1) := Nat.mul_le_mul_right _ hba
      have htop : a * b ^ (d + 1) ≤ a * a ^ (d + 1) := Nat.mul_le_mul_left _ hpow
      omega
    have h2 : a * (a ^ (d + 1) - b ^ (d + 1)) ≤ a * ((d + 1) * (a - b) * a ^ d) :=
      Nat.mul_le_mul_left a ih
    have h2' : a * ((d + 1) * (a - b) * a ^ d) = (d + 1) * (a - b) * a ^ (d + 1) := by
      rw [Nat.pow_succ]
      ac_rfl
    have h3 : (a - b) * b ^ (d + 1) ≤ 1 * (a - b) * a ^ (d + 1) := by
      rw [Nat.one_mul]
      exact Nat.mul_le_mul_left (a - b) hpow
    rw [h1]
    have hsum := Nat.add_le_add (h2' ▸ h2) h3
    have hrhs : (d + 1) * (a - b) * a ^ (d + 1) + 1 * (a - b) * a ^ (d + 1)
        = (d + 2) * (a - b) * a ^ (d + 1) := by
      have hd : d + 2 = (d + 1) + 1 := rfl
      rw [hd, Nat.add_mul (d + 1) 1, Nat.add_mul ((d + 1) * (a - b)) (1 * (a - b))]
    exact hrhs ▸ hsum

/-- Face-cover bound on the `(d+1)`-dimensional `l^infty` shell at radius `r >= 1`:
    `(2*r + 1)^(d + 1) - (2*r - 1)^(d + 1) <= 2*(d + 1) * (2*r + 1)^d`. -/
theorem shell_face_bound (d r : Nat) (hr : 1 ≤ r) :
    (2 * r + 1) ^ (d + 1) - (2 * r - 1) ^ (d + 1)
      ≤ 2 * (d + 1) * (2 * r + 1) ^ d := by
  have hba : 2 * r - 1 ≤ 2 * r + 1 := by omega
  have hdiff : (2 * r + 1) - (2 * r - 1) = 2 := by omega
  have h := pow_sub_pow_le (2 * r + 1) (2 * r - 1) d hba
  rw [hdiff] at h
  have hcomm : (d + 1) * 2 * (2 * r + 1) ^ d = 2 * (d + 1) * (2 * r + 1) ^ d := by
    ac_rfl
  exact hcomm ▸ h

/-- Exact 4D spacetime lattice `l^infty` shell cardinality:
    `(2*r + 1)^4 - (2*r - 1)^4 = 64*r^3 + 16*r` for every integer `r`. -/
theorem shell_4d_exact (r : Int) :
    (2 * r + 1) ^ 4 - (2 * r - 1) ^ 4 = 64 * r ^ 3 + 16 * r := by
  have hp4 (x : Int) : x ^ 4 = x * x * x * x := by
    simp [Int.pow_succ, Int.mul_assoc]
  have hp3 (x : Int) : x ^ 3 = x * x * x := by
    simp [Int.pow_succ, Int.mul_assoc]
  rw [hp4, hp4, hp3]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.mul_neg, Int.neg_mul,
    Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one, Int.mul_assoc,
    Int.mul_left_comm, Int.mul_comm]
  simp only [← Int.mul_assoc]
  omega

/-- Discrete `l^1` mass of a finite kernel list. -/
def l1Mass {d : Nat} (xs : Kernel d) : Nat :=
  (xs.map fun x => x.1.natAbs).sum

theorem l1Mass_append {d : Nat} (xs ys : Kernel d) :
    l1Mass (xs ++ ys) = l1Mass xs + l1Mass ys := by
  induction xs with
  | nil => simp [l1Mass]
  | cons x xs ih =>
    simp only [l1Mass, List.cons_append, List.map_cons, List.sum_cons] at ih ⊢
    omega

/-- Triangle inequality `|eval xs f| <= M * l1Mass xs` for bounded signals `|f| <= M`. -/
theorem eval_bound_of_linf {d : Nat} (xs : Kernel d) (f : Offset d → Int) (M : Nat)
    (hf : ∀ x ∈ xs, (f x.2).natAbs ≤ M) :
    (eval xs f).natAbs ≤ M * l1Mass xs := by
  induction xs with
  | nil => simp [eval, l1Mass]
  | cons x xs ih =>
    have hx := hf x List.mem_cons_self
    have htail := ih (fun y hy => hf y (List.mem_cons_of_mem x hy))
    have hterm : (x.1 * f x.2).natAbs ≤ M * x.1.natAbs := by
      rw [Int.natAbs_mul, Nat.mul_comm M]
      exact Nat.mul_le_mul_left x.1.natAbs hx
    simp only [eval, l1Mass, List.map_cons, List.sum_cons]
    rw [Nat.mul_add]
    exact Nat.le_trans (Int.natAbs_add_le _ _) (Nat.add_le_add hterm htail)

/-- Universal moment lower bound (`WardFirstMoments.md`): any kernel `A`
    supported in `|n_j| <= R` obeys `|moment A j| <= R * l1Mass A`. -/
theorem moment_support_lower_bound {d : Nat} (A : Kernel d) (j : Fin d) (R : Nat)
    (hsupp : ∀ x ∈ A, (x.2 j).natAbs ≤ R) :
    (moment A j).natAbs ≤ R * l1Mass A := by
  exact eval_bound_of_linf A (fun n => n j) R hsupp

private theorem dipole_l1Mass {d : Nat} (js : List (Fin d)) (r : Int) (xs : Kernel d) :
    l1Mass (js.flatMap (fun j => [(moment xs j, axis r j), (-moment xs j, axis (-r) j)]))
      = 2 * (js.map fun j => (moment xs j).natAbs).sum := by
  induction js with
  | nil => simp [l1Mass]
  | cons j js ih =>
    simp only [List.flatMap_cons]
    have hsplit :
        [(moment xs j, axis r j), (-moment xs j, axis (-r) j)] ++
          js.flatMap (fun k => [(moment xs k, axis r k), (-moment xs k, axis (-r) k)])
        = [(moment xs j, axis r j), (-moment xs j, axis (-r) j)] ++
          js.flatMap (fun k => [(moment xs k, axis r k), (-moment xs k, axis (-r) k)]) := rfl
    rw [l1Mass_append, ih]
    simp only [l1Mass, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Int.natAbs_neg]
    omega

/-- `l^1` mass of the scaled moment-preserving stencil `stencil js r tail`:
    `l1Mass (stencil js r tail) <= 2*|r| * l1Mass tail + 2 * sum_{j in js} |moment tail j|`. -/
theorem stencil_l1_bound {d : Nat} (js : List (Fin d)) (r : Int) (tail : Kernel d) :
    l1Mass (stencil js r tail)
      ≤ (2 * r.natAbs) * l1Mass tail + 2 * (js.map fun j => (moment tail j).natAbs).sum := by
  unfold stencil
  have hhead : (((2 * r) * eval tail (fun _ => 1)).natAbs) ≤ (2 * r.natAbs) * l1Mass tail := by
    have hm := eval_bound_of_linf tail (fun _ => 1) 1 (fun _ _ => by simp)
    rw [Nat.one_mul] at hm
    rw [Int.natAbs_mul, Int.natAbs_mul]
    have h2 : (2 : Int).natAbs = 2 := rfl
    rw [h2]
    exact Nat.mul_le_mul_left (2 * r.natAbs) hm
  change ((2 * r) * eval tail (fun _ => 1)).natAbs +
      l1Mass (js.flatMap (fun j => [(moment tail j, axis r j), (-moment tail j, axis (-r) j)]))
    ≤ _
  rw [dipole_l1Mass]
  exact Nat.add_le_add_right hhead _

/-- Operator / `l^infty` truncation error of the affine-compensated kernel on
    `f = affine js b s + rem`: the affine piece cancels identically and only
    `rem` on `tail` and on `stencil js r tail` contributes. -/
theorem compensated_remainder_identity {d : Nat} (js : List (Fin d)) (r : Int)
    (keep tail : Kernel d) (b : Int) (s : Offset d) (rem : Offset d → Int)
    (h : js.Nodup) :
    (2 * r) * eval keep (fun n => affine js b s n + rem n)
      + eval (stencil js r tail) (fun n => affine js b s n + rem n)
      - (2 * r) * eval (keep ++ tail) (fun n => affine js b s n + rem n)
    = eval (stencil js r tail) rem - (2 * r) * eval tail rem := by
  have hadd {xs : Kernel d} :
      eval xs (fun n => affine js b s n + rem n) = eval xs (affine js b s) + eval xs rem := by
    induction xs with
    | nil => rfl
    | cons x xs ih =>
      simp only [eval, List.map_cons, List.sum_cons, Int.mul_add] at ih ⊢
      omega
  have happ {xs ys : Kernel d} (g : Offset d → Int) :
      eval (xs ++ ys) g = eval xs g + eval ys g := by
    induction xs with
    | nil => simp [eval]
    | cons x xs ih =>
      simp only [eval, List.cons_append, List.map_cons, List.sum_cons] at ih ⊢
      omega
  have haff := corrected_affine js r keep tail b s h
  rw [happ (affine js b s)] at haff
  rw [hadd, hadd, hadd, happ (affine js b s), happ rem]
  simp only [Int.mul_add] at haff ⊢
  omega

/-- Combined `C^2` Taylor remainder bound after clearing `2*r`: if `rem(0) = 0`,
    `|rem(n)| <= M_rem` on `|n| <= |r|` (e.g. `C * r^2`), and weighted tail remainder
    `|eval tail rem| <= T_rem`, then the scaled compensated error is bounded by
    `2 * M_rem * sum_{j in js} |moment tail j| + 2 * |r| * T_rem`. -/
theorem compensated_quadratic_bound {d : Nat} (js : List (Fin d)) (r : Int)
    (keep tail : Kernel d) (b : Int) (s : Offset d) (rem : Offset d → Int)
    (M_rem T_rem : Nat) (h : js.Nodup) (h0 : rem (fun _ => 0) = 0)
    (haxis : ∀ j ∈ js, (rem (axis r j)).natAbs ≤ M_rem ∧ (rem (axis (-r) j)).natAbs ≤ M_rem)
    (htail : (eval tail rem).natAbs ≤ T_rem) :
    ((2 * r) * eval keep (fun n => affine js b s n + rem n)
      + eval (stencil js r tail) (fun n => affine js b s n + rem n)
      - (2 * r) * eval (keep ++ tail) (fun n => affine js b s n + rem n)).natAbs
    ≤ 2 * M_rem * (js.map fun j => (moment tail j).natAbs).sum + (2 * r.natAbs) * T_rem := by
  rw [compensated_remainder_identity js r keep tail b s rem h]
  have hst : (eval (stencil js r tail) rem).natAbs
      ≤ 2 * M_rem * (js.map fun j => (moment tail j).natAbs).sum := by
    unfold stencil
    have hcons : eval (((2 * r) * eval tail (fun _ => 1), fun _ => 0) ::
        js.flatMap (fun j => [(moment tail j, axis r j), (-moment tail j, axis (-r) j)])) rem
      = eval (js.flatMap (fun j => [(moment tail j, axis r j), (-moment tail j, axis (-r) j)])) rem := by
      simp [eval, h0]
    rw [hcons]
    clear h keep b s h0 htail hcons
    induction js with
    | nil => simp [eval]
    | cons j js ih =>
      obtain ⟨hpos, hneg⟩ := haxis j List.mem_cons_self
      have hsub := ih (fun k hk => haxis k (List.mem_cons_of_mem j hk))
      have happ (xs ys : Kernel d) : eval (xs ++ ys) rem = eval xs rem + eval ys rem := by
        induction xs with
        | nil => simp [eval]
        | cons x xs ih2 =>
          simp only [eval, List.cons_append, List.map_cons, List.sum_cons] at ih2 ⊢
          omega
      simp only [List.flatMap_cons]
      rw [happ]
      have hpair : (eval [(moment tail j, axis r j), (-moment tail j, axis (-r) j)] rem).natAbs
          ≤ 2 * M_rem * (moment tail j).natAbs := by
        simp only [eval, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Int.add_zero]
        have h1 : (moment tail j * rem (axis r j)).natAbs ≤ M_rem * (moment tail j).natAbs := by
          rw [Int.natAbs_mul, Nat.mul_comm M_rem]
          exact Nat.mul_le_mul_left _ hpos
        have h2 : (-moment tail j * rem (axis (-r) j)).natAbs ≤ M_rem * (moment tail j).natAbs := by
          rw [Int.natAbs_mul, Int.natAbs_neg, Nat.mul_comm M_rem]
          exact Nat.mul_le_mul_left _ hneg
        have h12 := Nat.le_trans (Int.natAbs_add_le _ _) (Nat.add_le_add h1 h2)
        have h2m : M_rem * (moment tail j).natAbs + M_rem * (moment tail j).natAbs
            = 2 * M_rem * (moment tail j).natAbs := by
          rw [← Nat.two_mul, Nat.mul_assoc]
        exact h2m ▸ h12
      simp only [List.map_cons, List.sum_cons, Nat.mul_add]
      exact Nat.le_trans (Int.natAbs_add_le _ _) (Nat.add_le_add hpair hsub)
  have htr : (-((2 * r) * eval tail rem)).natAbs ≤ (2 * r.natAbs) * T_rem := by
    rw [Int.natAbs_neg, Int.natAbs_mul, Int.natAbs_mul]
    have h2 : (2 : Int).natAbs = 2 := rfl
    rw [h2]
    exact Nat.mul_le_mul_left (2 * r.natAbs) htail
  rw [Int.sub_eq_add_neg]
  exact Nat.le_trans (Int.natAbs_add_le _ _) (Nat.add_le_add hst htr)

/-- Bounded-signal operator truncation error (`WardFirstMoments.md` Eq. after l.45):
    for any signal `|f(n)| <= M` on the supports of `tail` and `stencil js r tail`,
    the scaled difference between `(2*r)*keep + stencil js r tail` and `(2*r)*(keep ++ tail)`
    is bounded by `M * ((4 * r.natAbs) * l1Mass tail + 2 * sum_{j in js} |moment tail j|)`. -/
theorem compensated_linf_error_bound {d : Nat} (js : List (Fin d)) (r : Int)
    (keep tail : Kernel d) (f : Offset d → Int) (M : Nat)
    (htail : ∀ x ∈ tail, (f x.2).natAbs ≤ M)
    (hst : ∀ x ∈ stencil js r tail, (f x.2).natAbs ≤ M) :
    ((2 * r) * eval keep f + eval (stencil js r tail) f
      - (2 * r) * eval (keep ++ tail) f).natAbs
    ≤ M * ((4 * r.natAbs) * l1Mass tail + 2 * (js.map fun j => (moment tail j).natAbs).sum) := by
  have happ : eval (keep ++ tail) f = eval keep f + eval tail f := by
    induction keep with
    | nil => simp [eval]
    | cons x xs ih =>
      simp only [eval, List.cons_append, List.map_cons, List.sum_cons] at ih ⊢
      omega
  have hcancel :
      (2 * r) * eval keep f + eval (stencil js r tail) f - (2 * r) * eval (keep ++ tail) f
      = eval (stencil js r tail) f + (-((2 * r) * eval tail f)) := by
    rw [happ, Int.mul_add]
    omega
  rw [hcancel]
  have hb1 : (eval (stencil js r tail) f).natAbs ≤ M * l1Mass (stencil js r tail) :=
    eval_bound_of_linf (stencil js r tail) f M hst
  have hb1' : M * l1Mass (stencil js r tail)
      ≤ M * ((2 * r.natAbs) * l1Mass tail + 2 * (js.map fun j => (moment tail j).natAbs).sum) :=
    Nat.mul_le_mul_left M (stencil_l1_bound js r tail)
  have hb2 : (-((2 * r) * eval tail f)).natAbs ≤ M * ((2 * r.natAbs) * l1Mass tail) := by
    rw [Int.natAbs_neg, Int.natAbs_mul, Int.natAbs_mul]
    have h2 : (2 : Int).natAbs = 2 := rfl
    rw [h2]
    have ht := eval_bound_of_linf tail f M htail
    have hmul := Nat.mul_le_mul_left (2 * r.natAbs) ht
    have hassoc : 2 * r.natAbs * (M * l1Mass tail) = M * (2 * r.natAbs * l1Mass tail) := by
      ac_rfl
    exact hassoc ▸ hmul
  have htot := Nat.le_trans (Int.natAbs_add_le _ _) (Nat.add_le_add (Nat.le_trans hb1 hb1') hb2)
  have hrhs :
      M * (2 * r.natAbs * l1Mass tail + 2 * (js.map fun j => (moment tail j).natAbs).sum)
        + M * (2 * r.natAbs * l1Mass tail)
      = M * (4 * r.natAbs * l1Mass tail + 2 * (js.map fun j => (moment tail j).natAbs).sum) := by
    rw [← Nat.mul_add]
    congr 1
    have h42 : 4 * r.natAbs * l1Mass tail = 2 * r.natAbs * l1Mass tail + 2 * r.natAbs * l1Mass tail := by
      rw [show 4 * r.natAbs = 2 * r.natAbs + 2 * r.natAbs by omega, Nat.add_mul]
    omega
  exact hrhs ▸ htot

/-- Concrete 4D radius-2 shell check: `5^4 - 3^4 = 544 = 64*8 + 16*2`. -/
example : (2 * (2 : Int) + 1) ^ 4 - (2 * (2 : Int) - 1) ^ 4 = 544 := by decide

#print axioms pow_sub_pow_le
#print axioms shell_face_bound
#print axioms shell_4d_exact
#print axioms l1Mass_append
#print axioms eval_bound_of_linf
#print axioms moment_support_lower_bound
#print axioms stencil_l1_bound
#print axioms compensated_remainder_identity
#print axioms compensated_quadratic_bound
#print axioms compensated_linf_error_bound

end ShellTruncation

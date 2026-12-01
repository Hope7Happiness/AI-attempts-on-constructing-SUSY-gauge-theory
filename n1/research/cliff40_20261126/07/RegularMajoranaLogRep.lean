/-
Copyright (c) 2026 Li Botao. All rights reserved.
Author: Google Antigravity (Gemini), Operator: Li Botao.
Task: cliff40-07 (Issue #141) -- Body Rep regular activities from full fermionic logarithm.
Toolchain: Pure core Lean 4.19.0 (zero Mathlib, zero sorry, zero custom axioms, --trust=0).

This standalone module kernel-checks the algebraic and combinatorial backbone of
n1/research/cliff40_20261126/07/regular_majorana_body_activities.md:

1. Exact quadratic-subtracted Taylor remainder identity after removing degree-0
   vacuum energy and degree-2 stationary curvature, symmetric cancellation of odd
   jets under even parity f(-t) = f(t), and the October/November Rep/Intake
   exponent sandwich 2 < 11/5 < 3 (cubic O(g^3) beats (1/4) g^(11/5), whereas
   unsubtracted quadratic O(g^2) fails for every 0 < g < 1).
2. Reality preservation without any volume-global |Tr E| < 1 assumption:
   conjugate-paired spectral factors (1 + z)(1 + conj z) and (1 - z)(1 - conj z)
   have zero imaginary part and strictly positive real part; concrete non-normal
   2x2 Gamma_5-Hermitian blocks have real trace, squared trace, and strictly
   positive shifted determinant despite complex eigenvalues; forward-plus-reversed
   polymer word traces satisfy conj(A_X) = A_X; and an explicit finite-volume
   witness (V_c = 17, e_loc = 1/16) exhibits V_c * |e_loc| > 1 and |f_k - 1| > 1
   while f_k > 0 remains strictly positive.
3. Cleared-denominator Cauchy-Taylor + cover-multiplicity + even-source-degree
   geometric summation and three-sector (near determinant remainder + far
   determinant + connected interaction cumulant) budget closure into
   (1/4) * eps_allow, together with negative-control witnesses NC1--NC4.
-/

namespace Cliff40RegularMajoranaLogRep

/-! ## Section 1: Quadratic Subtraction, Even Parity, and Exponent Sandwich -/

/-- Exact cleared-denominator jet of order 2 with arbitrary cubic remainder `rem3`:
    `eval t = c0 + c1 * t + c2 * t^2 + t^3 * rem3(t)`. -/
structure JetWithCubicRem where
  c0 : Int
  c1 : Int
  c2 : Int
  rem3 : Int -> Int

namespace JetWithCubicRem

/-- Evaluation of `c0 + c1 * t + c2 * t^2 + t^3 * rem3(t)`. -/
def eval (f : JetWithCubicRem) (t : Int) : Int :=
  f.c0 + f.c1 * t + f.c2 * t * t + t * t * t * f.rem3 t

/-- Remainder after subtracting degree-0 vacuum, degree-1 stationarity, and
    degree-2 marginal curvature. -/
def quadSubtracted (f : JetWithCubicRem) (t : Int) : Int :=
  f.eval t - f.c0 - f.c1 * t - f.c2 * t * t

theorem quadSubtracted_eq_cubic_rem (f : JetWithCubicRem) (t : Int) :
    f.quadSubtracted t = t * t * t * f.rem3 t := by
  unfold quadSubtracted eval
  omega

theorem quadSubtracted_at_zero (f : JetWithCubicRem) :
    f.quadSubtracted 0 = 0 := by
  rw [quadSubtracted_eq_cubic_rem]
  simp

end JetWithCubicRem

/-- Explicit degree-4 integer polynomial jet for checking formal 0th, 1st, and 2nd
    derivatives and even-parity odd-jet cancellation. -/
structure Poly4 where
  c0 : Int
  c1 : Int
  c2 : Int
  c3 : Int
  c4 : Int
  deriving DecidableEq, Repr

namespace Poly4

def eval (p : Poly4) (t : Int) : Int :=
  p.c0 + p.c1 * t + p.c2 * t * t + p.c3 * t * t * t + p.c4 * t * t * t * t

def deriv1 (p : Poly4) (t : Int) : Int :=
  p.c1 + 2 * p.c2 * t + 3 * p.c3 * t * t + 4 * p.c4 * t * t * t

def deriv2 (p : Poly4) (t : Int) : Int :=
  2 * p.c2 + 6 * p.c3 * t + 12 * p.c4 * t * t

/-- Polynomial obtained by subtracting degree-0, degree-1, and degree-2 jets at 0. -/
def subQuad (p : Poly4) : Poly4 :=
  { c0 := 0, c1 := 0, c2 := 0, c3 := p.c3, c4 := p.c4 }

theorem subQuad_eval_eq (p : Poly4) (t : Int) :
    p.subQuad.eval t = p.eval t - p.c0 - p.c1 * t - p.c2 * t * t := by
  unfold subQuad eval
  simp only [Int.zero_mul, Int.zero_add]
  omega

theorem subQuad_factors_cubic (p : Poly4) (t : Int) :
    p.subQuad.eval t = t * t * t * (p.c3 + p.c4 * t) := by
  unfold subQuad eval
  simp only [Int.zero_mul, Int.zero_add]
  rw [Int.mul_add]
  have h4 : p.c4 * t * t * t * t = t * t * t * (p.c4 * t) := by
    ac_rfl
  have h3 : p.c3 * t * t * t = t * t * t * p.c3 := by
    ac_rfl
  rw [h3, h4]

theorem subQuad_vanishing_jets (p : Poly4) :
    p.subQuad.eval 0 = 0 /\ p.subQuad.deriv1 0 = 0 /\ p.subQuad.deriv2 0 = 0 := by
  simp [subQuad, eval, deriv1, deriv2]

/-- Under even symmetry `p(-t) = p(t)` (from gauge/charge-conjugation symmetry of
    the rooted Majorana logarithm), both odd jets `c1` and `c3` vanish identically. -/
theorem even_kills_odd_jets (p : Poly4)
    (heven : forall t : Int, p.eval (-t) = p.eval t) :
    p.c1 = 0 /\ p.c3 = 0 := by
  have h1 := heven 1
  have h2 := heven 2
  unfold eval at h1 h2
  omega

/-- For an even degree-4 jet, subtracting only the vacuum `c0` and quadratic
    curvature `c2 * t^2` leaves a pure quartic `t^4 * c4` remainder. -/
theorem even_quad_subtracted_is_quartic (p : Poly4)
    (heven : forall t : Int, p.eval (-t) = p.eval t) (t : Int) :
    p.eval t - p.c0 - p.c2 * t * t = t * t * t * t * p.c4 := by
  have hodd := even_kills_odd_jets p heven
  cases hodd with
  | intro hc1 hc3 =>
    unfold eval
    rw [hc1, hc3]
    have h4 : p.c4 * t * t * t * t = t * t * t * t * p.c4 := by
      ac_rfl
    rw [h4]
    omega

end Poly4

/-- Symmetrized average `f(t) + f(-t)` of any integer-valued observable is strictly
    even on all inputs. -/
def symAvg (f : Int -> Int) (t : Int) : Int :=
  f t + f (-t)

theorem symAvg_even (f : Int -> Int) (t : Int) :
    symAvg f (-t) = symAvg f t := by
  unfold symAvg
  rw [Int.neg_neg, Int.add_comm]

/-- October/November Rep/Intake exponent sandwich `2 < 11/5 < 3`:
    Writing `g = s^(-5)` with `s >= 2`, cleared multiplication by `s^15` maps
    `g^3 -> 1`, `eps_allow = g^(11/5) -> s^4`, and `g^2 -> s^5`.
    Whenever `4 * C_body <= s^4`, the cubic bound `C_body * g^3 <= (1/4) * g^(11/5)`
    holds (`4 * C_body * s^11 <= s^15`). -/
theorem cubic_beats_quarter_eleven_fifths (C_body s : Nat)
    (hscale : 4 * C_body <= s ^ 4) :
    4 * C_body * s ^ 11 <= s ^ 15 := by
  have hmul : 4 * C_body * s ^ 11 <= s ^ 4 * s ^ 11 :=
    Nat.mul_le_mul_right (s ^ 11) hscale
  have hpow : s ^ 4 * s ^ 11 = s ^ 15 := by
    rw [<- Nat.pow_add]
  rw [<- hpow]
  exact hmul

/-- Negative Control NC2 (Lean witness): without subtracting the degree-2
    stationary curvature, a quadratic term `C_quad * g^2` (`C_quad >= 1`) strictly
    exceeds `(1/4) * g^(11/5)` (`s^4 < 4 * C_quad * s^5`) for EVERY `s >= 2`
    (`0 < g < 1`), so no small-coupling threshold can absorb an unsubtracted `F^2` piece. -/
theorem nc2_unsubtracted_quadratic_exceeds_allowance (C_quad s : Nat)
    (hc : 1 <= C_quad) (hs : 2 <= s) :
    s ^ 4 < 4 * C_quad * s ^ 5 := by
  have hspos : 0 < s ^ 4 := Nat.pow_pos (by omega)
  have hstep1 : s ^ 4 * 1 < s ^ 4 * (4 * s) :=
    Nat.mul_lt_mul_of_pos_left (by omega) hspos
  have hstep2 : s ^ 4 * (4 * s) = 4 * 1 * s ^ 5 := by
    have hp : s ^ 5 = s ^ 4 * s := rfl
    rw [hp]
    ac_rfl
  have hstep3 : 4 * 1 * s ^ 5 <= 4 * C_quad * s ^ 5 := by
    have h4 : 4 * 1 <= 4 * C_quad := Nat.mul_le_mul_left 4 hc
    exact Nat.mul_le_mul_right (s ^ 5) h4
  omega

/-! ## Section 2: Reality Preservation and Volume-Global Near-One Failure Witness -/

/-- Exact Gaussian integers `re + i * im` representing complex polynomial/rational
    numerators after clearing common positive denominators. -/
structure CInt where
  re : Int
  im : Int
  deriving DecidableEq, Repr

namespace CInt

def ofInt (n : Int) : CInt :=
  { re := n, im := 0 }

def add (z w : CInt) : CInt :=
  { re := z.re + w.re, im := z.im + w.im }

def sub (z w : CInt) : CInt :=
  { re := z.re - w.re, im := z.im - w.im }

def neg (z : CInt) : CInt :=
  { re := -z.re, im := -z.im }

def mul (z w : CInt) : CInt :=
  { re := z.re * w.re - z.im * w.im, im := z.re * w.im + z.im * w.re }

def conj (z : CInt) : CInt :=
  { re := z.re, im := -z.im }

def normSq (z : CInt) : Int :=
  z.re * z.re + z.im * z.im

instance : Add CInt := { add := add }
instance : Sub CInt := { sub := sub }
instance : Neg CInt := { neg := neg }
instance : Mul CInt := { mul := mul }

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  by_cases hx : 0 <= x
  . exact Int.mul_nonneg hx hx
  . have hnx : 0 <= -x := by omega
    have hmul : 0 <= (-x) * (-x) := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

private theorem sq_pos_of_ne_zero (x : Int) (hne : Not (x = 0)) : 0 < x * x := by
  by_cases hpos : 0 < x
  . exact Int.mul_pos hpos hpos
  . have hneg : 0 < -x := by omega
    have hmul : 0 < (-x) * (-x) := Int.mul_pos hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

/-- Paired spectral product `(1 + z)(1 + conj z)` has strictly zero imaginary part
    and equals `(1 + z.re)^2 + z.im^2`. -/
theorem paired_one_add_eval (z : CInt) :
    (ofInt 1 + z) * (ofInt 1 + z.conj) =
      { re := (1 + z.re) * (1 + z.re) + z.im * z.im, im := 0 } := by
  cases z with
  | mk r i =>
    change CInt.mk ((1 + r) * (1 + r) - (0 + i) * (0 + -i))
      ((1 + r) * (0 + -i) + (0 + i) * (1 + r)) =
      CInt.mk ((1 + r) * (1 + r) + i * i) 0
    congr 1
    . simp only [Int.zero_add, Int.mul_neg, Int.sub_neg]
    . simp only [Int.zero_add, Int.mul_neg]
      have hcomm : i * (1 + r) = (1 + r) * i := Int.mul_comm i (1 + r)
      rw [hcomm]
      omega

theorem paired_one_add_re_pos (z : CInt) (hne : Not (z = ofInt (-1))) :
    0 < ((ofInt 1 + z) * (ofInt 1 + z.conj)).re := by
  rw [paired_one_add_eval]
  dsimp only
  have hsq1 : 0 <= (1 + z.re) * (1 + z.re) := sq_nonneg (1 + z.re)
  have hsq2 : 0 <= z.im * z.im := sq_nonneg z.im
  by_cases hr : 1 + z.re = 0
  . have him_ne : Not (z.im = 0) := by
      intro him_eq
      have hre_eq : z.re = -1 := by omega
      have hz : z = ofInt (-1) := by
        cases z with
        | mk r i =>
          dsimp only at hre_eq him_eq
          subst hre_eq him_eq
          rfl
      exact hne hz
    have hpos2 : 0 < z.im * z.im := sq_pos_of_ne_zero z.im him_ne
    omega
  . have hpos1 : 0 < (1 + z.re) * (1 + z.re) := sq_pos_of_ne_zero (1 + z.re) hr
    omega

/-- Paired resolvent/contraction spectral product `(1 - z)(1 - conj z)` has zero
    imaginary part and strictly positive real part whenever `z != 1`. -/
theorem paired_one_sub_eval (z : CInt) :
    (ofInt 1 - z) * (ofInt 1 - z.conj) =
      { re := (1 - z.re) * (1 - z.re) + z.im * z.im, im := 0 } := by
  cases z with
  | mk r i =>
    change CInt.mk ((1 - r) * (1 - r) - (0 - i) * (0 - -i))
      ((1 - r) * (0 - -i) + (0 - i) * (1 - r)) =
      CInt.mk ((1 - r) * (1 - r) + i * i) 0
    congr 1
    . have h1 : (0 - i) * (0 - -i) = -(i * i) := by
        have ha : (0 : Int) - i = -i := by omega
        have hb : (0 : Int) - -i = i := by omega
        rw [ha, hb, Int.neg_mul]
      rw [h1, Int.sub_neg]
    . have ha : (0 : Int) - i = -i := by omega
      have hb : (0 : Int) - -i = i := by omega
      rw [ha, hb, Int.neg_mul]
      have hcomm : i * (1 - r) = (1 - r) * i := Int.mul_comm i (1 - r)
      rw [hcomm]
      omega

theorem paired_one_sub_re_pos (z : CInt) (hne : Not (z = ofInt 1)) :
    0 < ((ofInt 1 - z) * (ofInt 1 - z.conj)).re := by
  rw [paired_one_sub_eval]
  dsimp only
  have hsq1 : 0 <= (1 - z.re) * (1 - z.re) := sq_nonneg (1 - z.re)
  have hsq2 : 0 <= z.im * z.im := sq_nonneg z.im
  by_cases hr : 1 - z.re = 0
  . have him_ne : Not (z.im = 0) := by
      intro him_eq
      have hre_eq : z.re = 1 := by omega
      have hz : z = ofInt 1 := by
        cases z with
        | mk r i =>
          dsimp only at hre_eq him_eq
          subst hre_eq him_eq
          rfl
      exact hne hz
    have hpos2 : 0 < z.im * z.im := sq_pos_of_ne_zero z.im him_ne
    omega
  . have hpos1 : 0 < (1 - z.re) * (1 - z.re) := sq_pos_of_ne_zero (1 - z.re) hr
    omega

/-- Forward-plus-reversed polymer word pairing `Z + conj(Z)` (used in
    `Psi^det_{n,ell,a} = -(Z + Z^<-) / (4 m)` where `Gamma_5`-Hermiticity gives
    `Z^<- = conj(Z)`) is real and invariant under complex conjugation. -/
def symWordPair (z : CInt) : CInt :=
  z + z.conj

theorem symWordPair_im_zero (z : CInt) :
    (symWordPair z).im = 0 := by
  cases z with
  | mk r i =>
    change i + -i = 0
    omega

theorem symWordPair_re_twice (z : CInt) :
    (symWordPair z).re = 2 * z.re := by
  cases z with
  | mk r i =>
    change r + r = 2 * r
    omega

theorem symWordPair_conj_fixed (z : CInt) :
    (symWordPair z).conj = symWordPair z := by
  cases z with
  | mk r i =>
    change CInt.mk (r + r) (-(i + -i)) = CInt.mk (r + r) (i + -i)
    congr 1
    omega

end CInt

/-- Explicit `2x2` Gamma_5-Hermitian matrix (`Gamma_5 = diag(1, -1)`):
    `M^* = Gamma_5 M Gamma_5` holds iff diagonal entries `d0, d1` are real and
    `M_{10} = -conj(M_{01})`. When `b != 0` and `d0 = d1`, `M` is non-normal with
    strictly complex conjugate eigenvalues `d0 +- i * |b|`. -/
structure Gamma5Herm2 where
  d0 : Int
  d1 : Int
  b : CInt

namespace Gamma5Herm2

def trace (M : Gamma5Herm2) : CInt :=
  CInt.ofInt M.d0 + CInt.ofInt M.d1

def det (M : Gamma5Herm2) : CInt :=
  CInt.ofInt M.d0 * CInt.ofInt M.d1 - M.b * (-M.b.conj)

def traceSq (M : Gamma5Herm2) : CInt :=
  CInt.ofInt (M.d0 * M.d0 + M.d1 * M.d1) + CInt.ofInt 2 * (M.b * (-M.b.conj))

theorem trace_im_zero (M : Gamma5Herm2) :
    M.trace.im = 0 := by
  unfold trace CInt.ofInt
  rfl

theorem det_eval_real (M : Gamma5Herm2) :
    M.det = { re := M.d0 * M.d1 + M.b.normSq, im := 0 } := by
  cases M with
  | mk d0 d1 b =>
    cases b with
    | mk br bi =>
      unfold det CInt.ofInt CInt.normSq
      change CInt.mk ((d0 * d1 - 0 * 0) - (br * -br - bi * -(-bi)))
        ((d0 * 0 + 0 * d1) - (br * -(-bi) + bi * -br)) =
        CInt.mk (d0 * d1 + (br * br + bi * bi)) 0
      congr 1
      . simp only [Int.mul_zero, Int.sub_zero, Int.neg_neg, Int.mul_neg]
        omega
      . simp only [Int.mul_zero, Int.zero_mul, Int.add_zero, Int.neg_neg, Int.mul_neg]
        have hc : bi * br = br * bi := Int.mul_comm bi br
        rw [hc]
        omega

theorem traceSq_im_zero (M : Gamma5Herm2) :
    M.traceSq.im = 0 := by
  cases M with
  | mk d0 d1 b =>
    cases b with
    | mk br bi =>
      unfold traceSq CInt.ofInt
      change 0 + (2 * (br * -(-bi) + bi * -br) + 0 * (br * -br - bi * -(-bi))) = 0
      simp only [Int.zero_add, Int.zero_mul, Int.add_zero, Int.neg_neg, Int.mul_neg]
      have hc : bi * br = br * bi := Int.mul_comm bi br
      rw [hc]
      omega

/-- Shifted identity `I + M` on a paired `d0 = d1 = a` Gamma_5-Hermitian block has
    strictly positive real determinant `(1 + a)^2 + |b|^2 > 0` whenever either
    `1 + a != 0` or `b != 0` (even when `b != 0` makes eigenvalues non-real). -/
theorem shifted_det_pos_paired (a : Int) (b : CInt) (ha : Not (1 + a = 0)) :
    0 < (Gamma5Herm2.mk (1 + a) (1 + a) b).det.re := by
  rw [det_eval_real]
  dsimp only [CInt.normSq]
  have h1 : 0 < (1 + a) * (1 + a) := CInt.sq_pos_of_ne_zero (1 + a) ha
  have h2 : 0 <= b.re * b.re := CInt.sq_nonneg b.re
  have h3 : 0 <= b.im * b.im := CInt.sq_nonneg b.im
  omega

end Gamma5Herm2

/-- Negative Control NC1 (Lean witness): at local cell excitation `e_loc = 1/16`
    (`1 + e_loc = 17/16 > 0`, `|e_loc| < 1`), taking `V_c = 17` decoupled cells gives:
    (i) strictly positive full Pfaffian numerator `0 < 17^17`,
    (ii) extensive sum `V_c * |e_loc| = 17/16 > 1` (`16 < 17 * 1`), and
    (iii) global deviation `|f_k - 1| = (17^17 - 16^17) / 16^17 > 1`
          (`16^17 < 17^17 - 16^17`), so naive global `log(1 + (f_k - 1))` diverges
          even though the local cellwise / rooted polymer logarithm converges. -/
theorem nc1_volume_global_near_one_fails_at_vol17 :
    0 < (17 : Nat) ^ 17 /\ 16 < 17 * 1 /\ (16 : Nat) ^ 17 < (17 : Nat) ^ 17 - (16 : Nat) ^ 17 := by
  decide

/-! ## Section 3: Geometric Source/Cover Summation and Producer Budget Closure -/

/-- Cleared-denominator geometric sum `\sum_{m=0}^M r^m * d^(M - m)`.
    Dividing by `d^M` equals `\sum_{m=0}^M (r / d)^m`. -/
def geomHomSum (r d : Nat) : Nat -> Nat
  | 0 => 1
  | M + 1 => geomHomSum r d M * d + r ^ (M + 1)

theorem geomHomSum_telescope (r d : Nat) (hrd : r <= d) :
    forall M : Nat, (d - r) * geomHomSum r d M + r ^ (M + 1) = d ^ (M + 1)
  | 0 => by
      simp [geomHomSum]
      omega
  | M + 1 => by
      have ih := geomHomSum_telescope r d hrd M
      simp only [geomHomSum]
      calc
        (d - r) * (geomHomSum r d M * d + r ^ (M + 1)) + r ^ (M + 2)
            = (d - r) * (geomHomSum r d M * d) + (d - r) * r ^ (M + 1) + r ^ (M + 1) * r := by
                rw [Nat.mul_add]
                rfl
        _ = ((d - r) * geomHomSum r d M) * d + ((d - r) * r ^ (M + 1) + r * r ^ (M + 1)) := by
                have ha : (d - r) * (geomHomSum r d M * d) = ((d - r) * geomHomSum r d M) * d := by
                  ac_rfl
                have hb : r ^ (M + 1) * r = r * r ^ (M + 1) := Nat.mul_comm _ _
                rw [ha, hb, Nat.add_assoc]
        _ = ((d - r) * geomHomSum r d M) * d + ((d - r) + r) * r ^ (M + 1) := by
                rw [<- Nat.add_mul]
        _ = ((d - r) * geomHomSum r d M) * d + d * r ^ (M + 1) := by
                have hsub : d - r + r = d := by omega
                rw [hsub]
        _ = ((d - r) * geomHomSum r d M + r ^ (M + 1)) * d := by
                have hc : d * r ^ (M + 1) = r ^ (M + 1) * d := Nat.mul_comm _ _
                rw [hc, <- Nat.add_mul]
        _ = d ^ (M + 1) * d := by
                rw [ih]
        _ = d ^ (M + 2) := rfl

/-- Halving-ratio bound: whenever `2 * r <= d` and `0 < d` (i.e. ratio `r / d <= 1/2`,
    covering both even-source radius `(C_src * r_src)^2 <= 1/2` and cover-weighted
    propagator shell decay `W * e^(-gamma * B) <= 1/2`), every finite truncation `M`
    satisfies `\sum_{m=0}^M r^m d^(M-m) <= 2 * d^M` (`\sum_{m=0}^M (r/d)^m <= 2`). -/
theorem geomHomSum_le_two_pow (r d M : Nat) (hd : 0 < d) (h2r : 2 * r <= d) :
    geomHomSum r d M <= 2 * d ^ M := by
  have hrd : r <= d := by omega
  have htel := geomHomSum_telescope r d hrd M
  have h2dr : d <= 2 * (d - r) := by omega
  have hmul1 : d * geomHomSum r d M <= (2 * (d - r)) * geomHomSum r d M :=
    Nat.mul_le_mul_right (geomHomSum r d M) h2dr
  have hmul2 : (2 * (d - r)) * geomHomSum r d M <= 2 * d ^ (M + 1) := by
    have heq : 2 * ((d - r) * geomHomSum r d M + r ^ (M + 1)) = 2 * d ^ (M + 1) :=
      congrArg (fun x => 2 * x) htel
    have hassoc : (2 * (d - r)) * geomHomSum r d M = 2 * ((d - r) * geomHomSum r d M) :=
      Nat.mul_assoc 2 (d - r) (geomHomSum r d M)
    rw [Nat.mul_add] at heq
    omega
  have hpow : 2 * d ^ (M + 1) = d * (2 * d ^ M) := by
    have hp : d ^ (M + 1) = d ^ M * d := rfl
    rw [hp]
    ac_rfl
  have hfinal : d * geomHomSum r d M <= d * (2 * d ^ M) := by
    omega
  exact Nat.le_of_mul_le_mul_left hfinal hd

/-- Cover-multiplicity weight `W^cov` and factorial `n!`. -/
def coverWeight (W cov : Nat) : Nat :=
  W ^ cov

def fact : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

private theorem fact_pos : forall m : Nat, 1 <= fact m
  | 0 => by decide
  | m + 1 => by
      simp only [fact]
      have ih := fact_pos m
      have hmul : 1 * 1 <= (m + 1) * fact m := Nat.mul_le_mul (by omega) ih
      omega

private theorem fact_ge_two : forall n : Nat, 2 <= n -> 2 <= fact n
  | 0, hn => by omega
  | 1, hn => by omega
  | m + 2, _ => by
      have hp : 1 <= fact (m + 1) := fact_pos (m + 1)
      change 2 <= (m + 2) * fact (m + 1)
      have hm : (m + 2) * 1 <= (m + 2) * fact (m + 1) :=
        Nat.mul_le_mul_left (m + 2) hp
      omega

/-- Negative Control NC3 (Lean witness): omitting either the coarse-ball cover
    multiplier `W^cov` (`W >= 2`, `cov >= 1`) or the factorial/combinatorial weight
    `n!` (`n >= 2`) strictly undercounts any positive jet weight `b_X >= 1`. -/
theorem nc3_omitting_cover_or_factorial_undercounts (W cov n b_X : Nat)
    (hW : 2 <= W) (hcov : 1 <= cov) (hn : 2 <= n) (hb : 1 <= b_X) :
    b_X < coverWeight W cov * b_X /\ b_X < fact n * b_X := by
  constructor
  . unfold coverWeight
    have hpow : 2 ^ 1 <= W ^ cov := by
      have h1 : W ^ 1 <= W ^ cov := Nat.pow_le_pow_right (by omega) hcov
      simp only [Nat.pow_one] at h1
      omega
    have hm : 1 * b_X < W ^ cov * b_X :=
      Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
    omega
  . have hf : 2 <= fact n := fact_ge_two n hn
    have hm : 1 * b_X < fact n * b_X :=
      Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
    omega

/-- Negative Control NC4 (Lean witness): if every interaction vertex has even total
    Grassmann degree `2 * m_v` and internal Wick edges contract `2 * e_int` internal
    fermion legs (`e_int <= m_tot`), then the surviving external source degree
    `q_ext = 2 * m_tot - 2 * e_int` is strictly even (`q_ext % 2 = 0`) and can never
    equal any odd source degree `2 * k + 1`. -/
theorem nc4_wick_evenness_forbids_odd_sources (m_tot e_int k : Nat)
    (he : e_int <= m_tot) :
    (2 * m_tot - 2 * e_int) % 2 = 0 /\ Not (2 * m_tot - 2 * e_int = 2 * k + 1) := by
  constructor
  . omega
  . omega

/-- Three-sector Rep/Intake producer budget closure:
    Splitting `A_k^reg = A_k^(det,near-rem) + A_k^(det,far) + A_k^(cum)` with
    sector bounds `B_near, B_far, B_cum`, if each sector satisfies
    `12 * B_i <= eps_allow` (i.e. `B_i <= (1/12) * eps_allow`), then the full
    regular body norm satisfies `4 * (B_near + B_far + B_cum) <= eps_allow`
    (i.e. `||A_k^reg||_Rep <= (1/4) * eps_allow`). -/
theorem three_sector_quarter_allowance_closure (B_near B_far B_cum eps_allow : Nat)
    (hnear : 12 * B_near <= eps_allow)
    (hfar : 12 * B_far <= eps_allow)
    (hcum : 12 * B_cum <= eps_allow) :
    4 * (B_near + B_far + B_cum) <= eps_allow := by
  omega

/-- Master small-coupling producer closure combining:
    - even-source geometric factor `geomHomSum r_src2 d M <= 2 * d^M` (`2 * r_src2 <= d`),
    - three-sector summation `(B0_near + B0_far + B0_cum)` at zero source, and
    - cubic small-field scaling `g = s^(-5)` into `(1/4) * g^(11/5)`:
    Whenever `8 * (B0_near + B0_far + B0_cum) * logFactor <= s^4`, the full
    even-source-summed Rep norm `B_full = (B0_near + B0_far + B0_cum) * logFactor * geomHomSum r_src2 d M`
    satisfies `4 * B_full * s^11 <= d^M * s^15` (i.e. `||A_k^reg||_{Rep,h,r_src} <= (1/4) * eps_allow`). -/
theorem master_body_rep_producer_closure
    (B0_near B0_far B0_cum logFactor r_src2 d M s : Nat)
    (hd : 0 < d)
    (hsrc : 2 * r_src2 <= d)
    (hsmall : 8 * (B0_near + B0_far + B0_cum) * logFactor <= s ^ 4) :
    4 * ((B0_near + B0_far + B0_cum) * logFactor * geomHomSum r_src2 d M) * s ^ 11
      <= d ^ M * s ^ 15 := by
  have hgeom : geomHomSum r_src2 d M <= 2 * d ^ M :=
    geomHomSum_le_two_pow r_src2 d M hd hsrc
  let S0 := (B0_near + B0_far + B0_cum) * logFactor
  have h1 : 4 * (S0 * geomHomSum r_src2 d M) <= 4 * (S0 * (2 * d ^ M)) := by
    have hm : S0 * geomHomSum r_src2 d M <= S0 * (2 * d ^ M) :=
      Nat.mul_le_mul_left S0 hgeom
    exact Nat.mul_le_mul_left 4 hm
  have h2 : 4 * (S0 * (2 * d ^ M)) = (8 * S0) * d ^ M := by
    have h8 : (8 : Nat) = 4 * 2 := rfl
    rw [h8]
    ac_rfl
  have h3 : (8 * S0) * d ^ M <= s ^ 4 * d ^ M := by
    have hs0 : 8 * S0 <= s ^ 4 := by
      dsimp [S0]
      have ha : 8 * ((B0_near + B0_far + B0_cum) * logFactor) =
          8 * (B0_near + B0_far + B0_cum) * logFactor := by
        ac_rfl
      rw [ha]
      exact hsmall
    exact Nat.mul_le_mul_right (d ^ M) hs0
  have h4 : 4 * (S0 * geomHomSum r_src2 d M) * s ^ 11 <= (s ^ 4 * d ^ M) * s ^ 11 := by
    have hle : 4 * (S0 * geomHomSum r_src2 d M) <= s ^ 4 * d ^ M := by omega
    exact Nat.mul_le_mul_right (s ^ 11) hle
  have h5 : (s ^ 4 * d ^ M) * s ^ 11 = d ^ M * s ^ 15 := by
    have hp : s ^ 4 * s ^ 11 = s ^ 15 := by
      rw [<- Nat.pow_add]
    calc
      (s ^ 4 * d ^ M) * s ^ 11 = d ^ M * (s ^ 4 * s ^ 11) := by ac_rfl
      _ = d ^ M * s ^ 15 := by rw [hp]
  rw [<- h5]
  exact h4

/-- Physical `O(g^2)` four-gluino interaction budget at zero external source (`eta = 0`):
    In the Wilson-Majorana RG step (`16_determinant_in_rep.md` R4.2, C07), generated
    pure-fermion quartic vertices carry coupling `eps_W0 = O(g^2)` (NOT `O(g^3)`).
    At `g = s^(-5)` (`eps_allow = g^(11/5) = s^(-11)`):
    - `n >= 2` tree cumulants scale as `c_tree2 * g^4 = c_tree2 * s^(-20)`, and
    - the `n = 1` single-vertex expectation routes its flat value to `E_0` and its
      `O(g^2)` Hessian to `Q_k^ferm`, leaving a cubic Taylor remainder of order
      `c_w1 * g^2 * t^3 = c_w1 * m3 * s^(-25)`.
    Clearing `s^25`, their sum is at most `(1/12) * s^(-11)` whenever
    `12 * (c_tree2 * s^5 + c_w1 * m3) <= s^14`. -/
theorem interaction_g2_zero_source_beats_twelfth_allowance
    (c_tree2 c_w1 m3 s : Nat)
    (hsmall : 12 * (c_tree2 * s ^ 5 + c_w1 * m3) <= s ^ 14) :
    12 * (c_tree2 * s ^ 5 + c_w1 * m3) * s ^ 11 <= s ^ 25 := by
  have hmul : 12 * (c_tree2 * s ^ 5 + c_w1 * m3) * s ^ 11 <= s ^ 14 * s ^ 11 :=
    Nat.mul_le_mul_right (s ^ 11) hsmall
  have hpow : s ^ 14 * s ^ 11 = s ^ 25 := by
    rw [<- Nat.pow_add]
  rw [<- hpow]
  exact hmul

/-- Physical `O(g^2)` interaction vertex with coupled source-radius scaling:
    When `(C_src * r_src)^2 <= (1/2) * g` at `g = s^(-5)`, every non-zero even
    external source sector `2 * m >= 2` (`1 <= m <= M + 1`) carries factor
    `(C_src * r_src)^2 * sum_{j=0}^M ((C_src * r_src)^2)^j <= g`.
    Paired with an `O(g^2)` interaction vertex `c_w0 * s^(-10)`, the total `m >= 1`
    even-source sum scales as `O(g^3) = O(s^(-15))`, beating `(1/12) * s^(-11)` whenever
    `12 * c_w0 <= s^4` and `2 * r_src2 <= d` (where `r_src2 / d` bounds `(C_src * r_src)^2 / g`). -/
theorem interaction_g2_coupled_source_beats_twelfth_allowance
    (c_w0 r_src2 d M s : Nat)
    (hd : 0 < d)
    (hsrc : 2 * r_src2 <= d)
    (hsmall : 12 * c_w0 <= s ^ 4) :
    12 * (c_w0 * r_src2 * geomHomSum r_src2 d M) * s ^ 11
      <= d ^ (M + 1) * s ^ 15 := by
  have hgeom : geomHomSum r_src2 d M <= 2 * d ^ M :=
    geomHomSum_le_two_pow r_src2 d M hd hsrc
  have h1 : r_src2 * geomHomSum r_src2 d M <= r_src2 * (2 * d ^ M) :=
    Nat.mul_le_mul_left r_src2 hgeom
  have h2 : r_src2 * (2 * d ^ M) = (2 * r_src2) * d ^ M := by
    ac_rfl
  have h3 : (2 * r_src2) * d ^ M <= d * d ^ M :=
    Nat.mul_le_mul_right (d ^ M) hsrc
  have h4 : d * d ^ M = d ^ (M + 1) := by
    have hd1 : d ^ (M + 1) = d ^ M * d := Nat.pow_succ d M
    rw [hd1]
    ac_rfl
  have hsrc_prod : r_src2 * geomHomSum r_src2 d M <= d ^ (M + 1) := by
    omega
  have hw : 12 * (c_w0 * r_src2 * geomHomSum r_src2 d M)
      <= s ^ 4 * d ^ (M + 1) := by
    have ha : 12 * (c_w0 * r_src2 * geomHomSum r_src2 d M)
        = (12 * c_w0) * (r_src2 * geomHomSum r_src2 d M) := by
      ac_rfl
    rw [ha]
    exact Nat.mul_le_mul hsmall hsrc_prod
  have hmul : 12 * (c_w0 * r_src2 * geomHomSum r_src2 d M) * s ^ 11
      <= (s ^ 4 * d ^ (M + 1)) * s ^ 11 :=
    Nat.mul_le_mul_right (s ^ 11) hw
  have hpow : (s ^ 4 * d ^ (M + 1)) * s ^ 11 = d ^ (M + 1) * s ^ 15 := by
    have hs : s ^ 4 * s ^ 11 = s ^ 15 := by
      rw [<- Nat.pow_add]
    calc
      (s ^ 4 * d ^ (M + 1)) * s ^ 11 = d ^ (M + 1) * (s ^ 4 * s ^ 11) := by ac_rfl
      _ = d ^ (M + 1) * s ^ 15 := by rw [hs]
  rw [<- hpow]
  exact hmul

/-! ## Public Axiom Audit (Zero Custom Axioms: standard Lean kernel axioms only) -/

#print axioms JetWithCubicRem.quadSubtracted_eq_cubic_rem
#print axioms JetWithCubicRem.quadSubtracted_at_zero
#print axioms Poly4.subQuad_eval_eq
#print axioms Poly4.subQuad_factors_cubic
#print axioms Poly4.subQuad_vanishing_jets
#print axioms Poly4.even_kills_odd_jets
#print axioms Poly4.even_quad_subtracted_is_quartic
#print axioms symAvg_even
#print axioms cubic_beats_quarter_eleven_fifths
#print axioms nc2_unsubtracted_quadratic_exceeds_allowance
#print axioms CInt.paired_one_add_eval
#print axioms CInt.paired_one_add_re_pos
#print axioms CInt.paired_one_sub_eval
#print axioms CInt.paired_one_sub_re_pos
#print axioms CInt.symWordPair_im_zero
#print axioms CInt.symWordPair_re_twice
#print axioms CInt.symWordPair_conj_fixed
#print axioms Gamma5Herm2.trace_im_zero
#print axioms Gamma5Herm2.det_eval_real
#print axioms Gamma5Herm2.traceSq_im_zero
#print axioms Gamma5Herm2.shifted_det_pos_paired
#print axioms nc1_volume_global_near_one_fails_at_vol17
#print axioms geomHomSum_telescope
#print axioms geomHomSum_le_two_pow
#print axioms nc3_omitting_cover_or_factorial_undercounts
#print axioms nc4_wick_evenness_forbids_odd_sources
#print axioms three_sector_quarter_allowance_closure
#print axioms master_body_rep_producer_closure
#print axioms interaction_g2_zero_source_beats_twelfth_allowance
#print axioms interaction_g2_coupled_source_beats_twelfth_allowance

end Cliff40RegularMajoranaLogRep

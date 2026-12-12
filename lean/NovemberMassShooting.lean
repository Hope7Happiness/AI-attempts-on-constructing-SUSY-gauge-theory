import Lean

/-!
# Single-Majorana Vacuum Compensation, Two-Knob Schur Shooting, and Three-Knob RG Contraction

Kernel-checked exact rational (`QRat`, with proof-gated division `qdiv a b hb` requiring
`Ne b 0` so zero division-by-zero traps can occur) foundations for Workstream 1 /
Gates `X2a` and `X2b` of four-dimensional `N = 1` `SU(2)` Wilson-Majorana SYM:

1. Single-Majorana global vacuum-scalar compensation and `2 x 2` Ward fit invariance
   (companion open-PR research note `PR #268`, pinned at commit `91029a50`, not yet
   merged into `main`:
   `n1/research/openai_november_reproduction_20261201/finite_interfaces/majorana_single_mass_shooting.md`
   Sections 1-2, lines 7-40; upstream marked-ratio transport precedent in
   `OpenAI-QCD-20261104` `53f81ca`, `proof/YM/Massive/Target/Calibration.lean:98-105, 167-171`):
   - Positivity and nonzeroness of `r = Z_star / Z` for `0 < Z` and `0 < Z_star`,
     exact quotient-rule centering of input parameter derivatives, and invariance of
     blocked marked-to-unmarked ratios across linear RG maps;
   - Scaling every `2`-component source row `(c, tau, d, b)` by `r = Z_star / Z` scales
     `P = det(tau, d)`, `W_hat = det(c, d)`, `delta_hat = det(c, tau)`, `det(b, d)`, and
     `det(c, b)` by `r^2`, while leaving `F = 2 P / W_hat`, `T = 2 delta_hat / W_hat`,
     the fitted Ward mass `m_fit = F / T`, and the supercurrent mixing `A = 2 - 2 / T`
     strictly invariant;
   - Exact `2 x 2` planar decomposition `2 * tau = F * c + T * d`, defect coordinate
     formulas `2 * tau = d + m * c + b -> F = m + det(b, d) / W_hat` and
     `T = 1 + det(c, b) / W_hat`, and two-component Ward fit closure
     `s + m_fit * c + A * tau = 0` for `s = d - 2 * tau` whenever `T != 0`.

2. Finite two-knob gauge-constrained Schur slope and rectangle bracketing
   (companion open-PR research notes `PR #268`, pinned at commit `91029a50`, not yet
   merged into `main`:
   `n1/research/openai_november_reproduction_20261201/finite_interfaces/majorana_single_mass_shooting.md`
   Section 3, lines 44-60, and logic-control fixture in
   `n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_majorana_single_mass_shooting.py`
   lines 14-69):
   - Opposite signs of `G(beta, m)` on the `beta`-faces `beta_0 - s` and `beta_0 + s` for
     every `|m - m_0| <= r`, uniqueness of `G`-roots at fixed `m`, implicit section center
     offset `|beta(m_0) - beta_0| <= E_kappa / a`, and Lipschitz slope `|beta'| <= b_g / a`;
   - Exact gauge-constrained Schur slope lower bound `F_m - F_beta * G_m / G_beta >= mu > 0`
     for `mu = d_0 - (b_g * c_g) / a`;
   - Opposite signs of `F(beta(m), m)` at `m_0 - r` and `m_0 + r`, uniqueness of the
     section root, and root-tube localization `|m_star - m_0| <= R_tube < r` for
     `R_tube = (E_F + c_g * E_kappa / a) / mu`, plus sharpness on the exact rational fixture.

3. Three-knob `(gauge b_s, wave z_s, gluino-mass mu_s)` backward shooting and Banach
   contraction (companion open-PR research note `PR #268`, pinned at commit `91029a50`,
   not yet merged into `main`:
   `n1/research/openai_november_reproduction_20261201/joint_rg/su2_same_history_three_knob.md`
   Sections 2-3 Eqs. (1)-(2), lines 21-59; upstream precedents in
   `OpenAI-QCD-20261104/proof/YM/VStages/MirrorW.lean:56-87` and
   `OpenAI-chiral-20261115/SU5ExactJointSolution.lean:15-34` at `986dd35e`):
   - Exact equivalence (`<->`) between fixed points of the finite-depth coupled shooting
     map Eq. (1) and the backward single-step RG recursions with `s = 0` reference
     displacements `(e_b, e_z, e_mu)`, plus the endpoint running telescope;
   - Geometric relevant-mass weight bound `sum_{j < s} A_{j:s}^{-1} <= 1 / (a_* - 1)` for
     `a_u >= a_* > 1`, `3/8`-subbox / unit-box self-mapping from per-step supremum bounds
     (`hSupErr`) when target displacements `<= 1/8` and `Q = max(Q_b, Q_z, Q_mu) <= 1/4`,
     and `Q`-Lipschitz contraction, `Q^t` Banach iterate convergence, and fixed-point
     uniqueness from per-step Lipschitz bounds (`hLipErr`; complex-disk Cauchy extraction
     from supremum to Lipschitz bounds is external to `QRat`).
-/

namespace NovemberMassShooting

macro "int_ring" : tactic =>
  `(tactic| (
    simp only [Int.ofNat_eq_coe, Int.sub_eq_add_neg, Int.mul_add, Int.add_mul,
      Int.mul_neg, Int.neg_mul, Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one,
      Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add,
      Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    try simp only [<- Int.mul_assoc]
    try omega))

/-! ## Core Exact Rational Arithmetic `QRat` with Proof-Gated Division -/

structure RawQ where
  num : Int
  den : Int
  den_pos : 0 < den

def rawRel (a b : RawQ) : Prop :=
  a.num * b.den = b.num * a.den

private theorem rawRel_refl (a : RawQ) : rawRel a a := rfl

private theorem rawRel_symm {a b : RawQ} (h : rawRel a b) : rawRel b a := h.symm

private theorem rawRel_trans {a b c : RawQ} (h1 : rawRel a b) (h2 : rawRel b c) : rawRel a c := by
  unfold rawRel at *
  have h : (a.num * c.den - c.num * a.den) * b.den = 0 := by
    have e1 : (a.num * c.den - c.num * a.den) * b.den
            = (a.num * b.den) * c.den - (c.num * b.den) * a.den := by int_ring
    rw [e1, h1, <- h2]
    int_ring
  rcases Int.mul_eq_zero.mp h with hz | hbd
  . omega
  . have := b.den_pos; omega

abbrev QRat : Type := Quot rawRel

def mkQ (n d : Int) (hd : 0 < d) : QRat :=
  Quot.mk rawRel { num := n, den := d, den_pos := hd }

def ofInt (n : Int) : QRat :=
  mkQ n 1 (by decide)

instance (n : Nat) : OfNat QRat n where
  ofNat := ofInt (Int.ofNat n)

private def qRelLiftR (a : RawQ) (y : QRat) : Prop :=
  Quot.lift (fun b => rawRel a b)
    (fun _ _ hb => propext (Iff.intro
      (fun h => rawRel_trans h hb)
      (fun h => rawRel_trans h (rawRel_symm hb)))) y

private def qRelProp (x y : QRat) : Prop :=
  Quot.lift (fun a => qRelLiftR a y)
    (by intro a1 a2 ha
        induction y using Quot.ind
        exact propext (Iff.intro
          (fun h => rawRel_trans (rawRel_symm ha) h)
          (fun h => rawRel_trans ha h))) x

private theorem quot_exact_raw {a b : RawQ} (h : Quot.mk rawRel a = Quot.mk rawRel b) :
    rawRel a b := by
  have hprop : qRelProp (Quot.mk rawRel a) (Quot.mk rawRel b)
             = qRelProp (Quot.mk rawRel a) (Quot.mk rawRel a) := by rw [h]
  exact Eq.mp hprop.symm (rawRel_refl a)

private instance subsingleton_decidable (P : Prop) : Subsingleton (Decidable P) where
  allEq d1 d2 := by
    cases d1 with
    | isFalse h1 =>
      cases d2 with
      | isFalse _ => rfl
      | isTrue h2 => exact False.elim (h1 h2)
    | isTrue h1 =>
      cases d2 with
      | isFalse h2 => exact False.elim (h2 h1)
      | isTrue _ => rfl

private def rawAdd (a b : RawQ) : RawQ :=
  { num := a.num * b.den + b.num * a.den
    den := a.den * b.den
    den_pos := Int.mul_pos a.den_pos b.den_pos }

private def rawNeg (a : RawQ) : RawQ :=
  { num := -a.num, den := a.den, den_pos := a.den_pos }

private def rawMul (a b : RawQ) : RawQ :=
  { num := a.num * b.num
    den := a.den * b.den
    den_pos := Int.mul_pos a.den_pos b.den_pos }

private theorem rawAdd_resp_r (a b1 b2 : RawQ) (hb : rawRel b1 b2) :
    Quot.mk rawRel (rawAdd a b1) = Quot.mk rawRel (rawAdd a b2) := by
  apply Quot.sound
  unfold rawAdd rawRel at *
  dsimp only
  have e1 : (a.num * b1.den + b1.num * a.den) * (a.den * b2.den)
          = a.num * a.den * b1.den * b2.den + (b1.num * b2.den) * (a.den * a.den) := by int_ring
  have e2 : (a.num * b2.den + b2.num * a.den) * (a.den * b1.den)
          = a.num * a.den * b1.den * b2.den + (b2.num * b1.den) * (a.den * a.den) := by int_ring
  rw [e1, e2, hb]

private theorem rawAdd_resp_l (a1 a2 b : RawQ) (ha : rawRel a1 a2) :
    Quot.mk rawRel (rawAdd a1 b) = Quot.mk rawRel (rawAdd a2 b) := by
  apply Quot.sound
  unfold rawAdd rawRel at *
  dsimp only
  have e1 : (a1.num * b.den + b.num * a1.den) * (a2.den * b.den)
          = (a1.num * a2.den) * (b.den * b.den) + b.num * b.den * a1.den * a2.den := by int_ring
  have e2 : (a2.num * b.den + b.num * a2.den) * (a1.den * b.den)
          = (a2.num * a1.den) * (b.den * b.den) + b.num * b.den * a1.den * a2.den := by int_ring
  rw [e1, e2, ha]

private def qaddR (a : RawQ) (y : QRat) : QRat :=
  Quot.lift (fun b => Quot.mk rawRel (rawAdd a b)) (rawAdd_resp_r a) y

private def qadd (x y : QRat) : QRat :=
  Quot.lift (fun a => qaddR a y)
    (by intro a1 a2 ha
        induction y using Quot.ind
        exact rawAdd_resp_l a1 a2 _ ha) x

private theorem rawNeg_resp (a1 a2 : RawQ) (ha : rawRel a1 a2) :
    Quot.mk rawRel (rawNeg a1) = Quot.mk rawRel (rawNeg a2) := by
  apply Quot.sound
  unfold rawNeg rawRel at *
  dsimp only
  have e1 : (-a1.num) * a2.den = -(a1.num * a2.den) := by int_ring
  have e2 : (-a2.num) * a1.den = -(a2.num * a1.den) := by int_ring
  rw [e1, e2, ha]

private def qneg (x : QRat) : QRat :=
  Quot.lift (fun a => Quot.mk rawRel (rawNeg a)) rawNeg_resp x

private def qsub (x y : QRat) : QRat :=
  qadd x (qneg y)

private theorem rawMul_resp_r (a b1 b2 : RawQ) (hb : rawRel b1 b2) :
    Quot.mk rawRel (rawMul a b1) = Quot.mk rawRel (rawMul a b2) := by
  apply Quot.sound
  unfold rawMul rawRel at *
  dsimp only
  have e1 : a.num * b1.num * (a.den * b2.den) = (b1.num * b2.den) * (a.num * a.den) := by int_ring
  have e2 : a.num * b2.num * (a.den * b1.den) = (b2.num * b1.den) * (a.num * a.den) := by int_ring
  rw [e1, e2, hb]

private theorem rawMul_resp_l (a1 a2 b : RawQ) (ha : rawRel a1 a2) :
    Quot.mk rawRel (rawMul a1 b) = Quot.mk rawRel (rawMul a2 b) := by
  apply Quot.sound
  unfold rawMul rawRel at *
  dsimp only
  have e1 : a1.num * b.num * (a2.den * b.den) = (a1.num * a2.den) * (b.num * b.den) := by int_ring
  have e2 : a2.num * b.num * (a1.den * b.den) = (a2.num * a1.den) * (b.num * b.den) := by int_ring
  rw [e1, e2, ha]

private def qmulR (a : RawQ) (y : QRat) : QRat :=
  Quot.lift (fun b => Quot.mk rawRel (rawMul a b)) (rawMul_resp_r a) y

private def qmul (x y : QRat) : QRat :=
  Quot.lift (fun a => qmulR a y)
    (by intro a1 a2 ha
        induction y using Quot.ind
        exact rawMul_resp_l a1 a2 _ ha) x

instance : Add QRat where add := qadd
instance : Neg QRat where neg := qneg
instance : Sub QRat where sub := qsub
instance : Mul QRat where mul := qmul

private theorem rawLe_iff_of_rel {a1 a2 b1 b2 : RawQ}
    (ha : rawRel a1 a2) (hb : rawRel b1 b2) :
    (a1.num * b1.den <= b1.num * a1.den) <-> (a2.num * b2.den <= b2.num * a2.den) := by
  unfold rawRel at ha hb
  have ha1 := a1.den_pos; have ha2 := a2.den_pos
  have hb1 := b1.den_pos; have hb2 := b2.den_pos
  have hpos1 : 0 < a1.den * b1.den := Int.mul_pos ha1 hb1
  have hpos2 : 0 < a2.den * b2.den := Int.mul_pos ha2 hb2
  have hid : (b1.num * a1.den - a1.num * b1.den) * (a2.den * b2.den)
           = (b2.num * a2.den - a2.num * b2.den) * (a1.den * b1.den) := by
    have eL : (b1.num * a1.den - a1.num * b1.den) * (a2.den * b2.den)
            = (b1.num * b2.den) * (a1.den * a2.den) - (a1.num * a2.den) * (b1.den * b2.den) := by
      int_ring
    have eR : (b2.num * a2.den - a2.num * b2.den) * (a1.den * b1.den)
            = (b2.num * b1.den) * (a1.den * a2.den) - (a2.num * a1.den) * (b1.den * b2.den) := by
      int_ring
    rw [eL, eR, hb, ha]
  constructor
  . intro hle
    have hnn : 0 <= (b1.num * a1.den - a1.num * b1.den) * (a2.den * b2.den) :=
      Int.mul_nonneg (by omega) (Int.le_of_lt hpos2)
    rw [hid] at hnn
    by_cases hgoal : a2.num * b2.den <= b2.num * a2.den
    . exact hgoal
    . have hneg : (b2.num * a2.den - a2.num * b2.den) * (a1.den * b1.den) < 0 :=
        Int.mul_neg_of_neg_of_pos (by omega) hpos1
      omega
  . intro hle
    have hnn : 0 <= (b2.num * a2.den - a2.num * b2.den) * (a1.den * b1.den) :=
      Int.mul_nonneg (by omega) (Int.le_of_lt hpos1)
    rw [<- hid] at hnn
    by_cases hgoal : a1.num * b1.den <= b1.num * a1.den
    . exact hgoal
    . have hneg : (b1.num * a1.den - a1.num * b1.den) * (a2.den * b2.den) < 0 :=
        Int.mul_neg_of_neg_of_pos (by omega) hpos2
      omega

private def qleR (a : RawQ) (y : QRat) : Prop :=
  Quot.lift (fun b => a.num * b.den <= b.num * a.den)
    (fun _ _ hb => propext (rawLe_iff_of_rel (rawRel_refl a) hb)) y

private def qle (x y : QRat) : Prop :=
  Quot.lift (fun a => qleR a y)
    (by intro a1 a2 ha
        induction y using Quot.ind
        exact propext (rawLe_iff_of_rel ha (rawRel_refl _))) x

private def qlt (x y : QRat) : Prop :=
  qle x y /\ Ne x y

instance : LE QRat where le := qle
instance : LT QRat where lt := qlt

instance : DecidableEq QRat := fun x y =>
  Quot.recOnSubsingleton x fun a =>
    Quot.recOnSubsingleton y fun b =>
      if h : a.num * b.den = b.num * a.den then
        isTrue (Quot.sound h)
      else
        isFalse (fun heq => h (quot_exact_raw heq))

instance : DecidableRel (fun x y : QRat => x <= y) := fun x y =>
  Quot.recOnSubsingleton x fun a =>
    Quot.recOnSubsingleton y fun b =>
      inferInstanceAs (Decidable (a.num * b.den <= b.num * a.den))

instance : DecidableRel (fun x y : QRat => x < y) := fun x y =>
  inferInstanceAs (Decidable (x <= y /\ Ne x y))

private def rawInvAux (a : RawQ) : RawQ :=
  if h : 0 < a.num then { num := a.den, den := a.num, den_pos := h }
  else if _ : a.num < 0 then { num := -a.den, den := -a.num, den_pos := by omega }
  else { num := 0, den := 1, den_pos := by decide }

private theorem rawInvAux_resp (a b : RawQ) (hab : rawRel a b) :
    Quot.mk rawRel (rawInvAux a) = Quot.mk rawRel (rawInvAux b) := by
  apply Quot.sound
  unfold rawRel at hab
  have ha_pos := a.den_pos
  have hb_pos := b.den_pos
  unfold rawInvAux rawRel
  by_cases ha1 : 0 < a.num
  . have hb1 : 0 < b.num := by
      have hprod : 0 < a.num * b.den := Int.mul_pos ha1 hb_pos
      rw [hab] at hprod
      by_cases hbn : 0 < b.num
      . exact hbn
      . have hnp : b.num * a.den <= 0 :=
          Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (Int.le_of_lt ha_pos)
        omega
    rw [dif_pos ha1, dif_pos hb1]
    dsimp only
    have e1 : a.den * b.num = b.num * a.den := Int.mul_comm _ _
    have e2 : b.den * a.num = a.num * b.den := Int.mul_comm _ _
    rw [e1, e2, hab]
  . rw [dif_neg ha1]
    by_cases ha2 : a.num < 0
    . have hb2 : b.num < 0 := by
        have hprod : a.num * b.den < 0 := Int.mul_neg_of_neg_of_pos ha2 hb_pos
        rw [hab] at hprod
        by_cases hbn : b.num < 0
        . exact hbn
        . have hnn : 0 <= b.num * a.den :=
            Int.mul_nonneg (by omega) (Int.le_of_lt ha_pos)
          omega
      have hnb1 : Not (0 < b.num) := by omega
      rw [dif_pos ha2, dif_neg hnb1, dif_pos hb2]
      dsimp only
      have e1 : (-a.den) * (-b.num) = b.num * a.den := by int_ring
      have e2 : (-b.den) * (-a.num) = a.num * b.den := by int_ring
      rw [e1, e2, hab]
    . have ha0 : a.num = 0 := by omega
      rw [ha0, Int.zero_mul] at hab
      rcases Int.mul_eq_zero.mp hab.symm with hb0 | had0
      . have hnb1 : Not (0 < b.num) := by omega
        have hnb2 : Not (b.num < 0) := by omega
        rw [dif_neg ha2, dif_neg hnb1, dif_neg hnb2]
      . omega

/-- Proof-gated reciprocal: requires a kernel proof `Ne x 0`. -/
def qinv (x : QRat) (_hx : Ne x 0) : QRat :=
  Quot.lift (fun a => Quot.mk rawRel (rawInvAux a)) rawInvAux_resp x

/-- Proof-gated exact rational division: requires a kernel proof `Ne b 0`. -/
def qdiv (a b : QRat) (hb : Ne b 0) : QRat :=
  a * qinv b hb

def absQ (x : QRat) : QRat :=
  if 0 <= x then x else -x

def maxQ (x y : QRat) : QRat :=
  if x <= y then y else x

def powQ (x : QRat) : Nat -> QRat
  | 0 => 1
  | n + 1 => x * powQ x n

/-! ## Internal Concrete Reduction & Ring/Field/Order Lemmas on `QRat` -/

private theorem ofNat_eq_mkQ (n : Nat) :
    (OfNat.ofNat n : QRat) = mkQ (Int.ofNat n) 1 (by decide) := rfl

private theorem mkQ_add (a b : Int) (hb : 0 < b) (c d : Int) (hd : 0 < d) :
    mkQ a b hb + mkQ c d hd = mkQ (a * d + c * b) (b * d) (Int.mul_pos hb hd) := rfl

private theorem mkQ_neg (a b : Int) (hb : 0 < b) :
    -(mkQ a b hb) = mkQ (-a) b hb := rfl

private theorem mkQ_sub (a b : Int) (hb : 0 < b) (c d : Int) (hd : 0 < d) :
    mkQ a b hb - mkQ c d hd = mkQ (a * d - c * b) (b * d) (Int.mul_pos hb hd) := by
  apply Quot.sound
  unfold rawAdd rawNeg rawRel
  dsimp only
  int_ring

private theorem mkQ_mul (a b : Int) (hb : 0 < b) (c d : Int) (hd : 0 < d) :
    mkQ a b hb * mkQ c d hd = mkQ (a * c) (b * d) (Int.mul_pos hb hd) := rfl

private theorem mkQ_qinv_pos (a b : Int) (ha : 0 < a) (hb : 0 < b) (hne : Ne (mkQ a b hb) 0) :
    qinv (mkQ a b hb) hne = mkQ b a ha := by
  unfold qinv mkQ
  change Quot.mk rawRel (rawInvAux { num := a, den := b, den_pos := hb }) = _
  unfold rawInvAux
  dsimp only
  rw [dif_pos ha]

private theorem mkQ_eq_iff (a b : Int) (hb : 0 < b) (c d : Int) (hd : 0 < d) :
    (mkQ a b hb = mkQ c d hd) <-> a * d = c * b := by
  constructor
  . exact quot_exact_raw
  . intro h; exact Quot.sound h

private theorem mkQ_ne_iff (a b : Int) (hb : 0 < b) (c d : Int) (hd : 0 < d) :
    Ne (mkQ a b hb) (mkQ c d hd) <-> Ne (a * d) (c * b) := by
  constructor
  . intro h heq; exact h (Quot.sound heq)
  . intro h heq; exact h (quot_exact_raw heq)

private theorem mkQ_le_iff (a b : Int) (hb : 0 < b) (c d : Int) (hd : 0 < d) :
    (mkQ a b hb <= mkQ c d hd) <-> a * d <= c * b := Iff.rfl

private theorem raw_lt_iff {a b : RawQ} :
    (Quot.mk rawRel a < Quot.mk rawRel b) <-> a.num * b.den < b.num * a.den := by
  constructor
  . intro h
    have hle : a.num * b.den <= b.num * a.den := h.1
    have hneq : Ne (a.num * b.den) (b.num * a.den) := fun heq => h.2 (Quot.sound heq)
    omega
  . intro hlt
    refine And.intro ?_ ?_
    . change a.num * b.den <= b.num * a.den; omega
    . intro heq
      have h := quot_exact_raw heq
      unfold rawRel at h
      omega

private theorem mkQ_lt_iff (a b : Int) (hb : 0 < b) (c d : Int) (hd : 0 < d) :
    (mkQ a b hb < mkQ c d hd) <-> a * d < c * b :=
  raw_lt_iff

macro "qnum" : tactic =>
  `(tactic| (
    simp only [ofNat_eq_mkQ, ofInt, mkQ_add, mkQ_neg, mkQ_sub, mkQ_mul,
               mkQ_eq_iff, mkQ_ne_iff, mkQ_le_iff, mkQ_lt_iff]
    decide))

theorem qadd_comm (x y : QRat) : x + y = y + x := by
  induction x using Quot.ind
  induction y using Quot.ind
  apply Quot.sound; unfold rawAdd rawRel; dsimp only; int_ring

theorem qadd_assoc (x y z : QRat) : (x + y) + z = x + (y + z) := by
  induction x using Quot.ind
  induction y using Quot.ind
  induction z using Quot.ind
  apply Quot.sound; unfold rawAdd rawRel; dsimp only; int_ring

theorem qadd_left_comm (x y z : QRat) : x + (y + z) = y + (x + z) := by
  rw [<- qadd_assoc, qadd_comm x y, qadd_assoc]

theorem qzero_add (x : QRat) : 0 + x = x := by
  induction x using Quot.ind
  apply Quot.sound; unfold rawAdd rawRel; dsimp only; int_ring

theorem qadd_zero (x : QRat) : x + 0 = x := by
  rw [qadd_comm, qzero_add]

theorem qsub_eq_add_neg (x y : QRat) : x - y = x + (-y) := rfl

theorem qadd_neg_cancel (x : QRat) : x + (-x) = 0 := by
  induction x using Quot.ind
  apply Quot.sound; unfold rawAdd rawNeg rawRel; dsimp only; int_ring

theorem qneg_add_cancel (x : QRat) : (-x) + x = 0 := by
  rw [qadd_comm, qadd_neg_cancel]

theorem qsub_self (x : QRat) : x - x = 0 :=
  qadd_neg_cancel x

theorem qneg_neg (x : QRat) : -(-x) = x := by
  induction x using Quot.ind
  apply Quot.sound; unfold rawNeg rawRel; dsimp only; int_ring

theorem qneg_zero : -(0 : QRat) = 0 := by qnum

theorem qneg_add (x y : QRat) : -(x + y) = (-x) + (-y) := by
  induction x using Quot.ind
  induction y using Quot.ind
  apply Quot.sound; unfold rawAdd rawNeg rawRel; dsimp only; int_ring

theorem qmul_comm (x y : QRat) : x * y = y * x := by
  induction x using Quot.ind
  induction y using Quot.ind
  apply Quot.sound; unfold rawMul rawRel; dsimp only; int_ring

theorem qmul_assoc (x y z : QRat) : (x * y) * z = x * (y * z) := by
  induction x using Quot.ind
  induction y using Quot.ind
  induction z using Quot.ind
  apply Quot.sound; unfold rawMul rawRel; dsimp only; int_ring

theorem qmul_left_comm (x y z : QRat) : x * (y * z) = y * (x * z) := by
  rw [<- qmul_assoc, qmul_comm x y, qmul_assoc]

theorem qone_mul (x : QRat) : 1 * x = x := by
  induction x using Quot.ind
  apply Quot.sound; unfold rawMul rawRel; dsimp only; int_ring

theorem qmul_one (x : QRat) : x * 1 = x := by
  rw [qmul_comm, qone_mul]

theorem qzero_mul (x : QRat) : 0 * x = 0 := by
  induction x using Quot.ind
  apply Quot.sound; unfold rawMul rawRel; dsimp only; int_ring

theorem qmul_zero (x : QRat) : x * 0 = 0 := by
  rw [qmul_comm, qzero_mul]

theorem qmul_add (x y z : QRat) : x * (y + z) = x * y + x * z := by
  induction x using Quot.ind
  induction y using Quot.ind
  induction z using Quot.ind
  apply Quot.sound; unfold rawMul rawAdd rawRel; dsimp only; int_ring

theorem qadd_mul (x y z : QRat) : (x + y) * z = x * z + y * z := by
  rw [qmul_comm, qmul_add, qmul_comm x z, qmul_comm y z]

theorem qmul_neg (x y : QRat) : x * (-y) = -(x * y) := by
  induction x using Quot.ind
  induction y using Quot.ind
  apply Quot.sound; unfold rawMul rawNeg rawRel; dsimp only; int_ring

theorem qneg_mul (x y : QRat) : (-x) * y = -(x * y) := by
  rw [qmul_comm, qmul_neg, qmul_comm]

theorem qmul_sub (x y z : QRat) : x * (y - z) = x * y - x * z := by
  rw [qsub_eq_add_neg, qmul_add, qmul_neg, <- qsub_eq_add_neg]

theorem qsub_mul (x y z : QRat) : (x - y) * z = x * z - y * z := by
  rw [qsub_eq_add_neg, qadd_mul, qneg_mul, <- qsub_eq_add_neg]

private theorem qadd_cancel_right {x y z : QRat} (h : x + z = y + z) : x = y := by
  have h1 : (x + z) + (-z) = (y + z) + (-z) := congrArg (fun t => t + (-z)) h
  rw [qadd_assoc, qadd_assoc, qadd_neg_cancel, qadd_zero, qadd_zero] at h1
  exact h1

theorem qsub_eq_zero_iff (x y : QRat) : x - y = 0 <-> x = y := by
  constructor
  . intro h
    apply qadd_cancel_right (z := -y)
    rw [<- qsub_eq_add_neg, h, qadd_neg_cancel]
  . intro h; rw [h, qsub_self]

private theorem qlt_irrefl (x : QRat) : Not (x < x) :=
  fun h => h.2 rfl

theorem qle_refl (x : QRat) : x <= x := by
  induction x using Quot.ind
  rename_i a
  change a.num * a.den <= a.num * a.den
  exact Int.le_refl _

theorem qle_of_lt {x y : QRat} (h : x < y) : x <= y := h.1

theorem qne_of_gt {x y : QRat} (h : x < y) : Ne y x :=
  fun heq => h.2 heq.symm

theorem qne_of_lt {x y : QRat} (h : x < y) : Ne x y := h.2

theorem qle_antisymm {x y : QRat} (h1 : x <= y) (h2 : y <= x) : x = y := by
  induction x using Quot.ind
  induction y using Quot.ind
  rename_i a b
  change a.num * b.den <= b.num * a.den at h1
  change b.num * a.den <= a.num * b.den at h2
  apply Quot.sound
  unfold rawRel
  omega

theorem qle_trans {x y z : QRat} (h1 : x <= y) (h2 : y <= z) : x <= z := by
  induction x using Quot.ind
  induction y using Quot.ind
  induction z using Quot.ind
  rename_i a b c
  change a.num * b.den <= b.num * a.den at h1
  change b.num * c.den <= c.num * b.den at h2
  change a.num * c.den <= c.num * a.den
  have ha := a.den_pos; have hb := b.den_pos; have hc := c.den_pos
  have m1 : (b.num * a.den - a.num * b.den) * c.den >= 0 :=
    Int.mul_nonneg (by omega) (Int.le_of_lt hc)
  have m2 : (c.num * b.den - b.num * c.den) * a.den >= 0 :=
    Int.mul_nonneg (by omega) (Int.le_of_lt ha)
  have msum : (c.num * a.den - a.num * c.den) * b.den >= 0 := by
    have eid : (c.num * a.den - a.num * c.den) * b.den
             = (b.num * a.den - a.num * b.den) * c.den
               + (c.num * b.den - b.num * c.den) * a.den := by int_ring
    rw [eid]; omega
  by_cases hgoal : a.num * c.den <= c.num * a.den
  . exact hgoal
  . have hneg : (c.num * a.den - a.num * c.den) * b.den < 0 :=
      Int.mul_neg_of_neg_of_pos (by omega) hb
    omega

theorem qlt_of_lt_of_le {x y z : QRat} (h1 : x < y) (h2 : y <= z) : x < z := by
  refine And.intro (qle_trans h1.1 h2) ?_
  intro hxz
  rw [hxz] at h1
  exact h1.2 (qle_antisymm h1.1 h2)

theorem qlt_of_le_of_lt {x y z : QRat} (h1 : x <= y) (h2 : y < z) : x < z := by
  refine And.intro (qle_trans h1 h2.1) ?_
  intro hxz
  rw [<- hxz] at h2
  exact h2.2 (qle_antisymm h1 h2.1).symm

private theorem qlt_trans {x y z : QRat} (h1 : x < y) (h2 : y < z) : x < z :=
  qlt_of_lt_of_le h1 h2.1

private theorem qle_total (x y : QRat) : x <= y \/ y <= x := by
  induction x using Quot.ind
  induction y using Quot.ind
  rename_i a b
  change a.num * b.den <= b.num * a.den \/ b.num * a.den <= a.num * b.den
  omega

private theorem qlt_or_ge (x y : QRat) : x < y \/ y <= x := by
  rcases qle_total x y with hxy | hyx
  . by_cases heq : x = y
    . subst heq; exact Or.inr (qle_refl x)
    . exact Or.inl (And.intro hxy heq)
  . exact Or.inr hyx

theorem qsub_nonneg_iff (x y : QRat) : 0 <= x - y <-> y <= x := by
  induction x using Quot.ind
  induction y using Quot.ind
  rename_i a b
  have hz0 : Int.ofNat 0 = (0 : Int) := rfl
  change Int.ofNat 0 * (a.den * b.den) <= (a.num * b.den + (-b.num) * a.den) * 1
     <-> b.num * a.den <= a.num * b.den
  have e : (a.num * b.den + (-b.num) * a.den) * 1 = a.num * b.den - b.num * a.den := by int_ring
  rw [hz0, Int.zero_mul, e]
  exact Iff.intro Int.le_of_sub_nonneg Int.sub_nonneg_of_le

theorem qsub_pos_iff (x y : QRat) : 0 < x - y <-> y < x := by
  constructor
  . intro h
    refine And.intro ((qsub_nonneg_iff x y).mp h.1) ?_
    intro hyx
    apply h.2
    rw [hyx, qsub_self]
  . intro h
    refine And.intro ((qsub_nonneg_iff x y).mpr h.1) ?_
    intro h0
    apply h.2
    exact ((qsub_eq_zero_iff x y).mp h0.symm).symm

theorem qadd_le_add_right {x y : QRat} (h : x <= y) (z : QRat) :
    x + z <= y + z := by
  rw [<- qsub_nonneg_iff]
  have eqd : (y + z) - (x + z) = y - x := by
    induction x using Quot.ind
    induction y using Quot.ind
    induction z using Quot.ind
    apply Quot.sound; unfold rawAdd rawNeg rawRel; dsimp only; int_ring
  rw [eqd, qsub_nonneg_iff]
  exact h

theorem qadd_le_add {a b c d : QRat} (h1 : a <= b) (h2 : c <= d) :
    a + c <= b + d := by
  apply qle_trans (qadd_le_add_right h1 c)
  rw [qadd_comm b c, qadd_comm b d]
  exact qadd_le_add_right h2 b

theorem qadd_lt_add_of_lt_of_le {a b c d : QRat} (h1 : a < b) (h2 : c <= d) :
    a + c < b + d := by
  rw [<- qsub_pos_iff]
  have eqd : (b + d) - (a + c) = (b - a) + (d - c) := by
    induction a using Quot.ind
    induction b using Quot.ind
    induction c using Quot.ind
    induction d using Quot.ind
    apply Quot.sound; unfold rawAdd rawNeg rawRel; dsimp only; int_ring
  rw [eqd]
  have hb_pos : 0 < b - a := (qsub_pos_iff b a).mpr h1
  have hd_nn : 0 <= d - c := (qsub_nonneg_iff d c).mpr h2
  have hstep : b - a <= (b - a) + (d - c) := by
    have := qadd_le_add_right hd_nn (b - a)
    rw [qzero_add, qadd_comm] at this
    exact this
  exact qlt_of_lt_of_le hb_pos hstep

theorem qadd_lt_add_of_le_of_lt {a b c d : QRat} (h1 : a <= b) (h2 : c < d) :
    a + c < b + d := by
  rw [qadd_comm a c, qadd_comm b d]
  exact qadd_lt_add_of_lt_of_le h2 h1

private theorem qneg_le_neg {x y : QRat} (h : x <= y) : -y <= -x := by
  rw [<- qsub_nonneg_iff]
  have eqd : (-x) - (-y) = y - x := by
    rw [qsub_eq_add_neg, qneg_neg, qadd_comm, <- qsub_eq_add_neg]
  rw [eqd, qsub_nonneg_iff]
  exact h

private theorem qneg_lt_neg {x y : QRat} (h : x < y) : -y < -x := by
  refine And.intro (qneg_le_neg h.1) ?_
  intro heq
  apply h.2
  have := congrArg Neg.neg heq
  rw [qneg_neg, qneg_neg] at this
  exact this.symm

theorem qmul_nonneg {x y : QRat} (hx : 0 <= x) (hy : 0 <= y) : 0 <= x * y := by
  induction x using Quot.ind
  induction y using Quot.ind
  rename_i a b
  have hz0 : Int.ofNat 0 = (0 : Int) := rfl
  change Int.ofNat 0 * a.den <= a.num * 1 at hx
  change Int.ofNat 0 * b.den <= b.num * 1 at hy
  change Int.ofNat 0 * (a.den * b.den) <= (a.num * b.num) * 1
  rw [hz0, Int.zero_mul, Int.mul_one] at hx hy
  rw [hz0, Int.zero_mul, Int.mul_one]
  exact Int.mul_nonneg hx hy

theorem qmul_pos {x y : QRat} (hx : 0 < x) (hy : 0 < y) : 0 < x * y := by
  induction x using Quot.ind
  induction y using Quot.ind
  rename_i a b
  have hz0 : Int.ofNat 0 = (0 : Int) := rfl
  have hx' : Int.ofNat 0 * a.den < a.num * 1 := raw_lt_iff.mp hx
  have hy' : Int.ofNat 0 * b.den < b.num * 1 := raw_lt_iff.mp hy
  rw [hz0, Int.zero_mul, Int.mul_one] at hx' hy'
  apply raw_lt_iff.mpr
  change Int.ofNat 0 * (a.den * b.den) < (a.num * b.num) * 1
  rw [hz0, Int.zero_mul, Int.mul_one]
  exact Int.mul_pos hx' hy'

theorem qmul_ne_zero {x y : QRat} (hx : Ne x 0) (hy : Ne y 0) : Ne (x * y) 0 := by
  induction x using Quot.ind
  induction y using Quot.ind
  rename_i a b
  intro hxy
  have hz0 : Int.ofNat 0 = (0 : Int) := rfl
  have hab := quot_exact_raw hxy
  unfold rawMul rawRel at hab
  dsimp only at hab
  rw [hz0, Int.mul_one, Int.zero_mul] at hab
  rcases Int.mul_eq_zero.mp hab with ha0 | hb0
  . apply hx; apply Quot.sound; unfold rawRel; dsimp only; rw [hz0, Int.zero_mul, Int.mul_one]; exact ha0
  . apply hy; apply Quot.sound; unfold rawRel; dsimp only; rw [hz0, Int.zero_mul, Int.mul_one]; exact hb0

theorem qmul_le_mul_of_nonneg_left {x y z : QRat} (h : y <= z) (hx : 0 <= x) :
    x * y <= x * z := by
  rw [<- qsub_nonneg_iff, <- qmul_sub]
  exact qmul_nonneg hx ((qsub_nonneg_iff z y).mpr h)

theorem qmul_le_mul_of_nonneg_right {x y z : QRat} (h : x <= y) (hz : 0 <= z) :
    x * z <= y * z := by
  rw [qmul_comm x z, qmul_comm y z]
  exact qmul_le_mul_of_nonneg_left h hz

private theorem qmul_lt_mul_of_pos_left {x y z : QRat} (h : y < z) (hx : 0 < x) :
    x * y < x * z := by
  rw [<- qsub_pos_iff, <- qmul_sub]
  exact qmul_pos hx ((qsub_pos_iff z y).mpr h)

private theorem qmul_lt_mul_of_pos_right {x y z : QRat} (h : x < y) (hz : 0 < z) :
    x * z < y * z := by
  rw [qmul_comm x z, qmul_comm y z]
  exact qmul_lt_mul_of_pos_left h hz

theorem qmul_qinv_cancel (x : QRat) (hx : Ne x 0) : x * qinv x hx = 1 := by
  induction x using Quot.ind
  rename_i a
  have hnum_ne : Ne a.num 0 := by
    intro ha0
    apply hx
    apply Quot.sound
    unfold rawRel; dsimp only; simp only [Int.ofNat_eq_coe]; omega
  apply Quot.sound
  unfold rawMul rawInvAux rawRel
  by_cases ha1 : 0 < a.num
  . rw [dif_pos ha1]; dsimp only; int_ring
  . rw [dif_neg ha1]
    have ha2 : a.num < 0 := by omega
    rw [dif_pos ha2]; dsimp only; int_ring

theorem qinv_qmul_cancel (x : QRat) (hx : Ne x 0) : qinv x hx * x = 1 := by
  rw [qmul_comm, qmul_qinv_cancel]

theorem qinv_ne_zero (x : QRat) (hx : Ne x 0) : Ne (qinv x hx) 0 := by
  intro h0
  have h1 := qmul_qinv_cancel x hx
  rw [h0, qmul_zero] at h1
  exact (by qnum : Ne (0 : QRat) 1) h1

theorem qinv_pos {x : QRat} (hx : 0 < x) : 0 < qinv x (qne_of_gt hx) := by
  induction x using Quot.ind
  rename_i a
  have hz0 : Int.ofNat 0 = (0 : Int) := rfl
  have hx' : Int.ofNat 0 * a.den < a.num * 1 := raw_lt_iff.mp hx
  rw [hz0, Int.zero_mul, Int.mul_one] at hx'
  unfold qinv
  change Quot.mk rawRel { num := Int.ofNat 0, den := 1, den_pos := _ }
       < Quot.mk rawRel (rawInvAux a)
  apply raw_lt_iff.mpr
  unfold rawInvAux
  rw [dif_pos hx']
  dsimp only
  rw [hz0, Int.zero_mul, Int.mul_one]
  exact a.den_pos

theorem qdiv_mul_cancel (a b : QRat) (hb : Ne b 0) : qdiv a b hb * b = a := by
  unfold qdiv
  rw [qmul_assoc, qinv_qmul_cancel, qmul_one]

theorem qmul_qdiv_cancel (a b : QRat) (hb : Ne b 0) : b * qdiv a b hb = a := by
  rw [qmul_comm, qdiv_mul_cancel]

theorem qdiv_pos {a b : QRat} (ha : 0 < a) (hb : 0 < b) : 0 < qdiv a b (qne_of_gt hb) :=
  qmul_pos ha (qinv_pos hb)

theorem qdiv_nonneg {a b : QRat} (ha : 0 <= a) (hb : 0 < b) : 0 <= qdiv a b (qne_of_gt hb) :=
  qmul_nonneg ha (qle_of_lt (qinv_pos hb))

theorem qdiv_ne_zero {a b : QRat} (ha : Ne a 0) (hb : Ne b 0) : Ne (qdiv a b hb) 0 :=
  qmul_ne_zero ha (qinv_ne_zero b hb)

theorem qdiv_eq_iff (a b c : QRat) (hb : Ne b 0) : qdiv a b hb = c <-> a = c * b := by
  constructor
  . intro h; rw [<- h, qdiv_mul_cancel]
  . intro h; rw [h]; unfold qdiv; rw [qmul_assoc, qmul_qinv_cancel, qmul_one]

theorem eq_qdiv_iff (c a b : QRat) (hb : Ne b 0) : c = qdiv a b hb <-> c * b = a := by
  constructor
  . intro h; rw [h, qdiv_mul_cancel]
  . intro h; exact ((qdiv_eq_iff a b c hb).mpr h.symm).symm

theorem qdiv_eq_qdiv_iff (a b c d : QRat) (hb : Ne b 0) (hd : Ne d 0) :
    qdiv a b hb = qdiv c d hd <-> a * d = c * b := by
  rw [qdiv_eq_iff a b _ hb]
  constructor
  . intro h
    have hmul := congrArg (fun t => t * d) h
    dsimp only at hmul
    have e : qdiv c d hd * b * d = (qdiv c d hd * d) * b := by
      rw [qmul_assoc, qmul_comm b d, <- qmul_assoc]
    rw [e, qdiv_mul_cancel] at hmul
    exact hmul
  . intro h
    have h1 : (qdiv c d hd * b) * d = a * d := by
      have e : (qdiv c d hd * b) * d = (qdiv c d hd * d) * b := by
        rw [qmul_assoc, qmul_comm b d, <- qmul_assoc]
      rw [e, qdiv_mul_cancel, h.symm]
    have h2 := congrArg (fun t => t * qinv d hd) h1
    dsimp only at h2
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one,
        qmul_assoc, qmul_qinv_cancel, qmul_one] at h2
    exact h2.symm

theorem qdiv_le_iff {a b c : QRat} (hb : 0 < b) :
    qdiv a b (qne_of_gt hb) <= c <-> a <= c * b := by
  constructor
  . intro h
    have hm := qmul_le_mul_of_nonneg_right h (qle_of_lt hb)
    rw [qdiv_mul_cancel] at hm
    exact hm
  . intro h
    have hm := qmul_le_mul_of_nonneg_right h (qle_of_lt (qinv_pos hb))
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one] at hm
    exact hm

theorem le_qdiv_iff {c a b : QRat} (hb : 0 < b) :
    c <= qdiv a b (qne_of_gt hb) <-> c * b <= a := by
  constructor
  . intro h
    have hm := qmul_le_mul_of_nonneg_right h (qle_of_lt hb)
    rw [qdiv_mul_cancel] at hm
    exact hm
  . intro h
    have hm := qmul_le_mul_of_nonneg_right h (qle_of_lt (qinv_pos hb))
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one] at hm
    exact hm

private theorem qdiv_lt_iff {a b c : QRat} (hb : 0 < b) :
    qdiv a b (qne_of_gt hb) < c <-> a < c * b := by
  constructor
  . intro h
    have hm := qmul_lt_mul_of_pos_right h hb
    rw [qdiv_mul_cancel] at hm
    exact hm
  . intro h
    have hm := qmul_lt_mul_of_pos_right h (qinv_pos hb)
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one] at hm
    exact hm

private theorem absQ_nonneg (x : QRat) : 0 <= absQ x := by
  unfold absQ
  by_cases h : 0 <= x
  . rw [if_pos h]; exact h
  . rw [if_neg h]
    rcases qle_total 0 x with h1 | h2
    . exact False.elim (h h1)
    . have := qneg_le_neg h2
      rw [qneg_zero] at this
      exact this

private theorem absQ_of_nonneg {x : QRat} (hx : 0 <= x) : absQ x = x := by
  unfold absQ; rw [if_pos hx]

private theorem absQ_neg (x : QRat) : absQ (-x) = absQ x := by
  by_cases hx0 : x = 0
  . subst hx0; rw [qneg_zero]
  . unfold absQ
    by_cases h1 : 0 <= x
    . have hpos : 0 < x := And.intro h1 (fun h => hx0 h.symm)
      have hnlt : -x < 0 := by
        have := qneg_lt_neg hpos
        rw [qneg_zero] at this; exact this
      have hnle : Not (0 <= -x) := fun h => qlt_irrefl 0 (qlt_of_le_of_lt h hnlt)
      rw [if_neg hnle, if_pos h1, qneg_neg]
    . rcases qle_total 0 x with hle | hge
      . exact False.elim (h1 hle)
      . have hnle : 0 <= -x := by
          have := qneg_le_neg hge; rw [qneg_zero] at this; exact this
        rw [if_pos hnle, if_neg h1]

private theorem absQ_sub_comm (x y : QRat) : absQ (x - y) = absQ (y - x) := by
  have h : y - x = -(x - y) := by
    rw [qsub_eq_add_neg x y, qneg_add, qneg_neg, qadd_comm, <- qsub_eq_add_neg]
  rw [h, absQ_neg]

theorem absQ_le_iff {x b : QRat} : absQ x <= b <-> (-b <= x /\ x <= b) := by
  unfold absQ
  by_cases hx : 0 <= x
  . rw [if_pos hx]
    constructor
    . intro hxb
      refine And.intro ?_ hxb
      have hb0 : 0 <= b := qle_trans hx hxb
      have hnb : -b <= 0 := by have := qneg_le_neg hb0; rw [qneg_zero] at this; exact this
      exact qle_trans hnb hx
    . exact fun h => h.2
  . rw [if_neg hx]
    rcases qle_total x 0 with hx0 | h0x
    . constructor
      . intro hnx
        refine And.intro ?_ ?_
        . have := qneg_le_neg hnx; rw [qneg_neg] at this; exact this
        . have hb0 : 0 <= b := by
            have hn0 : 0 <= -x := by have := qneg_le_neg hx0; rw [qneg_zero] at this; exact this
            exact qle_trans hn0 hnx
          exact qle_trans hx0 hb0
      . intro h
        have := qneg_le_neg h.1; rw [qneg_neg] at this; exact this
    . exact False.elim (hx h0x)

theorem absQ_lt_iff {x b : QRat} : absQ x < b <-> (-b < x /\ x < b) := by
  unfold absQ
  by_cases hx : 0 <= x
  . rw [if_pos hx]
    constructor
    . intro hxb
      refine And.intro ?_ hxb
      have hb0 : 0 < b := qlt_of_le_of_lt hx hxb
      have hnb : -b < 0 := by have := qneg_lt_neg hb0; rw [qneg_zero] at this; exact this
      exact qlt_of_lt_of_le hnb hx
    . exact fun h => h.2
  . rw [if_neg hx]
    rcases qle_total x 0 with hx0 | h0x
    . constructor
      . intro hnx
        refine And.intro ?_ ?_
        . have := qneg_lt_neg hnx; rw [qneg_neg] at this; exact this
        . have hb0 : 0 < b := by
            have hn0 : 0 <= -x := by have := qneg_le_neg hx0; rw [qneg_zero] at this; exact this
            exact qlt_of_le_of_lt hn0 hnx
          exact qlt_of_le_of_lt hx0 hb0
      . intro h
        have := qneg_lt_neg h.1; rw [qneg_neg] at this; exact this
    . exact False.elim (hx h0x)

private theorem le_absQ (x : QRat) : x <= absQ x :=
  (absQ_le_iff.mp (qle_refl (absQ x))).2

private theorem absQ_triangle (x y : QRat) : absQ (x + y) <= absQ x + absQ y := by
  rw [absQ_le_iff]
  have hx := absQ_le_iff.mp (qle_refl (absQ x))
  have hy := absQ_le_iff.mp (qle_refl (absQ y))
  refine And.intro ?_ (qadd_le_add hx.2 hy.2)
  rw [qneg_add]
  exact qadd_le_add hx.1 hy.1

private theorem absQ_mul (x y : QRat) : absQ (x * y) = absQ x * absQ y := by
  by_cases hx0 : x = 0
  . subst hx0; rw [qzero_mul, absQ_of_nonneg (qle_refl 0), qzero_mul]
  . by_cases hy0 : y = 0
    . subst hy0; rw [qmul_zero, absQ_of_nonneg (qle_refl 0), qmul_zero]
    . unfold absQ
      by_cases hx : 0 <= x <;> by_cases hy : 0 <= y
      . rw [if_pos hx, if_pos hy, if_pos (qmul_nonneg hx hy)]
      . rw [if_pos hx, if_neg hy]
        rcases qle_total y 0 with hy0' | h0y
        . have hxpos : 0 < x := And.intro hx (fun h => hx0 h.symm)
          have hyneg : y < 0 := And.intro hy0' hy0
          have hpneg : x * y < 0 := by
            have := qmul_lt_mul_of_pos_left hyneg hxpos
            rw [qmul_zero] at this; exact this
          have hnle : Not (0 <= x * y) := fun h => qlt_irrefl 0 (qlt_of_le_of_lt h hpneg)
          rw [if_neg hnle, qmul_neg]
        . exact False.elim (hy h0y)
      . rw [if_neg hx, if_pos hy]
        rcases qle_total x 0 with hx0' | h0x
        . have hypos : 0 < y := And.intro hy (fun h => hy0 h.symm)
          have hxneg : x < 0 := And.intro hx0' hx0
          have hpneg : x * y < 0 := by
            have := qmul_lt_mul_of_pos_right hxneg hypos
            rw [qzero_mul] at this; exact this
          have hnle : Not (0 <= x * y) := fun h => qlt_irrefl 0 (qlt_of_le_of_lt h hpneg)
          rw [if_neg hnle, qneg_mul]
        . exact False.elim (hx h0x)
      . rw [if_neg hx, if_neg hy]
        rcases qle_total x 0 with hx0' | h0x
        . rcases qle_total y 0 with hy0' | h0y
          . have hnx : 0 <= -x := by have := qneg_le_neg hx0'; rw [qneg_zero] at this; exact this
            have hny : 0 <= -y := by have := qneg_le_neg hy0'; rw [qneg_zero] at this; exact this
            have heq : (-x) * (-y) = x * y := by rw [qneg_mul, qmul_neg, qneg_neg]
            have hnn : 0 <= x * y := by rw [<- heq]; exact qmul_nonneg hnx hny
            rw [if_pos hnn, heq]
          . exact False.elim (hy h0y)
        . exact False.elim (hx h0x)

private theorem absQ_eq_zero_iff (x : QRat) : absQ x = 0 <-> x = 0 := by
  constructor
  . intro h
    have hle : absQ x <= 0 := by rw [h]; exact qle_refl 0
    have hpair := absQ_le_iff.mp hle
    rw [qneg_zero] at hpair
    exact qle_antisymm hpair.2 hpair.1
  . intro h; rw [h]; exact absQ_of_nonneg (qle_refl 0)

private theorem absQ_qdiv_pos (x b : QRat) (hb : 0 < b) :
    absQ (qdiv x b (qne_of_gt hb)) = qdiv (absQ x) b (qne_of_gt hb) := by
  unfold qdiv
  rw [absQ_mul, absQ_of_nonneg (qle_of_lt (qinv_pos hb))]

private theorem maxQ_le_iff {x y z : QRat} : maxQ x y <= z <-> (x <= z /\ y <= z) := by
  unfold maxQ
  by_cases hxy : x <= y
  . rw [if_pos hxy]
    exact Iff.intro (fun hyz => And.intro (qle_trans hxy hyz) hyz) (fun h => h.2)
  . rw [if_neg hxy]
    rcases qle_total y x with hyx | hxy'
    . exact Iff.intro (fun hxz => And.intro hxz (qle_trans hyx hxz)) (fun h => h.1)
    . exact False.elim (hxy hxy')

private theorem le_maxQ_left (x y : QRat) : x <= maxQ x y :=
  (maxQ_le_iff.mp (qle_refl (maxQ x y))).1

private theorem le_maxQ_right (x y : QRat) : y <= maxQ x y :=
  (maxQ_le_iff.mp (qle_refl (maxQ x y))).2

private theorem qsub_add_sub_cancel (a b c : QRat) : (a - b) + (b - c) = a - c := by
  induction a using Quot.ind
  induction b using Quot.ind
  induction c using Quot.ind
  apply Quot.sound; unfold rawAdd rawNeg rawRel; dsimp only; int_ring

private theorem qadd_sub_cancel_left (a b : QRat) : (a + b) - a = b := by
  induction a using Quot.ind
  induction b using Quot.ind
  apply Quot.sound; unfold rawAdd rawNeg rawRel; dsimp only; int_ring

macro "qring" : tactic =>
  `(tactic| (
    try simp only [qsub_eq_add_neg, qmul_add, qadd_mul, qmul_neg, qneg_mul,
      qneg_add, qneg_neg, qone_mul, qmul_one, qzero_mul, qmul_zero,
      qadd_zero, qzero_add, qmul_assoc, qmul_left_comm, qmul_comm]
    try simp only [qadd_assoc, qadd_left_comm, qadd_comm]))

/-! ## Section 1: Two-Component Source Plane `Vec2` and Single-Majorana Compensation -/

abbrev Vec2 := Prod QRat QRat

def zeroV : Vec2 := (0, 0)

def addV (u v : Vec2) : Vec2 := (u.1 + v.1, u.2 + v.2)

def subV (u v : Vec2) : Vec2 := (u.1 - v.1, u.2 - v.2)

def negV (u : Vec2) : Vec2 := (-u.1, -u.2)

def smulV (r : QRat) (u : Vec2) : Vec2 := (r * u.1, r * u.2)

def det2 (u v : Vec2) : QRat :=
  u.1 * v.2 - u.2 * v.1

def wardP (tau d : Vec2) : QRat := det2 tau d

def wardW (c d : Vec2) : QRat := det2 c d

def wardDelta (c tau : Vec2) : QRat := det2 c tau

def wardF (c tau d : Vec2) (hW : Ne (wardW c d) 0) : QRat :=
  qdiv (2 * wardP tau d) (wardW c d) hW

def wardT (c tau d : Vec2) (hW : Ne (wardW c d) 0) : QRat :=
  qdiv (2 * wardDelta c tau) (wardW c d) hW

def wardMassFit (F T : QRat) (hT : Ne T 0) : QRat :=
  qdiv F T hT

def wardMixingA (T : QRat) (hT : Ne T 0) : QRat :=
  2 - qdiv 2 T hT

theorem det2_self (u : Vec2) : det2 u u = 0 := by
  unfold det2
  rw [qmul_comm u.2 u.1, qsub_self]

theorem det2_swap (u v : Vec2) : det2 u v = -(det2 v u) := by
  unfold det2
  apply (qsub_eq_zero_iff _ _).mp
  have h : (u.1 * v.2 - u.2 * v.1) - (-(v.1 * u.2 - v.2 * u.1))
         = (u.1 * v.2 - u.1 * v.2) + (v.1 * u.2 - v.1 * u.2) := by qring
  rw [h, qsub_self, qsub_self, qadd_zero]

theorem det2_add_left (u w v : Vec2) :
    det2 (addV u w) v = det2 u v + det2 w v := by
  unfold det2 addV; dsimp only
  apply (qsub_eq_zero_iff _ _).mp
  have h : ((u.1 + w.1) * v.2 - (u.2 + w.2) * v.1) - ((u.1 * v.2 - u.2 * v.1) + (w.1 * v.2 - w.2 * v.1))
         = (u.1 * v.2 - u.1 * v.2) + (w.1 * v.2 - w.1 * v.2)
           + (u.2 * v.1 - u.2 * v.1) + (w.2 * v.1 - w.2 * v.1) := by qring
  rw [h, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]

theorem det2_add_right (u v w : Vec2) :
    det2 u (addV v w) = det2 u v + det2 u w := by
  rw [det2_swap u (addV v w), det2_add_left, det2_swap v u, det2_swap w u, qneg_add, qneg_neg, qneg_neg]

theorem det2_smul_left (r : QRat) (u v : Vec2) :
    det2 (smulV r u) v = r * det2 u v := by
  unfold det2 smulV; dsimp only
  rw [qmul_sub]
  qring

theorem det2_smul_right (r : QRat) (u v : Vec2) :
    det2 u (smulV r v) = r * det2 u v := by
  rw [det2_swap u (smulV r v), det2_smul_left, det2_swap v u, qmul_neg, qneg_neg]

theorem det2_sub_left (u w v : Vec2) :
    det2 (subV u w) v = det2 u v - det2 w v := by
  have hw : subV u w = addV u (smulV (-1) w) := by
    apply Prod.ext <;> (dsimp only [subV, addV, smulV]; rw [qneg_mul, qone_mul, <- qsub_eq_add_neg])
  rw [hw, det2_add_left, det2_smul_left, qneg_mul, qone_mul, <- qsub_eq_add_neg]

theorem det2_scale_both (r : QRat) (u v : Vec2) :
    det2 (smulV r u) (smulV r v) = (r * r) * det2 u v := by
  rw [det2_smul_left, det2_smul_right, qmul_assoc]

theorem cramer2_identity (c d x : Vec2) :
    smulV (det2 c d) x = addV (smulV (det2 x d) c) (smulV (det2 c x) d) := by
  unfold det2 smulV addV
  apply Prod.ext <;> dsimp only
  . apply (qsub_eq_zero_iff _ _).mp
    have h : ((c.1 * d.2 - c.2 * d.1) * x.1) - ((x.1 * d.2 - x.2 * d.1) * c.1 + (c.1 * x.2 - c.2 * x.1) * d.1)
           = (c.1 * d.2 * x.1 - c.1 * d.2 * x.1) + (c.2 * d.1 * x.1 - c.2 * d.1 * x.1)
             + (c.1 * d.1 * x.2 - c.1 * d.1 * x.2) := by qring
    rw [h, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero]
  . apply (qsub_eq_zero_iff _ _).mp
    have h : ((c.1 * d.2 - c.2 * d.1) * x.2) - ((x.1 * d.2 - x.2 * d.1) * c.2 + (c.1 * x.2 - c.2 * x.1) * d.2)
           = (c.1 * d.2 * x.2 - c.1 * d.2 * x.2) + (c.2 * d.1 * x.2 - c.2 * d.1 * x.2)
             + (c.2 * d.2 * x.1 - c.2 * d.2 * x.1) := by qring
    rw [h, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero]

/-- Positivity and partition normalization of the global vacuum-scalar factor
    `r = Z_star / Z` (`majorana_single_mass_shooting.md` Section 1, lines 7-11). -/
theorem vacuum_scalar_compensation_pos (Z Z_star : QRat)
    (hZ : 0 < Z) (hZ_star : 0 < Z_star) :
    let r := qdiv Z_star Z (qne_of_gt hZ)
    0 < r /\ Ne r 0 /\ r * Z = Z_star := by
  dsimp only
  have hr : 0 < qdiv Z_star Z (qne_of_gt hZ) := qdiv_pos hZ_star hZ
  exact And.intro hr (And.intro (qne_of_gt hr) (qdiv_mul_cancel Z_star Z (qne_of_gt hZ)))

/-- Input derivative centering under global vacuum-scalar compensation
    (`majorana_single_mass_shooting.md` Section 1, lines 13-19):
    when `dR = -Sigma * R` and `dZ = -Sigma_hat`, the quotient-rule derivative of
    `R_nat = (Z_star / Z) * R` equals `-(Sigma - Sigma_hat / Z) * R_nat`
    (applying equally to `partial_m` with `Sigma` and `partial_beta` with `S_g`). -/
theorem vacuum_scalar_derivative_centering (Z Z_star R Sigma Sigma_hat : QRat)
    (hZ : 0 < Z) :
    let hZ_ne := qne_of_gt hZ
    let hZZ_ne := qmul_ne_zero hZ_ne hZ_ne
    let r := qdiv Z_star Z hZ_ne
    let R_nat := r * R
    let dR := (-Sigma) * R
    let dZ := -Sigma_hat
    qdiv (Z_star * dR * Z - Z_star * R * dZ) (Z * Z) hZZ_ne
      = (-(Sigma - qdiv Sigma_hat Z hZ_ne)) * R_nat := by
  dsimp only
  rw [qdiv_eq_iff _ (Z * Z) _ (qmul_ne_zero (qne_of_gt hZ) (qne_of_gt hZ))]
  have h1 : (-(Sigma - qdiv Sigma_hat Z (qne_of_gt hZ))) * (qdiv Z_star Z (qne_of_gt hZ) * R) * (Z * Z)
          = ((-(Sigma * Z - qdiv Sigma_hat Z (qne_of_gt hZ) * Z)) * (qdiv Z_star Z (qne_of_gt hZ) * Z)) * R := by
    qring
  rw [h1, qdiv_mul_cancel Sigma_hat Z (qne_of_gt hZ), qdiv_mul_cancel Z_star Z (qne_of_gt hZ)]
  apply (qsub_eq_zero_iff _ _).mp
  have h2 : (Z_star * ((-Sigma) * R) * Z - Z_star * R * (-Sigma_hat)) - ((-(Sigma * Z - Sigma_hat)) * Z_star * R)
          = (Z_star * R * Sigma_hat - Z_star * R * Sigma_hat)
            + (Z_star * R * Sigma * Z - Z_star * R * Sigma * Z) := by qring
  rw [h2, qsub_self, qsub_self, qadd_zero]

/-- Linear RG blocking chain commutes with `r = Z_star / Z` and leaves calibrated
    marked-to-unmarked ratios invariant (`majorana_single_mass_shooting.md` line 22;
    `OpenAI-QCD-20261104/proof/YM/Massive/Target/Calibration.lean:98-105, 167-171`). -/
theorem linear_rg_ratio_invariance
    (Z Z_star bodyIn markIn : QRat)
    (B_body B_mark : QRat -> QRat)
    (hLinBody : forall s x : QRat, B_body (s * x) = s * B_body x)
    (hLinMark : forall s x : QRat, B_mark (s * x) = s * B_mark x)
    (hZ : 0 < Z) (hZ_star : 0 < Z_star)
    (hBodyOut : Ne (B_body bodyIn) 0) :
    let r := qdiv Z_star Z (qne_of_gt hZ)
    let hScaledBodyOut : Ne (B_body (r * bodyIn)) 0 := by
      rw [hLinBody]; exact qmul_ne_zero (qne_of_gt (qdiv_pos hZ_star hZ)) hBodyOut
    B_body (r * bodyIn) = r * B_body bodyIn
    /\ B_mark (r * markIn) = r * B_mark markIn
    /\ qdiv (B_mark (r * markIn)) (B_body (r * bodyIn)) hScaledBodyOut
       = qdiv (B_mark markIn) (B_body bodyIn) hBodyOut := by
  dsimp only
  refine And.intro (hLinBody _ _) (And.intro (hLinMark _ _) ?_)
  have hr_ne : Ne (qdiv Z_star Z (qne_of_gt hZ)) 0 := qne_of_gt (qdiv_pos hZ_star hZ)
  have hScaled : Ne (B_body (qdiv Z_star Z (qne_of_gt hZ) * bodyIn)) 0 := by
    rw [hLinBody]; exact qmul_ne_zero hr_ne hBodyOut
  rw [qdiv_eq_qdiv_iff _ _ _ _ hScaled hBodyOut, hLinBody, hLinMark]
  qring

/-- Global vacuum-scalar compensation scales all `2 x 2` source determinants by `r^2`
    and leaves `F = 2 P / W_hat`, `T = 2 delta_hat / W_hat`, `m_fit = F / T`, and
    `A = 2 - 2 / T` strictly invariant (`majorana_single_mass_shooting.md` lines 22, 26-39). -/
theorem ward_compensation_invariance
    (Z Z_star : QRat) (c tau d b : Vec2)
    (hZ : 0 < Z) (hZ_star : 0 < Z_star)
    (hW_pos : 0 < wardW c d) (hDelta_ne : Ne (wardDelta c tau) 0) :
    let r := qdiv Z_star Z (qne_of_gt hZ)
    let c' := smulV r c
    let tau' := smulV r tau
    let d' := smulV r d
    let b' := smulV r b
    let hW_ne := qne_of_gt hW_pos
    let hW'_pos : 0 < wardW c' d' := by
      unfold wardW; rw [det2_scale_both]
      exact qmul_pos (qmul_pos (qdiv_pos hZ_star hZ) (qdiv_pos hZ_star hZ)) hW_pos
    let hW'_ne := qne_of_gt hW'_pos
    let h2_ne : Ne (2 : QRat) 0 := by qnum
    let hT_ne : Ne (wardT c tau d hW_ne) 0 :=
      qdiv_ne_zero (qmul_ne_zero h2_ne hDelta_ne) hW_ne
    let hDelta'_ne : Ne (wardDelta c' tau') 0 := by
      unfold wardDelta; rw [det2_scale_both]
      exact qmul_ne_zero (qmul_ne_zero (qne_of_gt (qdiv_pos hZ_star hZ)) (qne_of_gt (qdiv_pos hZ_star hZ))) hDelta_ne
    let hT'_ne : Ne (wardT c' tau' d' hW'_ne) 0 :=
      qdiv_ne_zero (qmul_ne_zero h2_ne hDelta'_ne) hW'_ne
    wardP tau' d' = (r * r) * wardP tau d
    /\ wardW c' d' = (r * r) * wardW c d
    /\ wardDelta c' tau' = (r * r) * wardDelta c tau
    /\ det2 b' d' = (r * r) * det2 b d
    /\ det2 c' b' = (r * r) * det2 c b
    /\ wardF c' tau' d' hW'_ne = wardF c tau d hW_ne
    /\ wardT c' tau' d' hW'_ne = wardT c tau d hW_ne
    /\ wardMassFit (wardF c' tau' d' hW'_ne) (wardT c' tau' d' hW'_ne) hT'_ne
       = wardMassFit (wardF c tau d hW_ne) (wardT c tau d hW_ne) hT_ne
    /\ wardMassFit (wardF c tau d hW_ne) (wardT c tau d hW_ne) hT_ne
       = qdiv (wardP tau d) (wardDelta c tau) hDelta_ne
    /\ wardMixingA (wardT c' tau' d' hW'_ne) hT'_ne = wardMixingA (wardT c tau d hW_ne) hT_ne
    /\ wardMixingA (wardT c tau d hW_ne) hT_ne = 2 - qdiv (wardW c d) (wardDelta c tau) hDelta_ne := by
  dsimp only
  have hr_pos : 0 < qdiv Z_star Z (qne_of_gt hZ) := qdiv_pos hZ_star hZ
  have hW_ne : Ne (wardW c d) 0 := qne_of_gt hW_pos
  have hW'_pos : 0 < wardW (smulV (qdiv Z_star Z (qne_of_gt hZ)) c) (smulV (qdiv Z_star Z (qne_of_gt hZ)) d) := by
    unfold wardW; rw [det2_scale_both]; exact qmul_pos (qmul_pos hr_pos hr_pos) hW_pos
  have hW'_ne : Ne (wardW (smulV (qdiv Z_star Z (qne_of_gt hZ)) c) (smulV (qdiv Z_star Z (qne_of_gt hZ)) d)) 0 :=
    qne_of_gt hW'_pos
  have h2_ne : Ne (2 : QRat) 0 := by qnum
  have hT_ne : Ne (wardT c tau d hW_ne) 0 := qdiv_ne_zero (qmul_ne_zero h2_ne hDelta_ne) hW_ne
  have hF_eq : wardF (smulV (qdiv Z_star Z (qne_of_gt hZ)) c)
                     (smulV (qdiv Z_star Z (qne_of_gt hZ)) tau)
                     (smulV (qdiv Z_star Z (qne_of_gt hZ)) d) hW'_ne
             = wardF c tau d hW_ne := by
    unfold wardF
    rw [qdiv_eq_qdiv_iff _ _ _ _ hW'_ne hW_ne]
    unfold wardP wardW
    rw [det2_scale_both, det2_scale_both]
    qring
  have hT_eq : wardT (smulV (qdiv Z_star Z (qne_of_gt hZ)) c)
                     (smulV (qdiv Z_star Z (qne_of_gt hZ)) tau)
                     (smulV (qdiv Z_star Z (qne_of_gt hZ)) d) hW'_ne
             = wardT c tau d hW_ne := by
    unfold wardT
    rw [qdiv_eq_qdiv_iff _ _ _ _ hW'_ne hW_ne]
    unfold wardDelta wardW
    rw [det2_scale_both, det2_scale_both]
    qring
  have hMass_simp : wardMassFit (wardF c tau d hW_ne) (wardT c tau d hW_ne) hT_ne
                  = qdiv (wardP tau d) (wardDelta c tau) hDelta_ne := by
    unfold wardMassFit
    rw [qdiv_eq_qdiv_iff _ _ _ _ hT_ne hDelta_ne]
    unfold wardF wardT
    have e1 : qdiv (2 * wardP tau d) (wardW c d) hW_ne * wardDelta c tau
            = qdiv (2 * wardP tau d * wardDelta c tau) (wardW c d) hW_ne := by
      rw [eq_qdiv_iff _ _ _ hW_ne]
      have : qdiv (2 * wardP tau d) (wardW c d) hW_ne * wardDelta c tau * wardW c d
           = (qdiv (2 * wardP tau d) (wardW c d) hW_ne * wardW c d) * wardDelta c tau := by qring
      rw [this, qdiv_mul_cancel]
    have e2 : wardP tau d * qdiv (2 * wardDelta c tau) (wardW c d) hW_ne
            = qdiv (2 * wardP tau d * wardDelta c tau) (wardW c d) hW_ne := by
      rw [eq_qdiv_iff _ _ _ hW_ne]
      have : wardP tau d * qdiv (2 * wardDelta c tau) (wardW c d) hW_ne * wardW c d
           = wardP tau d * (qdiv (2 * wardDelta c tau) (wardW c d) hW_ne * wardW c d) := by qring
      rw [this, qdiv_mul_cancel]; qring
    rw [e1, e2]
  have hMix_simp : wardMixingA (wardT c tau d hW_ne) hT_ne
                 = 2 - qdiv (wardW c d) (wardDelta c tau) hDelta_ne := by
    unfold wardMixingA
    suffices hq : qdiv 2 (wardT c tau d hW_ne) hT_ne = qdiv (wardW c d) (wardDelta c tau) hDelta_ne by
      rw [hq]
    rw [qdiv_eq_qdiv_iff _ _ _ _ hT_ne hDelta_ne]
    unfold wardT
    have : wardW c d * qdiv (2 * wardDelta c tau) (wardW c d) hW_ne
         = qdiv (2 * wardDelta c tau) (wardW c d) hW_ne * wardW c d := by qring
    rw [this, qdiv_mul_cancel]
  refine And.intro (det2_scale_both _ _ _)
    (And.intro (det2_scale_both _ _ _)
      (And.intro (det2_scale_both _ _ _)
        (And.intro (det2_scale_both _ _ _)
          (And.intro (det2_scale_both _ _ _)
            (And.intro hF_eq
              (And.intro hT_eq
                (And.intro ?_ (And.intro hMass_simp (And.intro ?_ hMix_simp)))))))))
  . unfold wardMassFit
    rw [qdiv_eq_qdiv_iff _ _ _ _ _ hT_ne, hF_eq, hT_eq]
  . unfold wardMixingA
    suffices hq : qdiv 2 (wardT (smulV (qdiv Z_star Z (qne_of_gt hZ)) c)
                                (smulV (qdiv Z_star Z (qne_of_gt hZ)) tau)
                                (smulV (qdiv Z_star Z (qne_of_gt hZ)) d) hW'_ne) _
                = qdiv 2 (wardT c tau d hW_ne) hT_ne by
      rw [hq]
    rw [qdiv_eq_qdiv_iff _ _ _ _ _ hT_ne, hT_eq]

/-- Exact planar decomposition `2 * tau = F * c + T * d` in the `2`-component source plane
    when `W_hat = det2(c, d) != 0` (companion `PR #268` at `91029a50`:
    `majorana_single_mass_shooting.md` lines 28-30; `x2a_connected_ward_schur.md` lines 9-16). -/
theorem two_tau_planar_decomposition (c tau d : Vec2) (hW : Ne (wardW c d) 0) :
    smulV 2 tau = addV (smulV (wardF c tau d hW) c) (smulV (wardT c tau d hW) d) := by
  have hcram := cramer2_identity c d tau
  unfold wardF wardT wardP wardDelta wardW at *
  apply Prod.ext <;> dsimp only [smulV, addV]
  . have h1 := congrArg Prod.fst hcram
    dsimp only [smulV, addV] at h1
    have hmul : (qdiv (2 * det2 tau d) (det2 c d) hW * c.1 + qdiv (2 * det2 c tau) (det2 c d) hW * d.1) * det2 c d
              = (2 * tau.1) * det2 c d := by
      have e : (qdiv (2 * det2 tau d) (det2 c d) hW * c.1 + qdiv (2 * det2 c tau) (det2 c d) hW * d.1) * det2 c d
             = (qdiv (2 * det2 tau d) (det2 c d) hW * det2 c d) * c.1
               + (qdiv (2 * det2 c tau) (det2 c d) hW * det2 c d) * d.1 := by qring
      rw [e, qdiv_mul_cancel, qdiv_mul_cancel]
      have e2 : (2 * det2 tau d) * c.1 + (2 * det2 c tau) * d.1
              = 2 * (det2 tau d * c.1 + det2 c tau * d.1) := by qring
      rw [e2, <- h1]; qring
    have hcancel := congrArg (fun t => t * qinv (det2 c d) hW) hmul
    dsimp only at hcancel
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one,
        qmul_assoc, qmul_qinv_cancel, qmul_one] at hcancel
    exact hcancel.symm
  . have h2 := congrArg Prod.snd hcram
    dsimp only [smulV, addV] at h2
    have hmul : (qdiv (2 * det2 tau d) (det2 c d) hW * c.2 + qdiv (2 * det2 c tau) (det2 c d) hW * d.2) * det2 c d
              = (2 * tau.2) * det2 c d := by
      have e : (qdiv (2 * det2 tau d) (det2 c d) hW * c.2 + qdiv (2 * det2 c tau) (det2 c d) hW * d.2) * det2 c d
             = (qdiv (2 * det2 tau d) (det2 c d) hW * det2 c d) * c.2
               + (qdiv (2 * det2 c tau) (det2 c d) hW * det2 c d) * d.2 := by qring
      rw [e, qdiv_mul_cancel, qdiv_mul_cancel]
      have e2 : (2 * det2 tau d) * c.2 + (2 * det2 c tau) * d.2
              = 2 * (det2 tau d * c.2 + det2 c tau * d.2) := by qring
      rw [e2, <- h2]; qring
    have hcancel := congrArg (fun t => t * qinv (det2 c d) hW) hmul
    dsimp only at hcancel
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one,
        qmul_assoc, qmul_qinv_cancel, qmul_one] at hcancel
    exact hcancel.symm

/-- Exact Ward defect coordinate identities (`majorana_single_mass_shooting.md` lines 26, 32-34):
    `2 * tau = d + m * c + b` implies `F = m + det2(b, d) / W_hat` and
    `T = 1 + det2(c, b) / W_hat`. -/
theorem ward_defect_coordinate_identities
    (c tau d b : Vec2) (m : QRat)
    (hW_pos : 0 < wardW c d)
    (hWard : smulV 2 tau = addV (addV d (smulV m c)) b) :
    let hW_ne := qne_of_gt hW_pos
    wardF c tau d hW_ne = m + qdiv (det2 b d) (wardW c d) hW_ne
    /\ wardT c tau d hW_ne = 1 + qdiv (det2 c b) (wardW c d) hW_ne := by
  dsimp only
  have hW_ne : Ne (wardW c d) 0 := qne_of_gt hW_pos
  constructor
  . unfold wardF wardP
    rw [qdiv_eq_iff _ _ _ hW_ne]
    have hdet : det2 (smulV 2 tau) d = det2 (addV (addV d (smulV m c)) b) d := by rw [hWard]
    rw [det2_smul_left, det2_add_left, det2_add_left, det2_self, det2_smul_left, qzero_add] at hdet
    rw [hdet, qadd_mul, qdiv_mul_cancel]
    rfl
  . unfold wardT wardDelta
    rw [qdiv_eq_iff _ _ _ hW_ne]
    have hdet : det2 c (smulV 2 tau) = det2 c (addV (addV d (smulV m c)) b) := by rw [hWard]
    rw [det2_smul_right, det2_add_right, det2_add_right, det2_smul_right, det2_self,
        qmul_zero, qadd_zero] at hdet
    rw [hdet, qadd_mul, qone_mul, qdiv_mul_cancel]
    rfl

/-- Complete two-component Ward fit closure (`majorana_single_mass_shooting.md` lines 26, 36-40):
    for `s = d - 2 * tau`, `0 < W_hat`, and `delta_hat != 0` (`T != 0`),
    `s + m_fit * c + A * tau = 0`; at a numerator root `F = 0`, `m_fit = 0` and `s + A * tau = 0`. -/
theorem ward_two_component_fit_closure
    (c tau d : Vec2)
    (hW_pos : 0 < wardW c d) (hDelta_ne : Ne (wardDelta c tau) 0) :
    let hW_ne := qne_of_gt hW_pos
    let s := subV d (smulV 2 tau)
    let F := wardF c tau d hW_ne
    let T := wardT c tau d hW_ne
    let h2_ne : Ne (2 : QRat) 0 := by qnum
    let hT_ne : Ne T 0 := qdiv_ne_zero (qmul_ne_zero h2_ne hDelta_ne) hW_ne
    let m_fit := wardMassFit F T hT_ne
    let A := wardMixingA T hT_ne
    addV (addV s (smulV m_fit c)) (smulV A tau) = zeroV
    /\ (F = 0 -> m_fit = 0 /\ addV s (smulV A tau) = zeroV) := by
  dsimp only
  have hW_ne : Ne (wardW c d) 0 := qne_of_gt hW_pos
  have h2_ne : Ne (2 : QRat) 0 := by qnum
  let F := wardF c tau d hW_ne
  let T := wardT c tau d hW_ne
  have hT_ne : Ne T 0 := qdiv_ne_zero (qmul_ne_zero h2_ne hDelta_ne) hW_ne
  have hplan := two_tau_planar_decomposition c tau d hW_ne
  have hvec : addV (addV (subV d (smulV 2 tau)) (smulV (wardMassFit F T hT_ne) c))
                   (smulV (wardMixingA T hT_ne) tau) = zeroV := by
    apply Prod.ext <;> dsimp only [addV, subV, smulV, zeroV, wardMassFit, wardMixingA]
    . have hp1 := congrArg Prod.fst hplan
      dsimp only [smulV, addV] at hp1
      have hmul : ((d.1 - 2 * tau.1 + qdiv F T hT_ne * c.1) + (2 - qdiv 2 T hT_ne) * tau.1) * T = 0 := by
        have e : ((d.1 - 2 * tau.1 + qdiv F T hT_ne * c.1) + (2 - qdiv 2 T hT_ne) * tau.1) * T
               = (qdiv F T hT_ne * T) * c.1 + T * d.1 - (qdiv 2 T hT_ne * T) * tau.1
                 + (2 * tau.1 * T - 2 * tau.1 * T) := by qring
        rw [e, qdiv_mul_cancel, qdiv_mul_cancel, qsub_self, qadd_zero]
        dsimp only [F, T]
        rw [hp1]
        apply (qsub_eq_zero_iff _ _).mpr; qring
      have h0 := congrArg (fun x => x * qinv T hT_ne) hmul
      dsimp only at h0
      rw [qmul_assoc, qmul_qinv_cancel, qmul_one, qzero_mul] at h0
      exact h0
    . have hp2 := congrArg Prod.snd hplan
      dsimp only [smulV, addV] at hp2
      have hmul : ((d.2 - 2 * tau.2 + qdiv F T hT_ne * c.2) + (2 - qdiv 2 T hT_ne) * tau.2) * T = 0 := by
        have e : ((d.2 - 2 * tau.2 + qdiv F T hT_ne * c.2) + (2 - qdiv 2 T hT_ne) * tau.2) * T
               = (qdiv F T hT_ne * T) * c.2 + T * d.2 - (qdiv 2 T hT_ne * T) * tau.2
                 + (2 * tau.2 * T - 2 * tau.2 * T) := by qring
        rw [e, qdiv_mul_cancel, qdiv_mul_cancel, qsub_self, qadd_zero]
        dsimp only [F, T]
        rw [hp2]
        apply (qsub_eq_zero_iff _ _).mpr; qring
      have h0 := congrArg (fun x => x * qinv T hT_ne) hmul
      dsimp only at h0
      rw [qmul_assoc, qmul_qinv_cancel, qmul_one, qzero_mul] at h0
      exact h0
  refine And.intro hvec ?_
  intro hF0
  have hm0 : wardMassFit F T hT_ne = 0 := by
    unfold wardMassFit qdiv
    dsimp only [F]
    rw [hF0, qzero_mul]
  refine And.intro hm0 ?_
  have hvec' := hvec
  rw [hm0] at hvec'
  have hsm0 : addV (subV d (smulV 2 tau)) (smulV 0 c) = subV d (smulV 2 tau) := by
    apply Prod.ext <;> (dsimp only [addV, smulV]; rw [qzero_mul, qadd_zero])
  rw [hsm0] at hvec'
  exact hvec'

/-! ## Section 2: Finite Two-Knob Schur Slope & Rectangle Bracketing -/

private theorem abs_sub_le_bounds {x x0 r : QRat} (h : absQ (x - x0) <= r) :
    x0 - r <= x /\ x <= x0 + r := by
  have hp := absQ_le_iff.mp h
  constructor
  . have := qadd_le_add_right hp.1 x0
    have e : (-r) + x0 = x0 - r := by rw [qadd_comm, <- qsub_eq_add_neg]
    have e2 : (x - x0) + x0 = x := by rw [qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
    rw [e, e2] at this; exact this
  . have := qadd_le_add_right hp.2 x0
    have e2 : (x - x0) + x0 = x := by rw [qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
    rw [e2, qadd_comm r x0] at this; exact this

private theorem monotone_abs_lower {g : QRat -> QRat} {a x1 x2 : QRat}
    (hmono : forall u v : QRat, x1 <= u -> u <= v -> v <= x2 -> a * (v - u) <= g v - g u)
    (u v : QRat) (hu1 : x1 <= u) (hux : u <= x2) (hv1 : x1 <= v) (hvx : v <= x2) :
    a * absQ (v - u) <= absQ (g v - g u) := by
  rcases qle_total u v with huv | hvu
  . have hm := hmono u v hu1 huv hvx
    have hvu0 : 0 <= v - u := (qsub_nonneg_iff v u).mpr huv
    rw [absQ_of_nonneg hvu0]
    exact qle_trans hm (le_absQ _)
  . have hm := hmono v u hv1 hvu hux
    have huv0 : 0 <= u - v := (qsub_nonneg_iff u v).mpr hvu
    rw [absQ_sub_comm v u, absQ_of_nonneg huv0, absQ_sub_comm (g v) (g u)]
    exact qle_trans hm (le_absQ _)

/-- `beta`-face sign bracketing, uniqueness of `G`-roots at fixed `m`, and implicit
    section offset/Lipschitz bounds (`majorana_single_mass_shooting.md` Section 3, lines 44-55). -/
theorem two_knob_beta_face_bracketing
    (G : QRat -> QRat -> QRat)
    (beta_0 m_0 r s a b_g E_kappa : QRat)
    (ha : 0 < a) (hbg : 0 <= b_g) (hr : 0 < r) (hs : 0 < s)
    (hCenterG : absQ (G beta_0 m_0) <= E_kappa)
    (hG_beta : forall m b1 b2 : QRat, absQ (m - m_0) <= r ->
      beta_0 - s <= b1 -> b1 <= b2 -> b2 <= beta_0 + s ->
      a * (b2 - b1) <= G b2 m - G b1 m)
    (hG_m : forall b m1 m2 : QRat, absQ (b - beta_0) <= s ->
      absQ (m1 - m_0) <= r -> absQ (m2 - m_0) <= r ->
      absQ (G b m2 - G b m1) <= b_g * absQ (m2 - m1))
    (hMarginG : E_kappa + b_g * r < a * s) :
    (forall m : QRat, absQ (m - m_0) <= r ->
      G (beta_0 - s) m < 0 /\ 0 < G (beta_0 + s) m)
    /\ (forall m b1 b2 : QRat, absQ (m - m_0) <= r ->
        absQ (b1 - beta_0) <= s -> absQ (b2 - beta_0) <= s ->
        G b1 m = 0 -> G b2 m = 0 -> b1 = b2)
    /\ (forall beta_sec : QRat -> QRat,
        (forall m : QRat, absQ (m - m_0) <= r ->
          absQ (beta_sec m - beta_0) <= s /\ G (beta_sec m) m = 0) ->
        absQ (beta_sec m_0 - beta_0) <= qdiv E_kappa a (qne_of_gt ha)
        /\ (forall m1 m2 : QRat, absQ (m1 - m_0) <= r -> absQ (m2 - m_0) <= r ->
            absQ (beta_sec m2 - beta_sec m1) <= qdiv b_g a (qne_of_gt ha) * absQ (m2 - m1))
        /\ (forall m : QRat, absQ (m - m_0) <= r -> absQ (beta_sec m - beta_0) < s)) := by
  have hb0_in : absQ (beta_0 - beta_0) <= s := by
    rw [qsub_self, absQ_of_nonneg (qle_refl 0)]; exact qle_of_lt hs
  have hm0_in : absQ (m_0 - m_0) <= r := by
    rw [qsub_self, absQ_of_nonneg (qle_refl 0)]; exact qle_of_lt hr
  have ed_b_lo : beta_0 - (beta_0 - s) = s := by
    induction beta_0 using Quot.ind; induction s using Quot.ind
    apply Quot.sound; unfold rawAdd rawNeg rawRel; dsimp only; int_ring
  have ed_b_hi : (beta_0 + s) - beta_0 = s := qadd_sub_cancel_left beta_0 s
  have hb0_lo : beta_0 - s <= beta_0 := by
    rw [<- qsub_nonneg_iff, ed_b_lo]; exact qle_of_lt hs
  have hb0_hi : beta_0 <= beta_0 + s := by
    rw [<- qsub_nonneg_iff, ed_b_hi]; exact qle_of_lt hs
  refine And.intro ?_ (And.intro ?_ ?_)
  . intro m hm
    have hshift : absQ (G beta_0 m - G beta_0 m_0) <= b_g * r :=
      qle_trans (hG_m beta_0 m_0 m hb0_in hm0_in hm) (qmul_le_mul_of_nonneg_left hm hbg)
    have hGm_abs : absQ (G beta_0 m) <= E_kappa + b_g * r := by
      have heq : G beta_0 m = G beta_0 m_0 + (G beta_0 m - G beta_0 m_0) := by
        rw [qadd_comm, qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
      rw [heq]
      exact qle_trans (absQ_triangle _ _) (qadd_le_add hCenterG hshift)
    have hGm_pair := absQ_le_iff.mp hGm_abs
    constructor
    . have hstep := hG_beta m (beta_0 - s) beta_0 hm (qle_refl _) hb0_lo hb0_hi
      rw [ed_b_lo] at hstep
      have hle : G (beta_0 - s) m + a * s <= G beta_0 m := by
        have := qadd_le_add_right hstep (G (beta_0 - s) m)
        have er : (G beta_0 m - G (beta_0 - s) m) + G (beta_0 - s) m = G beta_0 m := by
          rw [qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
        rw [er, qadd_comm] at this; exact this
      have hlt : G (beta_0 - s) m + a * s < a * s :=
        qlt_of_le_of_lt (qle_trans hle hGm_pair.2) hMarginG
      have hsub := qadd_lt_add_of_lt_of_le hlt (qle_refl (-(a * s)))
      rw [qadd_assoc, qadd_neg_cancel, qadd_zero] at hsub
      exact hsub
    . have hstep := hG_beta m beta_0 (beta_0 + s) hm hb0_lo hb0_hi (qle_refl _)
      rw [ed_b_hi] at hstep
      have hge : G beta_0 m + a * s <= G (beta_0 + s) m := by
        have := qadd_le_add_right hstep (G beta_0 m)
        have er : (G (beta_0 + s) m - G beta_0 m) + G beta_0 m = G (beta_0 + s) m := by
          rw [qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
        rw [er, qadd_comm] at this; exact this
      have hgt : 0 < G beta_0 m + a * s := by
        have h1 : -(E_kappa + b_g * r) + a * s <= G beta_0 m + a * s :=
          qadd_le_add_right hGm_pair.1 (a * s)
        have hpos : 0 < a * s - (E_kappa + b_g * r) := (qsub_pos_iff _ _).mpr hMarginG
        have e : -(E_kappa + b_g * r) + a * s = a * s - (E_kappa + b_g * r) := by
          rw [qadd_comm, <- qsub_eq_add_neg]
        rw [<- e] at hpos
        exact qlt_of_lt_of_le hpos h1
      exact qlt_of_lt_of_le hgt hge
  . intro m b1 b2 hm hb1 hb2 hz1 hz2
    have hb1_bd := abs_sub_le_bounds hb1
    have hb2_bd := abs_sub_le_bounds hb2
    have habs := monotone_abs_lower (fun u v hu huv hv => hG_beta m u v hm hu huv hv)
      b1 b2 hb1_bd.1 hb1_bd.2 hb2_bd.1 hb2_bd.2
    rw [hz1, hz2, qsub_self, absQ_of_nonneg (qle_refl 0)] at habs
    have h0 : absQ (b2 - b1) <= 0 := by
      have hm := qmul_le_mul_of_nonneg_left habs (qle_of_lt (qinv_pos ha))
      rw [<- qmul_assoc, qinv_qmul_cancel _ (qne_of_gt ha), qone_mul, qmul_zero] at hm
      exact hm
    have heq0 : absQ (b2 - b1) = 0 := qle_antisymm h0 (absQ_nonneg _)
    exact ((qsub_eq_zero_iff b2 b1).mp ((absQ_eq_zero_iff _).mp heq0)).symm
  . intro beta_sec hsec
    have h0 := hsec m_0 hm0_in
    have h0_bd := abs_sub_le_bounds h0.1
    have hoff : absQ (beta_sec m_0 - beta_0) <= qdiv E_kappa a (qne_of_gt ha) := by
      rw [le_qdiv_iff ha, qmul_comm]
      have habs := monotone_abs_lower (fun u v hu huv hv => hG_beta m_0 u v hm0_in hu huv hv)
        beta_0 (beta_sec m_0) hb0_lo hb0_hi h0_bd.1 h0_bd.2
      rw [h0.2] at habs
      have hzero : absQ (0 - G beta_0 m_0) = absQ (G beta_0 m_0) := by
        rw [absQ_sub_comm, qsub_eq_add_neg, qneg_zero, qadd_zero]
      rw [hzero] at habs
      exact qle_trans habs hCenterG
    have hlip : forall m1 m2 : QRat, absQ (m1 - m_0) <= r -> absQ (m2 - m_0) <= r ->
        absQ (beta_sec m2 - beta_sec m1) <= qdiv b_g a (qne_of_gt ha) * absQ (m2 - m1) := by
      intro m1 m2 hm1 hm2
      have hs1 := hsec m1 hm1
      have hs2 := hsec m2 hm2
      have hb1_bd := abs_sub_le_bounds hs1.1
      have hb2_bd := abs_sub_le_bounds hs2.1
      have habs := monotone_abs_lower (fun u v hu huv hv => hG_beta m2 u v hm2 hu huv hv)
        (beta_sec m1) (beta_sec m2) hb1_bd.1 hb1_bd.2 hb2_bd.1 hb2_bd.2
      rw [hs2.2] at habs
      have hzero : absQ (0 - G (beta_sec m1) m2) = absQ (G (beta_sec m1) m2 - G (beta_sec m1) m1) := by
        rw [absQ_sub_comm 0 _, qsub_eq_add_neg, qneg_zero, qadd_zero]
        have : G (beta_sec m1) m2 - G (beta_sec m1) m1 = G (beta_sec m1) m2 := by
          rw [hs1.2, qsub_eq_add_neg, qneg_zero, qadd_zero]
        rw [this]
      rw [hzero] at habs
      have hcomb : a * absQ (beta_sec m2 - beta_sec m1) <= b_g * absQ (m2 - m1) :=
        qle_trans habs (hG_m (beta_sec m1) m1 m2 hs1.1 hm1 hm2)
      have hm := qmul_le_mul_of_nonneg_left hcomb (qle_of_lt (qinv_pos ha))
      rw [<- qmul_assoc, qinv_qmul_cancel _ (qne_of_gt ha), qone_mul] at hm
      have eqr : qinv a (qne_of_gt ha) * (b_g * absQ (m2 - m1))
               = qdiv b_g a (qne_of_gt ha) * absQ (m2 - m1) := by
        unfold qdiv; qring
      rw [eqr] at hm
      exact hm
    refine And.intro hoff (And.intro hlip ?_)
    intro m hm
    have heq : beta_sec m - beta_0 = (beta_sec m - beta_sec m_0) + (beta_sec m_0 - beta_0) :=
      (qsub_add_sub_cancel (beta_sec m) (beta_sec m_0) beta_0).symm
    have htri : absQ (beta_sec m - beta_0)
              <= qdiv b_g a (qne_of_gt ha) * r + qdiv E_kappa a (qne_of_gt ha) := by
      rw [heq]
      apply qle_trans (absQ_triangle _ _)
      refine qadd_le_add ?_ hoff
      exact qle_trans (hlip m_0 m hm0_in hm)
        (qmul_le_mul_of_nonneg_left hm (qdiv_nonneg hbg ha))
    have hlt_s : qdiv b_g a (qne_of_gt ha) * r + qdiv E_kappa a (qne_of_gt ha) < s := by
      have eqd : qdiv b_g a (qne_of_gt ha) * r + qdiv E_kappa a (qne_of_gt ha)
               = qdiv (E_kappa + b_g * r) a (qne_of_gt ha) := by
        rw [eq_qdiv_iff _ _ _ (qne_of_gt ha), qadd_mul]
        have e1 : qdiv b_g a (qne_of_gt ha) * r * a = (qdiv b_g a (qne_of_gt ha) * a) * r := by qring
        rw [e1, qdiv_mul_cancel, qdiv_mul_cancel, qadd_comm]
      rw [eqd, qdiv_lt_iff ha, qmul_comm s a]
      exact hMarginG
    exact qlt_of_le_of_lt htri hlt_s

/-- Pointwise gauge-constrained Schur slope lower bound (`majorana_single_mass_shooting.md`
    Section 3, lines 46-58):
    `G_beta >= a > 0`, `|G_m| <= b_g`, `F_m >= d_0 > 0`, `|F_beta| <= c_g` imply
    `|-G_m / G_beta| <= b_g / a` and `F_m - F_beta * G_m / G_beta >= mu = d_0 - b_g * c_g / a`. -/
theorem two_knob_pointwise_schur_slope
    (G_beta G_m F_m F_beta a b_g d_0 c_g : QRat)
    (ha : 0 < a) (haG : a <= G_beta)
    (hGm : absQ G_m <= b_g) (hd0 : 0 < d_0) (hdF : d_0 <= F_m)
    (hFb : absQ F_beta <= c_g)
    (hmu : 0 < d_0 - qdiv (b_g * c_g) a (qne_of_gt ha)) :
    let hGb_pos : 0 < G_beta := qlt_of_lt_of_le ha haG
    let hGb_ne := qne_of_gt hGb_pos
    let mu := d_0 - qdiv (b_g * c_g) a (qne_of_gt ha)
    let beta_prime := -(qdiv G_m G_beta hGb_ne)
    0 < F_m
    /\ absQ beta_prime <= qdiv b_g a (qne_of_gt ha)
    /\ (forall bp : QRat, absQ bp <= qdiv b_g a (qne_of_gt ha) ->
        mu <= F_m + F_beta * bp)
    /\ (0 < mu /\ mu <= F_m - qdiv (F_beta * G_m) G_beta hGb_ne) := by
  dsimp only
  have hFm_pos : 0 < F_m := qlt_of_lt_of_le hd0 hdF
  have hGb_pos : 0 < G_beta := qlt_of_lt_of_le ha haG
  have hGb_ne := qne_of_gt hGb_pos
  have hbg0 : 0 <= b_g := qle_trans (absQ_nonneg G_m) hGm
  have hcg0 : 0 <= c_g := qle_trans (absQ_nonneg F_beta) hFb
  have hbp_bd : absQ (-(qdiv G_m G_beta hGb_ne)) <= qdiv b_g a (qne_of_gt ha) := by
    rw [absQ_neg, absQ_qdiv_pos G_m G_beta hGb_pos, qdiv_le_iff hGb_pos]
    have h2 : b_g = qdiv b_g a (qne_of_gt ha) * a := (qdiv_mul_cancel b_g a (qne_of_gt ha)).symm
    have h3 : qdiv b_g a (qne_of_gt ha) * a <= qdiv b_g a (qne_of_gt ha) * G_beta :=
      qmul_le_mul_of_nonneg_left haG (qdiv_nonneg hbg0 ha)
    rw [<- h2] at h3
    exact qle_trans hGm h3
  have hgen : forall bp : QRat, absQ bp <= qdiv b_g a (qne_of_gt ha) ->
      d_0 - qdiv (b_g * c_g) a (qne_of_gt ha) <= F_m + F_beta * bp := by
    intro bp hbp
    have hprod_abs : absQ (F_beta * bp) <= qdiv (b_g * c_g) a (qne_of_gt ha) := by
      rw [absQ_mul]
      have hm1 : absQ F_beta * absQ bp <= c_g * qdiv b_g a (qne_of_gt ha) := by
        apply qle_trans (qmul_le_mul_of_nonneg_right hFb (absQ_nonneg bp))
        exact qmul_le_mul_of_nonneg_left hbp hcg0
      have eqd : c_g * qdiv b_g a (qne_of_gt ha) = qdiv (b_g * c_g) a (qne_of_gt ha) := by
        rw [eq_qdiv_iff _ _ _ (qne_of_gt ha)]
        have : c_g * qdiv b_g a (qne_of_gt ha) * a = (qdiv b_g a (qne_of_gt ha) * a) * c_g := by qring
        rw [this, qdiv_mul_cancel, qmul_comm]
      rw [<- eqd]; exact hm1
    have hlow := (absQ_le_iff.mp hprod_abs).1
    exact qadd_le_add hdF hlow
  refine And.intro hFm_pos (And.intro hbp_bd (And.intro hgen (And.intro hmu ?_)))
  have hspec := hgen (-(qdiv G_m G_beta hGb_ne)) hbp_bd
  have eqs : F_m + F_beta * (-(qdiv G_m G_beta hGb_ne))
           = F_m - qdiv (F_beta * G_m) G_beta hGb_ne := by
    rw [qmul_neg, <- qsub_eq_add_neg]
    unfold qdiv
    rw [qmul_assoc]
  rw [eqs] at hspec
  exact hspec

/-- Full nonlinear section monotonicity, opposite signs of `F(beta(m), m)` at `m_0 - r`
    and `m_0 + r`, root uniqueness, and root-tube localization `|m_star - m_0| <= R_tube < r`
    (`majorana_single_mass_shooting.md` Section 3, lines 52-60). -/
theorem two_knob_section_root_bracketing
    (F : QRat -> QRat -> QRat) (beta_sec : QRat -> QRat)
    (beta_0 m_0 r s a b_g d_0 c_g E_kappa E_F : QRat)
    (ha : 0 < a) (hcg : 0 <= c_g) (hr : 0 < r) (hs : 0 < s)
    (hCenterF : absQ (F beta_0 m_0) <= E_F)
    (hF_m : forall b m1 m2 : QRat, absQ (b - beta_0) <= s ->
      m_0 - r <= m1 -> m1 <= m2 -> m2 <= m_0 + r ->
      d_0 * (m2 - m1) <= F b m2 - F b m1)
    (hF_beta : forall m b1 b2 : QRat, absQ (m - m_0) <= r ->
      absQ (b1 - beta_0) <= s -> absQ (b2 - beta_0) <= s ->
      absQ (F b2 m - F b1 m) <= c_g * absQ (b2 - b1))
    (hSecIn : forall m : QRat, absQ (m - m_0) <= r -> absQ (beta_sec m - beta_0) <= s)
    (hSecCenter : absQ (beta_sec m_0 - beta_0) <= qdiv E_kappa a (qne_of_gt ha))
    (hSecLip : forall m1 m2 : QRat, absQ (m1 - m_0) <= r -> absQ (m2 - m_0) <= r ->
      absQ (beta_sec m2 - beta_sec m1) <= qdiv b_g a (qne_of_gt ha) * absQ (m2 - m1))
    (hmu : 0 < d_0 - qdiv (b_g * c_g) a (qne_of_gt ha))
    (hMarginF : E_F + qdiv (c_g * E_kappa) a (qne_of_gt ha)
                < (d_0 - qdiv (b_g * c_g) a (qne_of_gt ha)) * r) :
    let mu := d_0 - qdiv (b_g * c_g) a (qne_of_gt ha)
    let R_tube := qdiv (E_F + qdiv (c_g * E_kappa) a (qne_of_gt ha)) mu (qne_of_gt hmu)
    (forall m1 m2 : QRat,
      m_0 - r <= m1 -> m1 <= m2 -> m2 <= m_0 + r ->
      mu * (m2 - m1) <= F (beta_sec m2) m2 - F (beta_sec m1) m1)
    /\ (F (beta_sec (m_0 - r)) (m_0 - r) < 0 /\ 0 < F (beta_sec (m_0 + r)) (m_0 + r))
    /\ R_tube < r
    /\ (forall m1 m2 : QRat, absQ (m1 - m_0) <= r -> absQ (m2 - m_0) <= r ->
        F (beta_sec m1) m1 = 0 -> F (beta_sec m2) m2 = 0 -> m1 = m2)
    /\ (forall m_star : QRat, absQ (m_star - m_0) <= r ->
        F (beta_sec m_star) m_star = 0 -> absQ (m_star - m_0) <= R_tube)
    /\ (forall m : QRat, absQ (m - m_0) <= r -> R_tube < absQ (m - m_0) ->
        Ne (F (beta_sec m) m) 0) := by
  dsimp only
  let mu := d_0 - qdiv (b_g * c_g) a (qne_of_gt ha)
  let R_tube := qdiv (E_F + qdiv (c_g * E_kappa) a (qne_of_gt ha)) mu (qne_of_gt hmu)
  have hb0_in : absQ (beta_0 - beta_0) <= s := by
    rw [qsub_self, absQ_of_nonneg (qle_refl 0)]; exact qle_of_lt hs
  have hm0_in : absQ (m_0 - m_0) <= r := by
    rw [qsub_self, absQ_of_nonneg (qle_refl 0)]; exact qle_of_lt hr
  have hin_of_interval : forall m : QRat, m_0 - r <= m -> m <= m_0 + r -> absQ (m - m_0) <= r := by
    intro m hlo hhi
    rw [absQ_le_iff]
    constructor
    . have := qadd_le_add_right hlo (-m_0)
      have el : (m_0 - r) + (-m_0) = -r := by
        rw [qsub_eq_add_neg, qadd_comm m_0 (-r), qadd_assoc, qadd_neg_cancel, qadd_zero]
      rw [el, <- qsub_eq_add_neg] at this; exact this
    . have := qadd_le_add_right hhi (-m_0)
      have er : (m_0 + r) + (-m_0) = r := by
        rw [qadd_comm m_0 r, qadd_assoc, qadd_neg_cancel, qadd_zero]
      rw [er, <- qsub_eq_add_neg] at this; exact this
  have hmono : forall m1 m2 : QRat, m_0 - r <= m1 -> m1 <= m2 -> m2 <= m_0 + r ->
      mu * (m2 - m1) <= F (beta_sec m2) m2 - F (beta_sec m1) m1 := by
    intro m1 m2 hm1 h12 hm2
    have hm1_in := hin_of_interval m1 hm1 (qle_trans h12 hm2)
    have hm2_in := hin_of_interval m2 (qle_trans hm1 h12) hm2
    have hsplit : F (beta_sec m2) m2 - F (beta_sec m1) m1
                = (F (beta_sec m2) m2 - F (beta_sec m2) m1)
                  + (F (beta_sec m2) m1 - F (beta_sec m1) m1) :=
      (qsub_add_sub_cancel (F (beta_sec m2) m2) (F (beta_sec m2) m1) (F (beta_sec m1) m1)).symm
    have hterm1 : d_0 * (m2 - m1) <= F (beta_sec m2) m2 - F (beta_sec m2) m1 :=
      hF_m (beta_sec m2) m1 m2 (hSecIn m2 hm2_in) hm1 h12 hm2
    have hdm_nn : 0 <= m2 - m1 := (qsub_nonneg_iff m2 m1).mpr h12
    have hterm2_abs : absQ (F (beta_sec m2) m1 - F (beta_sec m1) m1)
                    <= qdiv (b_g * c_g) a (qne_of_gt ha) * (m2 - m1) := by
      have hb_diff := hF_beta m1 (beta_sec m1) (beta_sec m2) hm1_in (hSecIn m1 hm1_in) (hSecIn m2 hm2_in)
      have hsec_diff := hSecLip m1 m2 hm1_in hm2_in
      rw [absQ_of_nonneg hdm_nn] at hsec_diff
      have hc := qle_trans hb_diff (qmul_le_mul_of_nonneg_left hsec_diff hcg)
      have eqc : c_g * (qdiv b_g a (qne_of_gt ha) * (m2 - m1))
               = qdiv (b_g * c_g) a (qne_of_gt ha) * (m2 - m1) := by
        unfold qdiv; qring
      rw [eqc] at hc; exact hc
    have hterm2 := (absQ_le_iff.mp hterm2_abs).1
    rw [hsplit]
    have hsum := qadd_le_add hterm1 hterm2
    have eqmu : d_0 * (m2 - m1) + (-(qdiv (b_g * c_g) a (qne_of_gt ha) * (m2 - m1)))
              = mu * (m2 - m1) := by
      dsimp only [mu]
      rw [<- qsub_eq_add_neg (d_0 * (m2 - m1)), <- qsub_mul]
    rw [eqmu] at hsum; exact hsum
  have hFm0_abs : absQ (F (beta_sec m_0) m_0) <= E_F + qdiv (c_g * E_kappa) a (qne_of_gt ha) := by
    have heq : F (beta_sec m_0) m_0 = F beta_0 m_0 + (F (beta_sec m_0) m_0 - F beta_0 m_0) := by
      rw [qadd_comm, qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
    rw [heq]
    apply qle_trans (absQ_triangle _ _)
    refine qadd_le_add hCenterF ?_
    have hb := hF_beta m_0 beta_0 (beta_sec m_0) hm0_in hb0_in (hSecIn m_0 hm0_in)
    have hc := qle_trans hb (qmul_le_mul_of_nonneg_left hSecCenter hcg)
    have eqc : c_g * qdiv E_kappa a (qne_of_gt ha) = qdiv (c_g * E_kappa) a (qne_of_gt ha) := by
      unfold qdiv; rw [<- qmul_assoc]
    rw [eqc] at hc; exact hc
  have ed_m_lo : m_0 - (m_0 - r) = r := by
    induction m_0 using Quot.ind; induction r using Quot.ind
    apply Quot.sound; unfold rawAdd rawNeg rawRel; dsimp only; int_ring
  have ed_m_hi : (m_0 + r) - m_0 = r := qadd_sub_cancel_left m_0 r
  have hm0_lo : m_0 - r <= m_0 := by
    rw [<- qsub_nonneg_iff, ed_m_lo]; exact qle_of_lt hr
  have hm0_hi : m_0 <= m_0 + r := by
    rw [<- qsub_nonneg_iff, ed_m_hi]; exact qle_of_lt hr
  have hFm0_pair := absQ_le_iff.mp hFm0_abs
  have hsigns : F (beta_sec (m_0 - r)) (m_0 - r) < 0 /\ 0 < F (beta_sec (m_0 + r)) (m_0 + r) := by
    constructor
    . have hstep := hmono (m_0 - r) m_0 (qle_refl _) hm0_lo hm0_hi
      rw [ed_m_lo] at hstep
      have hle : F (beta_sec (m_0 - r)) (m_0 - r) + mu * r <= F (beta_sec m_0) m_0 := by
        have := qadd_le_add_right hstep (F (beta_sec (m_0 - r)) (m_0 - r))
        have er : (F (beta_sec m_0) m_0 - F (beta_sec (m_0 - r)) (m_0 - r)) + F (beta_sec (m_0 - r)) (m_0 - r)
                = F (beta_sec m_0) m_0 := by
          rw [qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
        rw [er, qadd_comm] at this; exact this
      have hlt : F (beta_sec (m_0 - r)) (m_0 - r) + mu * r < mu * r :=
        qlt_of_le_of_lt (qle_trans hle hFm0_pair.2) hMarginF
      have hsub := qadd_lt_add_of_lt_of_le hlt (qle_refl (-(mu * r)))
      rw [qadd_assoc, qadd_neg_cancel, qadd_zero] at hsub
      exact hsub
    . have hstep := hmono m_0 (m_0 + r) hm0_lo hm0_hi (qle_refl _)
      rw [ed_m_hi] at hstep
      have hge : F (beta_sec m_0) m_0 + mu * r <= F (beta_sec (m_0 + r)) (m_0 + r) := by
        have := qadd_le_add_right hstep (F (beta_sec m_0) m_0)
        have er : (F (beta_sec (m_0 + r)) (m_0 + r) - F (beta_sec m_0) m_0) + F (beta_sec m_0) m_0
                = F (beta_sec (m_0 + r)) (m_0 + r) := by
          rw [qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
        rw [er, qadd_comm] at this; exact this
      have hgt : 0 < F (beta_sec m_0) m_0 + mu * r := by
        have h1 := qadd_le_add_right hFm0_pair.1 (mu * r)
        have hpos : 0 < mu * r - (E_F + qdiv (c_g * E_kappa) a (qne_of_gt ha)) :=
          (qsub_pos_iff _ _).mpr hMarginF
        have e : -(E_F + qdiv (c_g * E_kappa) a (qne_of_gt ha)) + mu * r
               = mu * r - (E_F + qdiv (c_g * E_kappa) a (qne_of_gt ha)) := by
          rw [qadd_comm, <- qsub_eq_add_neg]
        rw [<- e] at hpos
        exact qlt_of_lt_of_le hpos h1
      exact qlt_of_lt_of_le hgt hge
  have hR_lt_r : R_tube < r := by
    unfold R_tube
    rw [qdiv_lt_iff hmu, qmul_comm r mu]
    exact hMarginF
  have huniq : forall m1 m2 : QRat, absQ (m1 - m_0) <= r -> absQ (m2 - m_0) <= r ->
      F (beta_sec m1) m1 = 0 -> F (beta_sec m2) m2 = 0 -> m1 = m2 := by
    intro m1 m2 hm1 hm2 hz1 hz2
    have b1 := abs_sub_le_bounds hm1
    have b2 := abs_sub_le_bounds hm2
    have habs := monotone_abs_lower (g := fun m => F (beta_sec m) m) hmono m1 m2 b1.1 b1.2 b2.1 b2.2
    dsimp only at habs
    rw [hz1, hz2, qsub_self, absQ_of_nonneg (qle_refl 0)] at habs
    have h0 : absQ (m2 - m1) <= 0 := by
      have hm := qmul_le_mul_of_nonneg_left habs (qle_of_lt (qinv_pos hmu))
      rw [<- qmul_assoc, qinv_qmul_cancel _ (qne_of_gt hmu), qone_mul, qmul_zero] at hm
      exact hm
    exact ((qsub_eq_zero_iff m2 m1).mp ((absQ_eq_zero_iff _).mp (qle_antisymm h0 (absQ_nonneg _)))).symm
  have htube : forall m_star : QRat, absQ (m_star - m_0) <= r ->
      F (beta_sec m_star) m_star = 0 -> absQ (m_star - m_0) <= R_tube := by
    intro m_star hm_star hzero
    unfold R_tube
    rw [le_qdiv_iff hmu, qmul_comm _ mu]
    have bstar := abs_sub_le_bounds hm_star
    have habs := monotone_abs_lower (g := fun m => F (beta_sec m) m) hmono
      m_0 m_star hm0_lo hm0_hi bstar.1 bstar.2
    dsimp only at habs
    rw [hzero] at habs
    have hz : absQ (0 - F (beta_sec m_0) m_0) = absQ (F (beta_sec m_0) m_0) := by
      rw [absQ_sub_comm, qsub_eq_add_neg, qneg_zero, qadd_zero]
    rw [hz] at habs
    exact qle_trans habs hFm0_abs
  refine And.intro hmono (And.intro hsigns (And.intro hR_lt_r (And.intro huniq (And.intro htube ?_))))
  intro m hm hout hzero
  have hle := htube m hm hzero
  exact qlt_irrefl R_tube (qlt_of_lt_of_le hout hle)

/-- Kernel-checked logic-control fixture (companion `PR #268` at `91029a50`,
    `verify_majorana_single_mass_shooting.py` lines 14-69):
    `G(x, m) = x + m/4 - 1/16`, `F(x, m) = m + x/3 + 1/20`, `T(x, m) = 2 + m/5 - x/7`,
    confirming `mu = 11/12`, exact root `(x_star, m_star) = (9/110, -17/220)` attaining
    `|m_star| = R_tube = 17/220 < 1/8` with `A = 1362/1381 != 1`, and exhibiting the
    false-root trap when dropping `-F_beta * G_m / G_beta` on `F_contra = m + 4*x + 1/20`. -/
theorem two_knob_shooting_sharp_fixture :
    let a : QRat := 1
    let b_g := mkQ 1 4 (by decide)
    let d_0 : QRat := 1
    let c_g := mkQ 1 3 (by decide)
    let E_kappa := mkQ 1 16 (by decide)
    let E_F := mkQ 1 20 (by decide)
    let r := mkQ 1 8 (by decide)
    let s := mkQ 1 6 (by decide)
    let ha : 0 < a := by qnum
    let mu := d_0 - qdiv (b_g * c_g) a (qne_of_gt ha)
    let hmu : 0 < mu := by
      dsimp only [mu, d_0, b_g, c_g, a]
      rw [qsub_pos_iff, qdiv_lt_iff ha]
      qnum
    let R_tube := qdiv (E_F + qdiv (c_g * E_kappa) a (qne_of_gt ha)) mu (qne_of_gt hmu)
    let m_star := mkQ (-17) 220 (by decide)
    let x_star := mkQ 9 110 (by decide)
    let G_star := x_star + m_star * mkQ 1 4 (by decide) - E_kappa
    let F_star := m_star + x_star * mkQ 1 3 (by decide) + E_F
    let T_star := (2 : QRat) + m_star * mkQ 1 5 (by decide) - x_star * mkQ 1 7 (by decide)
    let hT_star : Ne T_star 0 := by qnum
    let A_star := wardMixingA T_star hT_star
    mu = mkQ 11 12 (by decide)
    /\ E_kappa + b_g * r < a * s
    /\ R_tube = mkQ 17 220 (by decide)
    /\ absQ m_star = R_tube
    /\ R_tube < r
    /\ G_star = 0
    /\ F_star = 0
    /\ (1 : QRat) < T_star
    /\ A_star = mkQ 1362 1381 (by decide)
    /\ Ne A_star 1
    /\ (forall m : QRat,
        let x_sec := E_kappa - m * mkQ 1 4 (by decide)
        m + (4 : QRat) * x_sec + E_F = mkQ 3 10 (by decide)) := by
  dsimp only
  have hdiv1 : qdiv (mkQ 1 4 (by decide) * mkQ 1 3 (by decide)) 1
      (qne_of_gt (by qnum : 0 < (1 : QRat))) = mkQ 1 12 (by decide) := by
    rw [qdiv_eq_iff]; qnum
  have hmu_val : (1 : QRat) - qdiv (mkQ 1 4 (by decide) * mkQ 1 3 (by decide)) 1
      (qne_of_gt (by qnum : 0 < (1 : QRat))) = mkQ 11 12 (by decide) := by
    rw [hdiv1]; qnum
  have hmu_ne : Ne ((1 : QRat) - qdiv (mkQ 1 4 (by decide) * mkQ 1 3 (by decide)) 1
      (qne_of_gt (by qnum : 0 < (1 : QRat)))) 0 := by
    rw [hmu_val]; qnum
  have hR_val :
      qdiv (mkQ 1 20 (by decide) + qdiv (mkQ 1 3 (by decide) * mkQ 1 16 (by decide)) 1
              (qne_of_gt (by qnum : 0 < (1 : QRat))))
           ((1 : QRat) - qdiv (mkQ 1 4 (by decide) * mkQ 1 3 (by decide)) 1
              (qne_of_gt (by qnum : 0 < (1 : QRat))))
           hmu_ne = mkQ 17 220 (by decide) := by
    rw [qdiv_eq_iff _ _ _ hmu_ne]
    rw [hmu_val]
    have hinner : qdiv (mkQ 1 3 (by decide) * mkQ 1 16 (by decide)) 1
        (qne_of_gt (by qnum : 0 < (1 : QRat))) = mkQ 1 48 (by decide) := by
      rw [qdiv_eq_iff]; qnum
    rw [hinner]; qnum
  have habs_m : absQ (mkQ (-17) 220 (by decide)) = mkQ 17 220 (by decide) := by
    unfold absQ
    have hn : Not (0 <= mkQ (-17) 220 (by decide)) := by qnum
    rw [if_neg hn]; qnum
  have hA_val : wardMixingA
      ((2 : QRat) + mkQ (-17) 220 (by decide) * mkQ 1 5 (by decide) - mkQ 9 110 (by decide) * mkQ 1 7 (by decide))
      (by qnum) = mkQ 1362 1381 (by decide) := by
    unfold wardMixingA
    suffices h2T : qdiv 2
        ((2 : QRat) + mkQ (-17) 220 (by decide) * mkQ 1 5 (by decide) - mkQ 9 110 (by decide) * mkQ 1 7 (by decide))
        (by qnum) = mkQ 1400 1381 (by decide) by
      rw [h2T]; qnum
    rw [qdiv_eq_iff]; qnum
  refine And.intro hmu_val
    (And.intro (by qnum)
      (And.intro hR_val
        (And.intro (by rw [habs_m, hR_val])
          (And.intro (by rw [hR_val]; qnum)
            (And.intro (by qnum)
              (And.intro (by qnum)
                (And.intro (by qnum)
                  (And.intro hA_val
                    (And.intro (by rw [hA_val]; qnum) ?_)))))))))
  intro m
  apply (qsub_eq_zero_iff _ _).mp
  have h4q : mkQ 1 4 (by decide) * (4 : QRat) = 1 := by qnum
  have hconst : (4 : QRat) * mkQ 1 16 (by decide) + mkQ 1 20 (by decide) = mkQ 3 10 (by decide) := by qnum
  have e : (m + (4 : QRat) * (mkQ 1 16 (by decide) - m * mkQ 1 4 (by decide)) + mkQ 1 20 (by decide))
           - mkQ 3 10 (by decide)
         = (m - m * (mkQ 1 4 (by decide) * (4 : QRat)))
           + ((4 : QRat) * mkQ 1 16 (by decide) + mkQ 1 20 (by decide) - mkQ 3 10 (by decide)) := by
    qring
  rw [e, h4q, qmul_one, qsub_self, hconst, qsub_self, qadd_zero]

/-! ## Section 3: Three-Knob `(b_s, z_s, mu_s)` Backward Shooting & Banach Contraction -/

def sumLt : Nat -> (Nat -> QRat) -> QRat
  | 0, _ => 0
  | s + 1, f => sumLt s f + f s

def sumWindow (s : Nat) : Nat -> (Nat -> QRat) -> QRat
  | 0, _ => 0
  | k + 1, f => sumWindow s k f + f (s + k)

def prodAInv (a : Nat -> QRat) (ha : forall u : Nat, Ne (a u) 0) (j : Nat) : Nat -> QRat
  | 0 => 1
  | s + 1 => if j <= s then prodAInv a ha j s * qinv (a s) (ha s) else 1

private theorem prodAInv_self (a : Nat -> QRat) (ha : forall u : Nat, Ne (a u) 0) (s : Nat) :
    prodAInv a ha s s = 1 := by
  cases s with
  | zero => rfl
  | succ s =>
    simp only [prodAInv]
    have hle : Not (s + 1 <= s) := by omega
    rw [if_neg hle]

private theorem prodAInv_mul_step (a : Nat -> QRat) (ha : forall u : Nat, Ne (a u) 0)
    {j s : Nat} (hjs : j <= s) :
    a s * prodAInv a ha j (s + 1) = prodAInv a ha j s := by
  simp only [prodAInv, if_pos hjs]
  have e : a s * (prodAInv a ha j s * qinv (a s) (ha s))
         = prodAInv a ha j s * (a s * qinv (a s) (ha s)) := by qring
  rw [e, qmul_qinv_cancel, qmul_one]

private theorem sumLt_smul (s : Nat) (c : QRat) (f : Nat -> QRat) :
    c * sumLt s f = sumLt s (fun j => c * f j) := by
  induction s with
  | zero => simp only [sumLt]; exact qmul_zero c
  | succ s ih =>
    simp only [sumLt]
    rw [qmul_add, ih]

private theorem sumLt_congr (s : Nat) (f g : Nat -> QRat) (h : forall j : Nat, j < s -> f j = g j) :
    sumLt s f = sumLt s g := by
  induction s with
  | zero => rfl
  | succ s ih =>
    simp only [sumLt]
    rw [ih (fun j hj => h j (by omega)), h s (by omega)]

private theorem sumLt_sub (s : Nat) (f g : Nat -> QRat) :
    sumLt s f - sumLt s g = sumLt s (fun j => f j - g j) := by
  induction s with
  | zero => simp only [sumLt]; exact qsub_self 0
  | succ s ih =>
    simp only [sumLt]
    have e : (sumLt s f + f s) - (sumLt s g + g s) = (sumLt s f - sumLt s g) + (f s - g s) := by
      apply (qsub_eq_zero_iff _ _).mp
      have h : ((sumLt s f + f s) - (sumLt s g + g s)) - ((sumLt s f - sumLt s g) + (f s - g s))
             = (sumLt s f - sumLt s f) + (sumLt s g - sumLt s g) + (f s - f s) + (g s - g s) := by qring
      rw [h, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
    rw [e, ih]

private theorem absQ_sumLt_le (s : Nat) (f : Nat -> QRat) :
    absQ (sumLt s f) <= sumLt s (fun j => absQ (f j)) := by
  induction s with
  | zero => simp only [sumLt]; rw [absQ_of_nonneg (qle_refl 0)]; exact qle_refl 0
  | succ s ih =>
    simp only [sumLt]
    exact qle_trans (absQ_triangle _ _) (qadd_le_add ih (qle_refl _))

private theorem sumLt_mono (s : Nat) (f g : Nat -> QRat)
    (h : forall j : Nat, j < s -> f j <= g j) :
    sumLt s f <= sumLt s g := by
  induction s with
  | zero => exact qle_refl 0
  | succ s ih =>
    simp only [sumLt]
    exact qadd_le_add (ih (fun j hj => h j (by omega))) (h s (by omega))

private theorem sumLt_zero (s : Nat) : sumLt s (fun _ => 0) = 0 := by
  induction s with
  | zero => rfl
  | succ s ih => simp only [sumLt]; rw [ih, qadd_zero]

private theorem sumLt_nonneg (s : Nat) (f : Nat -> QRat)
    (h : forall j : Nat, j < s -> 0 <= f j) :
    0 <= sumLt s f := by
  rw [<- sumLt_zero s]
  exact sumLt_mono s (fun _ => 0) f h

structure ThreeKnobTraj where
  b : Nat -> QRat
  z : Nat -> QRat
  mu : Nat -> QRat

/-- Coupled three-knob fixed-point shooting map Eq. (1)
    (`su2_same_history_three_knob.md` Section 2, lines 33-38). -/
def shootOut
    (b_bar z_bar mu_bar a : Nat -> QRat)
    (ha : forall u : Nat, Ne (a u) 0)
    (e_b e_z e_mu : QRat)
    (Delta Xi Gamma : Nat -> QRat) : ThreeKnobTraj where
  b := fun s => b_bar s + e_b + sumLt s Delta
  z := fun s => z_bar s + e_z + sumLt s Xi
  mu := fun s => mu_bar s + prodAInv a ha 0 s * e_mu
                 - sumLt s (fun j => prodAInv a ha j s * Gamma j)

private theorem qsub_self_cancel_right (a b : QRat) : (a + b) - b = a := by
  rw [qadd_comm a b, qadd_sub_cancel_left]

private theorem step_bz_rearrange (A U e S d : QRat) :
    A + U + e + S = (A + e + (S + d)) + U - d := by
  have p : (A + e + (S + d)) + U = (A + U + e + S) + d := by qring
  rw [p, qsub_self_cancel_right]

private theorem step_mu_rearrange (M E S c G : QRat) :
    M + c + E - S = (M + E - (S + G)) + c + G := by
  have p : (M + E - (S + G)) + c + G = ((M + c + E - S) + G) - G := by qring
  rw [p, qsub_self_cancel_right]

private theorem tel_step_rearrange (b0 b1 u v d : QRat) (h : b0 = b1 + u + v - d) :
    b1 - b0 = -u - v + d := by
  rw [h]
  apply (qsub_eq_zero_iff _ _).mp
  have e : (b1 - (b1 + u + v - d)) - (-u - v + d)
         = (b1 - b1) + (u - u) + (v - v) + (d - d) := by qring
  rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]

private theorem tel_sum_rearrange (Ug Uf D ug uf d : QRat) :
    (-Ug - Uf + D) + (-ug - uf + d) = -(Ug + ug) - (Uf + uf) + (D + d) := by
  qring

/-- Exact equivalence (`<->`) between fixed points of the finite-depth three-knob
    shooting map Eq. (1) and the original backward single-step RG recursions plus
    `s = 0` reference displacements (`su2_same_history_three_knob.md` lines 23-38, 51;
    `OpenAI-QCD-20261104/proof/YM/VStages/MirrorW.lean:56-87`;
    `OpenAI-chiral-20261115/SU5ExactJointSolution.lean:15-34`). -/
theorem three_knob_fixed_point_iff_rec
    (N : Nat)
    (b_bar z_bar mu_bar u_g u_f omega a c : Nat -> QRat)
    (ha : forall u : Nat, Ne (a u) 0)
    (e_b e_z e_mu : QRat)
    (Delta Xi Gamma : Nat -> QRat)
    (x : ThreeKnobTraj)
    (hCenterB : forall s : Nat, s < N -> b_bar s = b_bar (s + 1) + u_g s + u_f s)
    (hCenterZ : forall s : Nat, s < N -> z_bar s = z_bar (s + 1) + omega s)
    (hCenterMu : forall s : Nat, s < N -> mu_bar s = a s * mu_bar (s + 1) + c s) :
    let out := shootOut b_bar z_bar mu_bar a ha e_b e_z e_mu Delta Xi Gamma
    (forall s : Nat, s <= N -> x.b s = out.b s /\ x.z s = out.z s /\ x.mu s = out.mu s)
    <->
    ((x.b 0 - b_bar 0 = e_b /\ x.z 0 - z_bar 0 = e_z /\ x.mu 0 - mu_bar 0 = e_mu)
      /\ (forall s : Nat, s < N ->
            x.b s = x.b (s + 1) + u_g s + u_f s - Delta s
            /\ x.z s = x.z (s + 1) + omega s - Xi s
            /\ x.mu s = a s * x.mu (s + 1) + c s + Gamma s)) := by
  dsimp only
  let out := shootOut b_bar z_bar mu_bar a ha e_b e_z e_mu Delta Xi Gamma
  constructor
  . intro hfix
    have h0 := hfix 0 (Nat.zero_le N)
    have hinit : x.b 0 - b_bar 0 = e_b /\ x.z 0 - z_bar 0 = e_z /\ x.mu 0 - mu_bar 0 = e_mu := by
      rw [h0.1, h0.2.1, h0.2.2]
      dsimp only [out, shootOut, sumLt, prodAInv]
      refine And.intro ?_ (And.intro ?_ ?_)
      . rw [qadd_zero, qadd_sub_cancel_left]
      . rw [qadd_zero, qadd_sub_cancel_left]
      . rw [qone_mul, qsub_eq_add_neg _ 0, qneg_zero, qadd_zero, qadd_sub_cancel_left]
    refine And.intro hinit ?_
    intro s hs
    have hs0 := hfix s (Nat.le_of_lt hs)
    have hs1 := hfix (s + 1) hs
    rw [hs0.1, hs1.1, hs0.2.1, hs1.2.1, hs0.2.2, hs1.2.2]
    dsimp only [out, shootOut]
    refine And.intro ?_ (And.intro ?_ ?_)
    . simp only [sumLt]
      rw [hCenterB s hs, qadd_assoc (b_bar (s + 1)) (u_g s) (u_f s),
          step_bz_rearrange (b_bar (s + 1)) (u_g s + u_f s) e_b (sumLt s Delta) (Delta s),
          <- qadd_assoc (b_bar (s + 1) + e_b + (sumLt s Delta + Delta s)) (u_g s) (u_f s)]
    . simp only [sumLt]
      rw [hCenterZ s hs,
          step_bz_rearrange (z_bar (s + 1)) (omega s) e_z (sumLt s Xi) (Xi s)]
    . have ha0 : a s * (prodAInv a ha 0 (s + 1) * e_mu) = prodAInv a ha 0 s * e_mu := by
        rw [<- qmul_assoc, prodAInv_mul_step a ha (Nat.zero_le s)]
      have hsum_step :
          a s * sumLt (s + 1) (fun j => prodAInv a ha j (s + 1) * Gamma j)
            = sumLt s (fun j => prodAInv a ha j s * Gamma j) + Gamma s := by
        simp only [sumLt]
        rw [qmul_add, sumLt_smul]
        have hcong : sumLt s (fun j => a s * (prodAInv a ha j (s + 1) * Gamma j))
                   = sumLt s (fun j => prodAInv a ha j s * Gamma j) := by
          apply sumLt_congr
          intro j hj
          rw [<- qmul_assoc, prodAInv_mul_step a ha (Nat.le_of_lt hj)]
        have htop : a s * (prodAInv a ha s (s + 1) * Gamma s) = Gamma s := by
          rw [<- qmul_assoc, prodAInv_mul_step a ha (Nat.le_refl s), prodAInv_self, qone_mul]
        rw [hcong, htop]
      have hmul_mu :
          a s * (mu_bar (s + 1) + prodAInv a ha 0 (s + 1) * e_mu
                 - sumLt (s + 1) (fun j => prodAInv a ha j (s + 1) * Gamma j))
            = a s * mu_bar (s + 1) + prodAInv a ha 0 s * e_mu
              - (sumLt s (fun j => prodAInv a ha j s * Gamma j) + Gamma s) := by
        rw [qmul_sub, qmul_add, ha0, hsum_step]
      rw [hmul_mu, hCenterMu s hs]
      exact step_mu_rearrange (a s * mu_bar (s + 1)) (prodAInv a ha 0 s * e_mu)
        (sumLt s (fun j => prodAInv a ha j s * Gamma j)) (c s) (Gamma s)
  . intro hpair
    have hb0 := hpair.1.1
    have hz0 := hpair.1.2.1
    have hmu0 := hpair.1.2.2
    have hrec := hpair.2
    intro s hsN
    induction s with
    | zero =>
      dsimp only [out, shootOut, sumLt, prodAInv]
      rw [qadd_zero, qadd_zero, qone_mul, qsub_eq_add_neg _ 0, qneg_zero, qadd_zero]
      refine And.intro ?_ (And.intro ?_ ?_)
      . rw [<- hb0, qadd_comm, qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
      . rw [<- hz0, qadd_comm, qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
      . rw [<- hmu0, qadd_comm, qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
    | succ s ih =>
      have hs_lt : s < N := hsN
      have hprev := ih (Nat.le_of_lt hs_lt)
      have hstep := hrec s hs_lt
      dsimp only [out, shootOut] at hprev
      dsimp only [out, shootOut]
      refine And.intro ?_ (And.intro ?_ ?_)
      . have hb_step := hstep.1
        rw [hprev.1, hCenterB s hs_lt] at hb_step
        simp only [sumLt]
        have hrhs : b_bar (s + 1) + u_g s + u_f s + e_b + sumLt s Delta
                  = (b_bar (s + 1) + e_b + (sumLt s Delta + Delta s)) + u_g s + u_f s - Delta s := by
          rw [qadd_assoc (b_bar (s + 1)) (u_g s) (u_f s),
              step_bz_rearrange (b_bar (s + 1)) (u_g s + u_f s) e_b (sumLt s Delta) (Delta s),
              <- qadd_assoc (b_bar (s + 1) + e_b + (sumLt s Delta + Delta s)) (u_g s) (u_f s)]
        rw [hrhs] at hb_step
        have h1 := qadd_cancel_right (z := -(Delta s)) hb_step.symm
        exact qadd_cancel_right (qadd_cancel_right h1)
      . have hz_step := hstep.2.1
        rw [hprev.2.1, hCenterZ s hs_lt] at hz_step
        simp only [sumLt]
        have hrhs := step_bz_rearrange (z_bar (s + 1)) (omega s) e_z (sumLt s Xi) (Xi s)
        rw [hrhs] at hz_step
        have h1 := qadd_cancel_right (z := -(Xi s)) hz_step.symm
        exact qadd_cancel_right h1
      . have hmu_step := hstep.2.2
        rw [hprev.2.2, hCenterMu s hs_lt] at hmu_step
        have ha0 : a s * (prodAInv a ha 0 (s + 1) * e_mu) = prodAInv a ha 0 s * e_mu := by
          rw [<- qmul_assoc, prodAInv_mul_step a ha (Nat.zero_le s)]
        have hsum_step :
            a s * sumLt (s + 1) (fun j => prodAInv a ha j (s + 1) * Gamma j)
              = sumLt s (fun j => prodAInv a ha j s * Gamma j) + Gamma s := by
          simp only [sumLt]
          rw [qmul_add, sumLt_smul]
          have hcong : sumLt s (fun j => a s * (prodAInv a ha j (s + 1) * Gamma j))
                     = sumLt s (fun j => prodAInv a ha j s * Gamma j) := by
            apply sumLt_congr
            intro j hj
            rw [<- qmul_assoc, prodAInv_mul_step a ha (Nat.le_of_lt hj)]
          have htop : a s * (prodAInv a ha s (s + 1) * Gamma s) = Gamma s := by
            rw [<- qmul_assoc, prodAInv_mul_step a ha (Nat.le_refl s), prodAInv_self, qone_mul]
          rw [hcong, htop]
        have hrhs :
            a s * (mu_bar (s + 1) + prodAInv a ha 0 (s + 1) * e_mu
                   - sumLt (s + 1) (fun j => prodAInv a ha j (s + 1) * Gamma j)) + c s + Gamma s
              = a s * mu_bar (s + 1) + c s + prodAInv a ha 0 s * e_mu
                - sumLt s (fun j => prodAInv a ha j s * Gamma j) := by
          rw [qmul_sub, qmul_add, ha0, hsum_step]
          exact (step_mu_rearrange (a s * mu_bar (s + 1)) (prodAInv a ha 0 s * e_mu)
            (sumLt s (fun j => prodAInv a ha j s * Gamma j)) (c s) (Gamma s)).symm
        have hmul_eq :
            a s * x.mu (s + 1)
              = a s * (mu_bar (s + 1) + prodAInv a ha 0 (s + 1) * e_mu
                       - sumLt (s + 1) (fun j => prodAInv a ha j (s + 1) * Gamma j)) := by
          have h1 : (a s * x.mu (s + 1) + c s + Gamma s)
                  = (a s * (mu_bar (s + 1) + prodAInv a ha 0 (s + 1) * e_mu
                            - sumLt (s + 1) (fun j => prodAInv a ha j (s + 1) * Gamma j)) + c s + Gamma s) := by
            rw [hrhs, hmu_step]
          exact qadd_cancel_right (qadd_cancel_right h1)
        have hcancel := congrArg (fun t => qinv (a s) (ha s) * t) hmul_eq
        dsimp only at hcancel
        rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul,
            <- qmul_assoc, qinv_qmul_cancel, qone_mul] at hcancel
        exact hcancel

/-- Endpoint running telescope along the solved gauge row (`su2_same_history_three_knob.md`
    Section 3, line 57): `b_{s+k} - b_s = -sum u_g - sum u_f + sum Delta`. -/
theorem three_knob_running_telescope
    (N : Nat) (b u_g u_f Delta : Nat -> QRat)
    (hrec : forall j : Nat, j < N -> b j = b (j + 1) + u_g j + u_f j - Delta j)
    (s k : Nat) (hsk : s + k <= N) :
    b (s + k) - b s
      = -(sumWindow s k u_g) - sumWindow s k u_f + sumWindow s k Delta := by
  induction k with
  | zero =>
    simp only [Nat.add_zero, sumWindow, qsub_self, qneg_zero, qadd_zero]
  | succ k ih =>
    have hprev := ih (by omega)
    have hstep := hrec (s + k) (by omega)
    have hdiff : b (s + (k + 1)) - b (s + k) = -(u_g (s + k)) - u_f (s + k) + Delta (s + k) := by
      have h1 : s + (k + 1) = (s + k) + 1 := by omega
      rw [h1]
      exact tel_step_rearrange _ _ _ _ _ hstep
    have htel : b (s + (k + 1)) - b s = (b (s + k) - b s) + (b (s + (k + 1)) - b (s + k)) := by
      rw [qadd_comm (b (s + k) - b s), qsub_add_sub_cancel]
    rw [htel, hprev, hdiff]
    simp only [sumWindow]
    exact tel_sum_rearrange _ _ _ _ _ _

/-- Geometric weight summation bound for the expanding relevant mass coordinate
    (`su2_same_history_three_knob.md` Section 2, lines 26, 49):
    if `a_u >= a_* > 1` for all `u < s`, then `0 < A_{0:s}^{-1} <= 1`,
    `sum_{j < s} A_{j:s}^{-1} <= 1 / (a_* - 1)`, and with constant radius `R > 0`
    and `0 <= d_mu j <= D`, `R^{-1} sum_{j < s} A_{j:s}^{-1} d_mu j <= D / (R * (a_* - 1))`. -/
theorem relevant_mass_geom_weight_bound
    (a d_mu : Nat -> QRat) (ha : forall u : Nat, Ne (a u) 0)
    (a_star R D : QRat) (s : Nat)
    (ha_star : 1 < a_star)
    (ha_lower : forall u : Nat, u < s -> a_star <= a u)
    (hR : 0 < R) (hD : 0 <= D)
    (hd_mu : forall j : Nat, j < s -> 0 <= d_mu j /\ d_mu j <= D) :
    let hsub_pos : 0 < a_star - 1 := (qsub_pos_iff a_star 1).mpr ha_star
    let hRsub_pos : 0 < R * (a_star - 1) := qmul_pos hR hsub_pos
    0 < prodAInv a ha 0 s
    /\ prodAInv a ha 0 s <= 1
    /\ sumLt s (fun j => prodAInv a ha j s) <= qdiv 1 (a_star - 1) (qne_of_gt hsub_pos)
    /\ qdiv (sumLt s (fun j => prodAInv a ha j s * d_mu j)) R (qne_of_gt hR)
       <= qdiv D (R * (a_star - 1)) (qne_of_gt hRsub_pos) := by
  dsimp only
  have h1_pos : 0 < (1 : QRat) := by qnum
  have ha_star_pos : 0 < a_star := qlt_trans h1_pos ha_star
  have hsub_pos : 0 < a_star - 1 := (qsub_pos_iff a_star 1).mpr ha_star
  have hRsub_pos : 0 < R * (a_star - 1) := qmul_pos hR hsub_pos
  have hprod_pos : forall j k : Nat, (forall u : Nat, u < k -> a_star <= a u) ->
      0 < prodAInv a ha j k /\ prodAInv a ha j k <= 1 := by
    intro j k hk
    induction k with
    | zero =>
      simp only [prodAInv]
      exact And.intro h1_pos (qle_refl 1)
    | succ k ihk =>
      simp only [prodAInv]
      by_cases hjk : j <= k
      . rw [if_pos hjk]
        have hprev := ihk (fun u hu => hk u (by omega))
        have hak_ge : a_star <= a k := hk k (by omega)
        have hak_pos : 0 < a k := qlt_of_lt_of_le ha_star_pos hak_ge
        have hinv_pos : 0 < qinv (a k) (ha k) := qinv_pos hak_pos
        have hinv_le1 : qinv (a k) (ha k) <= 1 := by
          have h1le : (1 : QRat) <= a k := qle_trans (qle_of_lt ha_star) hak_ge
          have hm := qmul_le_mul_of_nonneg_right h1le (qle_of_lt hinv_pos)
          rw [qone_mul, qmul_qinv_cancel] at hm
          exact hm
        refine And.intro (qmul_pos hprev.1 hinv_pos) ?_
        have hm := qmul_le_mul_of_nonneg_right hprev.2 (qle_of_lt hinv_pos)
        rw [qone_mul] at hm
        exact qle_trans hm hinv_le1
      . rw [if_neg hjk]
        exact And.intro h1_pos (qle_refl 1)
  have hgeom : forall k : Nat, (forall u : Nat, u < k -> a_star <= a u) ->
      sumLt k (fun j => prodAInv a ha j k) <= qdiv 1 (a_star - 1) (qne_of_gt hsub_pos) := by
    intro k hk
    induction k with
    | zero =>
      simp only [sumLt]
      exact qdiv_nonneg (qle_of_lt h1_pos) hsub_pos
    | succ k ihk =>
      have hprev := ihk (fun u hu => hk u (by omega))
      have hak_ge : a_star <= a k := hk k (by omega)
      have hak_pos : 0 < a k := qlt_of_lt_of_le ha_star_pos hak_ge
      have hinv_pos : 0 < qinv (a k) (ha k) := qinv_pos hak_pos
      have hinv_le : qinv (a k) (ha k) <= qinv a_star (qne_of_gt ha_star_pos) := by
        have hm1 := qmul_le_mul_of_nonneg_right hak_ge (qle_of_lt hinv_pos)
        rw [qmul_qinv_cancel] at hm1
        have hm2 := qmul_le_mul_of_nonneg_left hm1 (qle_of_lt (qinv_pos ha_star_pos))
        rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul, qmul_one] at hm2
        exact hm2
      have hsum_step :
          sumLt (k + 1) (fun j => prodAInv a ha j (k + 1))
            = qinv (a k) (ha k) * (sumLt k (fun j => prodAInv a ha j k) + 1) := by
        simp only [sumLt]
        have hcong : sumLt k (fun j => prodAInv a ha j (k + 1))
                   = sumLt k (fun j => qinv (a k) (ha k) * prodAInv a ha j k) := by
          apply sumLt_congr
          intro j hj
          simp only [prodAInv, if_pos (Nat.le_of_lt hj)]
          exact qmul_comm _ _
        have htop : prodAInv a ha k (k + 1) = qinv (a k) (ha k) * 1 := by
          simp only [prodAInv, if_pos (Nat.le_refl k)]
          rw [prodAInv_self, qone_mul, qmul_one]
        rw [hcong, htop, <- sumLt_smul, <- qmul_add]
      rw [hsum_step]
      have hsum_nn : 0 <= sumLt k (fun j => prodAInv a ha j k) + 1 := by
        have hnn : 0 <= sumLt k (fun j => prodAInv a ha j k) :=
          sumLt_nonneg k _ (fun j hj => qle_of_lt (hprod_pos j k (fun u hu => hk u (by omega))).1)
        have hsum0 := qadd_le_add hnn (qle_of_lt h1_pos)
        rw [qadd_zero] at hsum0
        exact hsum0
      have hb1 : qinv (a k) (ha k) * (sumLt k (fun j => prodAInv a ha j k) + 1)
               <= qinv a_star (qne_of_gt ha_star_pos)
                  * (qdiv 1 (a_star - 1) (qne_of_gt hsub_pos) + 1) := by
        apply qle_trans (qmul_le_mul_of_nonneg_right hinv_le hsum_nn)
        exact qmul_le_mul_of_nonneg_left (qadd_le_add_right hprev 1) (qle_of_lt (qinv_pos ha_star_pos))
      have hid : qinv a_star (qne_of_gt ha_star_pos)
                 * (qdiv 1 (a_star - 1) (qne_of_gt hsub_pos) + 1)
               = qdiv 1 (a_star - 1) (qne_of_gt hsub_pos) := by
        rw [eq_qdiv_iff _ _ _ (qne_of_gt hsub_pos)]
        have e : qinv a_star (qne_of_gt ha_star_pos)
                 * (qdiv 1 (a_star - 1) (qne_of_gt hsub_pos) + 1) * (a_star - 1)
               = qinv a_star (qne_of_gt ha_star_pos)
                 * ((qdiv 1 (a_star - 1) (qne_of_gt hsub_pos) * (a_star - 1)) + (a_star - 1)) := by
          qring
        rw [e, qdiv_mul_cancel]
        have e2 : 1 + (a_star - 1) = a_star := by
          rw [qsub_eq_add_neg, qadd_comm 1 _, qadd_assoc, qneg_add_cancel, qadd_zero]
        rw [e2, qinv_qmul_cancel]
      rw [hid] at hb1
      exact hb1
  have hp0 := hprod_pos 0 s ha_lower
  have hg := hgeom s ha_lower
  refine And.intro hp0.1 (And.intro hp0.2 (And.intro hg ?_))
  rw [qdiv_le_iff hR]
  have hterm_le : sumLt s (fun j => prodAInv a ha j s * d_mu j)
                <= D * sumLt s (fun j => prodAInv a ha j s) := by
    rw [sumLt_smul]
    apply sumLt_mono
    intro j hj
    rw [qmul_comm D _]
    exact qmul_le_mul_of_nonneg_left (hd_mu j hj).2 (qle_of_lt (hprod_pos j s ha_lower).1)
  have hD_le := qmul_le_mul_of_nonneg_left hg hD
  have eqD : D * qdiv 1 (a_star - 1) (qne_of_gt hsub_pos)
           = qdiv D (R * (a_star - 1)) (qne_of_gt hRsub_pos) * R := by
    have eq1 : D * qdiv 1 (a_star - 1) (qne_of_gt hsub_pos)
             = qdiv D (a_star - 1) (qne_of_gt hsub_pos) := by
      unfold qdiv; rw [qone_mul]
    rw [eq1]
    apply (qdiv_eq_iff D (a_star - 1) _ (qne_of_gt hsub_pos)).mpr
    have e : qdiv D (R * (a_star - 1)) (qne_of_gt hRsub_pos) * R * (a_star - 1)
           = qdiv D (R * (a_star - 1)) (qne_of_gt hRsub_pos) * (R * (a_star - 1)) := by qring
    rw [e, qdiv_mul_cancel]
  rw [eqD] at hD_le
  exact qle_trans hterm_le hD_le

def scaleNormAt
    (b_bar z_bar mu_bar r_b r_z r_mu : Nat -> QRat)
    (hr_b : forall s : Nat, 0 < r_b s)
    (hr_z : forall s : Nat, 0 < r_z s)
    (hr_mu : forall s : Nat, 0 < r_mu s)
    (s : Nat) (x : ThreeKnobTraj) : QRat :=
  maxQ (qdiv (absQ (x.b s - b_bar s)) (r_b s) (qne_of_gt (hr_b s)))
    (maxQ (qdiv (absQ (x.z s - z_bar s)) (r_z s) (qne_of_gt (hr_z s)))
          (qdiv (absQ (x.mu s - mu_bar s)) (r_mu s) (qne_of_gt (hr_mu s))))

def stepDistAt
    (r_b r_z r_mu : Nat -> QRat)
    (hr_b : forall s : Nat, 0 < r_b s)
    (hr_z : forall s : Nat, 0 < r_z s)
    (hr_mu : forall s : Nat, 0 < r_mu s)
    (s : Nat) (x y : ThreeKnobTraj) : QRat :=
  maxQ (qdiv (absQ (x.b s - y.b s)) (r_b s) (qne_of_gt (hr_b s)))
    (maxQ (qdiv (absQ (x.z s - y.z s)) (r_z s) (qne_of_gt (hr_z s)))
          (qdiv (absQ (x.mu s - y.mu s)) (r_mu s) (qne_of_gt (hr_mu s))))

def maxUpTo : Nat -> (Nat -> QRat) -> QRat
  | 0, f => f 0
  | n + 1, f => maxQ (maxUpTo n f) (f (n + 1))

def distTraj
    (r_b r_z r_mu : Nat -> QRat)
    (hr_b : forall s : Nat, 0 < r_b s)
    (hr_z : forall s : Nat, 0 < r_z s)
    (hr_mu : forall s : Nat, 0 < r_mu s)
    (N : Nat) (x y : ThreeKnobTraj) : QRat :=
  maxUpTo N (fun s => stepDistAt r_b r_z r_mu hr_b hr_z hr_mu s x y)

def inUnitBox
    (b_bar z_bar mu_bar r_b r_z r_mu : Nat -> QRat)
    (hr_b : forall s : Nat, 0 < r_b s)
    (hr_z : forall s : Nat, 0 < r_z s)
    (hr_mu : forall s : Nat, 0 < r_mu s)
    (N : Nat) (x : ThreeKnobTraj) : Prop :=
  forall s : Nat, s <= N -> scaleNormAt b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu s x <= 1

def shootOp
    (b_bar z_bar mu_bar a : Nat -> QRat)
    (ha : forall u : Nat, Ne (a u) 0)
    (e_b e_z e_mu : QRat)
    (DeltaOp XiOp GammaOp : ThreeKnobTraj -> Nat -> QRat)
    (x : ThreeKnobTraj) : ThreeKnobTraj :=
  shootOut b_bar z_bar mu_bar a ha e_b e_z e_mu (DeltaOp x) (XiOp x) (GammaOp x)

def iterShoot (F_op : ThreeKnobTraj -> ThreeKnobTraj) : Nat -> ThreeKnobTraj -> ThreeKnobTraj
  | 0, x => x
  | t + 1, x => F_op (iterShoot F_op t x)

private theorem le_maxUpTo (N : Nat) (f : Nat -> QRat) {s : Nat} (hs : s <= N) :
    f s <= maxUpTo N f := by
  induction N with
  | zero =>
    have hs0 : s = 0 := by omega
    subst hs0; exact qle_refl _
  | succ N ih =>
    simp only [maxUpTo]
    by_cases hsN : s <= N
    . exact qle_trans (ih hsN) (le_maxQ_left _ _)
    . have hseq : s = N + 1 := by omega
      subst hseq; exact le_maxQ_right _ _

private theorem maxUpTo_le (N : Nat) (f : Nat -> QRat) (M : QRat)
    (h : forall s : Nat, s <= N -> f s <= M) :
    maxUpTo N f <= M := by
  induction N with
  | zero => exact h 0 (Nat.le_refl 0)
  | succ N ih =>
    simp only [maxUpTo]
    rw [maxQ_le_iff]
    exact And.intro (ih (fun s hs => h s (by omega))) (h (N + 1) (Nat.le_refl _))

/-- Unit-box (and `3/8`-subbox) self-mapping of the three-knob shooting operator
    (`su2_same_history_three_knob.md` Section 2 Eq. (2), lines 40-50):
    when scaled target displacements are `<= 1/8` and `Q = max(Q_b, Q_z, Q_mu) <= 1/4`,
    `1/8 + 1/4 = 3/8 <= 1` keeps every output coordinate inside the `3/8`-subbox
    and hence inside the scaled unit box. -/
theorem three_knob_unit_box_self_map
    (N : Nat)
    (b_bar z_bar mu_bar a r_b r_z r_mu d_b d_z d_mu : Nat -> QRat)
    (ha : forall u : Nat, 0 < a u)
    (hr_b : forall s : Nat, 0 < r_b s)
    (hr_z : forall s : Nat, 0 < r_z s)
    (hr_mu : forall s : Nat, 0 < r_mu s)
    (e_b e_z e_mu Q_b Q_z Q_mu : QRat)
    (DeltaOp XiOp GammaOp : ThreeKnobTraj -> Nat -> QRat)
    (hDispB : forall s : Nat, s <= N ->
      qdiv (absQ e_b) (r_b s) (qne_of_gt (hr_b s)) <= mkQ 1 8 (by decide))
    (hDispZ : forall s : Nat, s <= N ->
      qdiv (absQ e_z) (r_z s) (qne_of_gt (hr_z s)) <= mkQ 1 8 (by decide))
    (hDispMu : forall s : Nat, s <= N ->
      qdiv (prodAInv a (fun u => qne_of_gt (ha u)) 0 s * absQ e_mu)
           (r_mu s) (qne_of_gt (hr_mu s)) <= mkQ 1 8 (by decide))
    (hSupErr : forall x : ThreeKnobTraj,
      inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N x ->
      forall j : Nat, j < N ->
        absQ (DeltaOp x j) <= d_b j
        /\ absQ (XiOp x j) <= d_z j
        /\ absQ (GammaOp x j) <= d_mu j)
    (hQb : forall s : Nat, s <= N ->
      qdiv (sumLt s d_b) (r_b s) (qne_of_gt (hr_b s)) <= Q_b)
    (hQz : forall s : Nat, s <= N ->
      qdiv (sumLt s d_z) (r_z s) (qne_of_gt (hr_z s)) <= Q_z)
    (hQmu : forall s : Nat, s <= N ->
      qdiv (sumLt s (fun j => prodAInv a (fun u => qne_of_gt (ha u)) j s * d_mu j))
           (r_mu s) (qne_of_gt (hr_mu s)) <= Q_mu)
    (hQ : maxQ Q_b (maxQ Q_z Q_mu) <= mkQ 1 4 (by decide))
    (x : ThreeKnobTraj)
    (hx : inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N x) :
    let ha_ne : forall u : Nat, Ne (a u) 0 := fun u => qne_of_gt (ha u)
    let out := shootOp b_bar z_bar mu_bar a ha_ne e_b e_z e_mu DeltaOp XiOp GammaOp x
    (mkQ 1 8 (by decide) + mkQ 1 4 (by decide) = mkQ 3 8 (by decide))
    /\ (forall s : Nat, s <= N ->
          scaleNormAt b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu s out <= mkQ 3 8 (by decide))
    /\ inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N out := by
  dsimp only
  let ha_ne : forall u : Nat, Ne (a u) 0 := fun u => qne_of_gt (ha u)
  have hQ_pair := maxQ_le_iff.mp hQ
  have hQ_yz := maxQ_le_iff.mp hQ_pair.2
  have hA_pos : forall j s : Nat, 0 <= prodAInv a ha_ne j s := by
    intro j s
    induction s with
    | zero => simp only [prodAInv]; qnum
    | succ s ih =>
      simp only [prodAInv]
      by_cases hjs : j <= s
      . rw [if_pos hjs]; exact qmul_nonneg ih (qle_of_lt (qinv_pos (ha s)))
      . rw [if_neg hjs]; qnum
  have h38 : forall s : Nat, s <= N ->
      scaleNormAt b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu s
        (shootOp b_bar z_bar mu_bar a ha_ne e_b e_z e_mu DeltaOp XiOp GammaOp x)
      <= mkQ 3 8 (by decide) := by
    intro s hs
    unfold scaleNormAt
    rw [maxQ_le_iff]
    have hsum_add : mkQ 1 8 (by decide) + mkQ 1 4 (by decide) = mkQ 3 8 (by decide) := by qnum
    refine And.intro ?_ ?_
    . dsimp only [shootOp, shootOut]
      have ed : (b_bar s + e_b + sumLt s (DeltaOp x)) - b_bar s = e_b + sumLt s (DeltaOp x) := by
        rw [qadd_assoc (b_bar s), qadd_sub_cancel_left]
      rw [ed]
      have hnum : absQ (e_b + sumLt s (DeltaOp x)) <= absQ e_b + sumLt s d_b := by
        apply qle_trans (absQ_triangle _ _)
        refine qadd_le_add (qle_refl _) ?_
        apply qle_trans (absQ_sumLt_le s _)
        exact sumLt_mono s _ _ (fun j hj => (hSupErr x hx j (by omega)).1)
      have hdiv : qdiv (absQ (e_b + sumLt s (DeltaOp x))) (r_b s) (qne_of_gt (hr_b s))
               <= qdiv (absQ e_b) (r_b s) (qne_of_gt (hr_b s))
                  + qdiv (sumLt s d_b) (r_b s) (qne_of_gt (hr_b s)) := by
        unfold qdiv; rw [<- qadd_mul]
        exact qmul_le_mul_of_nonneg_right hnum (qle_of_lt (qinv_pos (hr_b s)))
      rw [<- hsum_add]
      exact qle_trans hdiv (qadd_le_add (hDispB s hs) (qle_trans (hQb s hs) hQ_pair.1))
    . rw [maxQ_le_iff]
      refine And.intro ?_ ?_
      . dsimp only [shootOp, shootOut]
        have ed : (z_bar s + e_z + sumLt s (XiOp x)) - z_bar s = e_z + sumLt s (XiOp x) := by
          rw [qadd_assoc (z_bar s), qadd_sub_cancel_left]
        rw [ed]
        have hnum : absQ (e_z + sumLt s (XiOp x)) <= absQ e_z + sumLt s d_z := by
          apply qle_trans (absQ_triangle _ _)
          refine qadd_le_add (qle_refl _) ?_
          apply qle_trans (absQ_sumLt_le s _)
          exact sumLt_mono s _ _ (fun j hj => (hSupErr x hx j (by omega)).2.1)
        have hdiv : qdiv (absQ (e_z + sumLt s (XiOp x))) (r_z s) (qne_of_gt (hr_z s))
                 <= qdiv (absQ e_z) (r_z s) (qne_of_gt (hr_z s))
                    + qdiv (sumLt s d_z) (r_z s) (qne_of_gt (hr_z s)) := by
          unfold qdiv; rw [<- qadd_mul]
          exact qmul_le_mul_of_nonneg_right hnum (qle_of_lt (qinv_pos (hr_z s)))
        rw [<- hsum_add]
        exact qle_trans hdiv (qadd_le_add (hDispZ s hs) (qle_trans (hQz s hs) hQ_yz.1))
      . dsimp only [shootOp, shootOut]
        have ed : (mu_bar s + prodAInv a ha_ne 0 s * e_mu
                   - sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j)) - mu_bar s
                = prodAInv a ha_ne 0 s * e_mu
                  + (-(sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j))) := by
          rw [qsub_eq_add_neg (mu_bar s + _), qadd_assoc (mu_bar s), qadd_sub_cancel_left]
        rw [ed]
        have hnum : absQ (prodAInv a ha_ne 0 s * e_mu
                          + (-(sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j))))
                 <= prodAInv a ha_ne 0 s * absQ e_mu
                    + sumLt s (fun j => prodAInv a ha_ne j s * d_mu j) := by
          apply qle_trans (absQ_triangle _ _)
          rw [absQ_mul, absQ_of_nonneg (hA_pos 0 s), absQ_neg]
          refine qadd_le_add (qle_refl _) ?_
          apply qle_trans (absQ_sumLt_le s _)
          apply sumLt_mono
          intro j hj
          rw [absQ_mul, absQ_of_nonneg (hA_pos j s)]
          exact qmul_le_mul_of_nonneg_left (hSupErr x hx j (by omega)).2.2 (hA_pos j s)
        have hdiv : qdiv (absQ (prodAInv a ha_ne 0 s * e_mu
                                + (-(sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j)))))
                         (r_mu s) (qne_of_gt (hr_mu s))
                 <= qdiv (prodAInv a ha_ne 0 s * absQ e_mu) (r_mu s) (qne_of_gt (hr_mu s))
                    + qdiv (sumLt s (fun j => prodAInv a ha_ne j s * d_mu j))
                           (r_mu s) (qne_of_gt (hr_mu s)) := by
          unfold qdiv; rw [<- qadd_mul]
          exact qmul_le_mul_of_nonneg_right hnum (qle_of_lt (qinv_pos (hr_mu s)))
        rw [<- hsum_add]
        exact qle_trans hdiv (qadd_le_add (hDispMu s hs) (qle_trans (hQmu s hs) hQ_yz.2))
  refine And.intro (by qnum) (And.intro h38 ?_)
  intro s hs
  exact qle_trans (h38 s hs) (by qnum)

/-- Explicit `Q`-Lipschitz contraction, `Q^t` Banach iterate convergence, and uniqueness
    of fixed points in the scaled unit box (`su2_same_history_three_knob.md` lines 46-51). -/
theorem three_knob_contraction_unique
    (N : Nat)
    (b_bar z_bar mu_bar a r_b r_z r_mu d_b d_z d_mu : Nat -> QRat)
    (ha : forall u : Nat, 0 < a u)
    (hr_b : forall s : Nat, 0 < r_b s)
    (hr_z : forall s : Nat, 0 < r_z s)
    (hr_mu : forall s : Nat, 0 < r_mu s)
    (e_b e_z e_mu Q_b Q_z Q_mu : QRat)
    (DeltaOp XiOp GammaOp : ThreeKnobTraj -> Nat -> QRat)
    (hSelf : forall x : ThreeKnobTraj,
      inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N x ->
      inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N
        (shootOp b_bar z_bar mu_bar a (fun u => qne_of_gt (ha u)) e_b e_z e_mu DeltaOp XiOp GammaOp x))
    (hLipErr : forall x y : ThreeKnobTraj,
      inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N x ->
      inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N y ->
      let Dxy := distTraj r_b r_z r_mu hr_b hr_z hr_mu N x y
      forall j : Nat, j < N ->
        absQ (DeltaOp x j - DeltaOp y j) <= d_b j * Dxy
        /\ absQ (XiOp x j - XiOp y j) <= d_z j * Dxy
        /\ absQ (GammaOp x j - GammaOp y j) <= d_mu j * Dxy)
    (hQb : forall s : Nat, s <= N ->
      qdiv (sumLt s d_b) (r_b s) (qne_of_gt (hr_b s)) <= Q_b)
    (hQz : forall s : Nat, s <= N ->
      qdiv (sumLt s d_z) (r_z s) (qne_of_gt (hr_z s)) <= Q_z)
    (hQmu : forall s : Nat, s <= N ->
      qdiv (sumLt s (fun j => prodAInv a (fun u => qne_of_gt (ha u)) j s * d_mu j))
           (r_mu s) (qne_of_gt (hr_mu s)) <= Q_mu)
    (hQ0 : 0 <= maxQ Q_b (maxQ Q_z Q_mu))
    (hQ : maxQ Q_b (maxQ Q_z Q_mu) <= mkQ 1 4 (by decide)) :
    let ha_ne : forall u : Nat, Ne (a u) 0 := fun u => qne_of_gt (ha u)
    let F_op := shootOp b_bar z_bar mu_bar a ha_ne e_b e_z e_mu DeltaOp XiOp GammaOp
    let Q := maxQ Q_b (maxQ Q_z Q_mu)
    let dist := distTraj r_b r_z r_mu hr_b hr_z hr_mu N
    (forall x y : ThreeKnobTraj,
      inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N x ->
      inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N y ->
      dist (F_op x) (F_op y) <= Q * dist x y)
    /\ (forall x0 x_fix : ThreeKnobTraj,
        inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N x0 ->
        inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N x_fix ->
        (forall s : Nat, s <= N ->
          (F_op x_fix).b s = x_fix.b s /\ (F_op x_fix).z s = x_fix.z s /\ (F_op x_fix).mu s = x_fix.mu s) ->
        forall t : Nat, dist (iterShoot F_op t x0) x_fix <= powQ Q t * dist x0 x_fix)
    /\ (forall x y : ThreeKnobTraj,
        inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N x ->
        inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N y ->
        (forall s : Nat, s <= N -> (F_op x).b s = x.b s /\ (F_op x).z s = x.z s /\ (F_op x).mu s = x.mu s) ->
        (forall s : Nat, s <= N -> (F_op y).b s = y.b s /\ (F_op y).z s = y.z s /\ (F_op y).mu s = y.mu s) ->
        forall s : Nat, s <= N -> x.b s = y.b s /\ x.z s = y.z s /\ x.mu s = y.mu s) := by
  dsimp only
  let ha_ne : forall u : Nat, Ne (a u) 0 := fun u => qne_of_gt (ha u)
  let F_op := shootOp b_bar z_bar mu_bar a ha_ne e_b e_z e_mu DeltaOp XiOp GammaOp
  let Q := maxQ Q_b (maxQ Q_z Q_mu)
  let dist := distTraj r_b r_z r_mu hr_b hr_z hr_mu N
  have hA_pos : forall j s : Nat, 0 <= prodAInv a ha_ne j s := by
    intro j s
    induction s with
    | zero => simp only [prodAInv]; qnum
    | succ s ih =>
      simp only [prodAInv]
      by_cases hjs : j <= s
      . rw [if_pos hjs]; exact qmul_nonneg ih (qle_of_lt (qinv_pos (ha s)))
      . rw [if_neg hjs]; qnum
  have hdist_nonneg : forall x y : ThreeKnobTraj, 0 <= dist x y := by
    intro x y
    have h0 : 0 <= stepDistAt r_b r_z r_mu hr_b hr_z hr_mu 0 x y := by
      unfold stepDistAt
      exact qle_trans (qdiv_nonneg (absQ_nonneg _) (hr_b 0)) (le_maxQ_left _ _)
    exact qle_trans h0
      (le_maxUpTo N (fun s => stepDistAt r_b r_z r_mu hr_b hr_z hr_mu s x y) (Nat.zero_le N))
  have hcontr : forall x y : ThreeKnobTraj,
      inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N x ->
      inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N y ->
      dist (F_op x) (F_op y) <= Q * dist x y := by
    intro x y hx hy
    apply maxUpTo_le
    intro s hs
    unfold stepDistAt
    rw [maxQ_le_iff]
    have hD_nn := hdist_nonneg x y
    refine And.intro ?_ ?_
    . dsimp only [F_op, shootOp, shootOut]
      have ed : (b_bar s + e_b + sumLt s (DeltaOp x)) - (b_bar s + e_b + sumLt s (DeltaOp y))
              = sumLt s (DeltaOp x) - sumLt s (DeltaOp y) := by
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((b_bar s + e_b + sumLt s (DeltaOp x)) - (b_bar s + e_b + sumLt s (DeltaOp y)))
                 - (sumLt s (DeltaOp x) - sumLt s (DeltaOp y))
               = (b_bar s - b_bar s) + (e_b - e_b)
                 + (sumLt s (DeltaOp x) - sumLt s (DeltaOp x))
                 + (sumLt s (DeltaOp y) - sumLt s (DeltaOp y)) := by qring
        rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
      rw [ed, sumLt_sub]
      have hnum : absQ (sumLt s (fun j => DeltaOp x j - DeltaOp y j))
               <= dist x y * sumLt s d_b := by
        rw [sumLt_smul]
        apply qle_trans (absQ_sumLt_le s _)
        apply sumLt_mono
        intro j hj
        rw [qmul_comm (dist x y)]
        exact (hLipErr x y hx hy j (by omega)).1
      have hdiv : qdiv (absQ (sumLt s (fun j => DeltaOp x j - DeltaOp y j)))
                       (r_b s) (qne_of_gt (hr_b s))
               <= qdiv (sumLt s d_b) (r_b s) (qne_of_gt (hr_b s)) * dist x y := by
        unfold qdiv
        have hm := qmul_le_mul_of_nonneg_right hnum (qle_of_lt (qinv_pos (hr_b s)))
        have eqd : dist x y * sumLt s d_b * qinv (r_b s) (qne_of_gt (hr_b s))
                 = sumLt s d_b * qinv (r_b s) (qne_of_gt (hr_b s)) * dist x y := by qring
        rw [eqd] at hm; exact hm
      apply qle_trans hdiv
      exact qmul_le_mul_of_nonneg_right (qle_trans (hQb s hs) (le_maxQ_left Q_b _)) hD_nn
    . rw [maxQ_le_iff]
      refine And.intro ?_ ?_
      . dsimp only [F_op, shootOp, shootOut]
        have ed : (z_bar s + e_z + sumLt s (XiOp x)) - (z_bar s + e_z + sumLt s (XiOp y))
                = sumLt s (XiOp x) - sumLt s (XiOp y) := by
          apply (qsub_eq_zero_iff _ _).mp
          have e : ((z_bar s + e_z + sumLt s (XiOp x)) - (z_bar s + e_z + sumLt s (XiOp y)))
                   - (sumLt s (XiOp x) - sumLt s (XiOp y))
                 = (z_bar s - z_bar s) + (e_z - e_z)
                   + (sumLt s (XiOp x) - sumLt s (XiOp x))
                   + (sumLt s (XiOp y) - sumLt s (XiOp y)) := by qring
          rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
        rw [ed, sumLt_sub]
        have hnum : absQ (sumLt s (fun j => XiOp x j - XiOp y j))
                 <= dist x y * sumLt s d_z := by
          rw [sumLt_smul]
          apply qle_trans (absQ_sumLt_le s _)
          apply sumLt_mono
          intro j hj
          rw [qmul_comm (dist x y)]
          exact (hLipErr x y hx hy j (by omega)).2.1
        have hdiv : qdiv (absQ (sumLt s (fun j => XiOp x j - XiOp y j)))
                         (r_z s) (qne_of_gt (hr_z s))
                 <= qdiv (sumLt s d_z) (r_z s) (qne_of_gt (hr_z s)) * dist x y := by
          unfold qdiv
          have hm := qmul_le_mul_of_nonneg_right hnum (qle_of_lt (qinv_pos (hr_z s)))
          have eqd : dist x y * sumLt s d_z * qinv (r_z s) (qne_of_gt (hr_z s))
                   = sumLt s d_z * qinv (r_z s) (qne_of_gt (hr_z s)) * dist x y := by qring
          rw [eqd] at hm; exact hm
        apply qle_trans hdiv
        have hQzQ : Q_z <= Q := qle_trans (le_maxQ_left Q_z Q_mu) (le_maxQ_right Q_b _)
        exact qmul_le_mul_of_nonneg_right (qle_trans (hQz s hs) hQzQ) hD_nn
      . dsimp only [F_op, shootOp, shootOut]
        have ed : (mu_bar s + prodAInv a ha_ne 0 s * e_mu
                   - sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j))
                  - (mu_bar s + prodAInv a ha_ne 0 s * e_mu
                     - sumLt s (fun j => prodAInv a ha_ne j s * GammaOp y j))
                = -(sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j)
                    - sumLt s (fun j => prodAInv a ha_ne j s * GammaOp y j)) := by
          apply (qsub_eq_zero_iff _ _).mp
          have e : ((mu_bar s + prodAInv a ha_ne 0 s * e_mu
                     - sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j))
                    - (mu_bar s + prodAInv a ha_ne 0 s * e_mu
                       - sumLt s (fun j => prodAInv a ha_ne j s * GammaOp y j)))
                   - (-(sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j)
                        - sumLt s (fun j => prodAInv a ha_ne j s * GammaOp y j)))
                 = (mu_bar s - mu_bar s)
                   + (prodAInv a ha_ne 0 s * e_mu - prodAInv a ha_ne 0 s * e_mu)
                   + (sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j)
                      - sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j))
                   + (sumLt s (fun j => prodAInv a ha_ne j s * GammaOp y j)
                      - sumLt s (fun j => prodAInv a ha_ne j s * GammaOp y j)) := by qring
          rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
        rw [ed, absQ_neg, sumLt_sub]
        have hnum : absQ (sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j
                                           - prodAInv a ha_ne j s * GammaOp y j))
                 <= dist x y * sumLt s (fun j => prodAInv a ha_ne j s * d_mu j) := by
          rw [sumLt_smul]
          apply qle_trans (absQ_sumLt_le s _)
          apply sumLt_mono
          intro j hj
          rw [<- qmul_sub, absQ_mul, absQ_of_nonneg (hA_pos j s)]
          have hm := qmul_le_mul_of_nonneg_left (hLipErr x y hx hy j (by omega)).2.2 (hA_pos j s)
          have eqm : prodAInv a ha_ne j s * (d_mu j * dist x y)
                   = dist x y * (prodAInv a ha_ne j s * d_mu j) := by qring
          rw [eqm] at hm; exact hm
        have hdiv : qdiv (absQ (sumLt s (fun j => prodAInv a ha_ne j s * GammaOp x j
                                                 - prodAInv a ha_ne j s * GammaOp y j)))
                         (r_mu s) (qne_of_gt (hr_mu s))
                 <= qdiv (sumLt s (fun j => prodAInv a ha_ne j s * d_mu j))
                         (r_mu s) (qne_of_gt (hr_mu s)) * dist x y := by
          unfold qdiv
          have hm := qmul_le_mul_of_nonneg_right hnum (qle_of_lt (qinv_pos (hr_mu s)))
          have eqd : dist x y * sumLt s (fun j => prodAInv a ha_ne j s * d_mu j)
                     * qinv (r_mu s) (qne_of_gt (hr_mu s))
                   = sumLt s (fun j => prodAInv a ha_ne j s * d_mu j)
                     * qinv (r_mu s) (qne_of_gt (hr_mu s)) * dist x y := by qring
          rw [eqd] at hm; exact hm
        apply qle_trans hdiv
        have hQmuQ : Q_mu <= Q := qle_trans (le_maxQ_right Q_z Q_mu) (le_maxQ_right Q_b _)
        exact qmul_le_mul_of_nonneg_right (qle_trans (hQmu s hs) hQmuQ) hD_nn
  have hdist_congr : forall u1 u2 v1 v2 : ThreeKnobTraj,
      (forall s : Nat, s <= N -> u1.b s = u2.b s /\ u1.z s = u2.z s /\ u1.mu s = u2.mu s) ->
      (forall s : Nat, s <= N -> v1.b s = v2.b s /\ v1.z s = v2.z s /\ v1.mu s = v2.mu s) ->
      dist u1 v1 = dist u2 v2 := by
    intro u1 u2 v1 v2 hu hv
    unfold dist distTraj
    have haux : forall k : Nat, k <= N ->
        maxUpTo k (fun s => stepDistAt r_b r_z r_mu hr_b hr_z hr_mu s u1 v1)
        = maxUpTo k (fun s => stepDistAt r_b r_z r_mu hr_b hr_z hr_mu s u2 v2) := by
      intro k hk
      induction k with
      | zero =>
        simp only [maxUpTo, stepDistAt]
        have hu0 := hu 0 (Nat.zero_le N); have hv0 := hv 0 (Nat.zero_le N)
        rw [hu0.1, hu0.2.1, hu0.2.2, hv0.1, hv0.2.1, hv0.2.2]
      | succ k ih =>
        simp only [maxUpTo]
        rw [ih (by omega)]
        dsimp only [stepDistAt]
        have huk := hu (k + 1) hk; have hvk := hv (k + 1) hk
        rw [huk.1, huk.2.1, huk.2.2, hvk.1, hvk.2.1, hvk.2.2]
    exact haux N (Nat.le_refl N)
  refine And.intro hcontr (And.intro ?_ ?_)
  . intro x0 x_fix hx0 hx_fix hfix t
    have hiter_in : forall k : Nat,
        inUnitBox b_bar z_bar mu_bar r_b r_z r_mu hr_b hr_z hr_mu N (iterShoot F_op k x0) := by
      intro k
      induction k with
      | zero => exact hx0
      | succ k ih => exact hSelf _ ih
    induction t with
    | zero =>
      simp only [iterShoot, powQ]
      rw [qone_mul]; exact qle_refl _
    | succ t ih =>
      simp only [iterShoot, powQ]
      have hd_eq : dist (F_op (iterShoot F_op t x0)) x_fix
                 = dist (F_op (iterShoot F_op t x0)) (F_op x_fix) :=
        hdist_congr _ _ _ _ (fun _ _ => And.intro rfl (And.intro rfl rfl))
          (fun s hs => And.intro (hfix s hs).1.symm (And.intro (hfix s hs).2.1.symm (hfix s hs).2.2.symm))
      change dist (F_op (iterShoot F_op t x0)) x_fix <= (Q * powQ Q t) * dist x0 x_fix
      rw [hd_eq]
      apply qle_trans (hcontr _ _ (hiter_in t) hx_fix)
      rw [qmul_assoc]
      exact qmul_le_mul_of_nonneg_left ih hQ0
  . intro x y hx hy hfx hfy
    have hd_eq : dist x y = dist (F_op x) (F_op y) :=
      hdist_congr _ _ _ _
        (fun s hs => And.intro (hfx s hs).1.symm (And.intro (hfx s hs).2.1.symm (hfx s hs).2.2.symm))
        (fun s hs => And.intro (hfy s hs).1.symm (And.intro (hfy s hs).2.1.symm (hfy s hs).2.2.symm))
    have hle1 : dist x y <= mkQ 1 4 (by decide) * dist x y := by
      have h1 : dist x y <= Q * dist x y :=
        Eq.subst (motive := fun z => z <= Q * dist x y) hd_eq.symm (hcontr x y hx hy)
      exact qle_trans h1 (qmul_le_mul_of_nonneg_right hQ (hdist_nonneg x y))
    have hd0 : dist x y <= 0 := by
      have hsub := qadd_le_add_right hle1 (-(mkQ 1 4 (by decide) * dist x y))
      rw [qadd_neg_cancel] at hsub
      have eq34 : dist x y + (-(mkQ 1 4 (by decide) * dist x y))
                = mkQ 3 4 (by decide) * dist x y := by
        have hdiff : (1 : QRat) - mkQ 1 4 (by decide) = mkQ 3 4 (by decide) := by qnum
        rw [<- qsub_eq_add_neg, <- hdiff, qsub_mul, qone_mul]
      rw [eq34] at hsub
      have h43_pos : 0 < mkQ 4 3 (by decide) := by qnum
      have hm := qmul_le_mul_of_nonneg_left hsub (qle_of_lt h43_pos)
      have hprod1 : mkQ 4 3 (by decide) * mkQ 3 4 (by decide) = 1 := by qnum
      rw [<- qmul_assoc, hprod1, qone_mul, qmul_zero] at hm
      exact hm
    intro s hs
    have hs_le : stepDistAt r_b r_z r_mu hr_b hr_z hr_mu s x y <= 0 :=
      qle_trans (le_maxUpTo N (fun u => stepDistAt r_b r_z r_mu hr_b hr_z hr_mu u x y) hs) hd0
    unfold stepDistAt at hs_le
    have hp1 := maxQ_le_iff.mp hs_le
    have hp2 := maxQ_le_iff.mp hp1.2
    have hb_eq : x.b s = y.b s := by
      have h0 : absQ (x.b s - y.b s) <= 0 := by
        have := (qdiv_le_iff (hr_b s)).mp hp1.1
        rw [qzero_mul] at this; exact this
      exact (qsub_eq_zero_iff _ _).mp ((absQ_eq_zero_iff _).mp (qle_antisymm h0 (absQ_nonneg _)))
    have hz_eq : x.z s = y.z s := by
      have h0 : absQ (x.z s - y.z s) <= 0 := by
        have := (qdiv_le_iff (hr_z s)).mp hp2.1
        rw [qzero_mul] at this; exact this
      exact (qsub_eq_zero_iff _ _).mp ((absQ_eq_zero_iff _).mp (qle_antisymm h0 (absQ_nonneg _)))
    have hmu_eq : x.mu s = y.mu s := by
      have h0 : absQ (x.mu s - y.mu s) <= 0 := by
        have := (qdiv_le_iff (hr_mu s)).mp hp2.2
        rw [qzero_mul] at this; exact this
      exact (qsub_eq_zero_iff _ _).mp ((absQ_eq_zero_iff _).mp (qle_antisymm h0 (absQ_nonneg _)))
    exact And.intro hb_eq (And.intro hz_eq hmu_eq)

#print axioms qadd_comm
#print axioms qadd_assoc
#print axioms qadd_left_comm
#print axioms qzero_add
#print axioms qadd_zero
#print axioms qsub_eq_add_neg
#print axioms qadd_neg_cancel
#print axioms qneg_add_cancel
#print axioms qsub_self
#print axioms qneg_neg
#print axioms qneg_zero
#print axioms qneg_add
#print axioms qmul_comm
#print axioms qmul_assoc
#print axioms qmul_left_comm
#print axioms qone_mul
#print axioms qmul_one
#print axioms qzero_mul
#print axioms qmul_zero
#print axioms qmul_add
#print axioms qadd_mul
#print axioms qmul_neg
#print axioms qneg_mul
#print axioms qmul_sub
#print axioms qsub_mul
#print axioms qsub_eq_zero_iff
#print axioms qle_refl
#print axioms qle_of_lt
#print axioms qne_of_gt
#print axioms qne_of_lt
#print axioms qle_antisymm
#print axioms qle_trans
#print axioms qlt_of_lt_of_le
#print axioms qlt_of_le_of_lt
#print axioms qsub_nonneg_iff
#print axioms qsub_pos_iff
#print axioms qadd_le_add_right
#print axioms qadd_le_add
#print axioms qadd_lt_add_of_lt_of_le
#print axioms qadd_lt_add_of_le_of_lt
#print axioms qmul_nonneg
#print axioms qmul_pos
#print axioms qmul_ne_zero
#print axioms qmul_le_mul_of_nonneg_left
#print axioms qmul_le_mul_of_nonneg_right
#print axioms qmul_qinv_cancel
#print axioms qinv_qmul_cancel
#print axioms qinv_ne_zero
#print axioms qinv_pos
#print axioms qdiv_mul_cancel
#print axioms qmul_qdiv_cancel
#print axioms qdiv_pos
#print axioms qdiv_nonneg
#print axioms qdiv_ne_zero
#print axioms qdiv_eq_iff
#print axioms eq_qdiv_iff
#print axioms qdiv_eq_qdiv_iff
#print axioms qdiv_le_iff
#print axioms le_qdiv_iff
#print axioms absQ_le_iff
#print axioms absQ_lt_iff
#print axioms det2_self
#print axioms det2_swap
#print axioms det2_add_left
#print axioms det2_add_right
#print axioms det2_smul_left
#print axioms det2_smul_right
#print axioms det2_sub_left
#print axioms det2_scale_both
#print axioms cramer2_identity
#print axioms vacuum_scalar_compensation_pos
#print axioms vacuum_scalar_derivative_centering
#print axioms linear_rg_ratio_invariance
#print axioms ward_compensation_invariance
#print axioms two_tau_planar_decomposition
#print axioms ward_defect_coordinate_identities
#print axioms ward_two_component_fit_closure
#print axioms two_knob_beta_face_bracketing
#print axioms two_knob_pointwise_schur_slope
#print axioms two_knob_section_root_bracketing
#print axioms two_knob_shooting_sharp_fixture
#print axioms three_knob_fixed_point_iff_rec
#print axioms three_knob_running_telescope
#print axioms relevant_mass_geom_weight_bound
#print axioms three_knob_unit_box_self_map
#print axioms three_knob_contraction_unique

end NovemberMassShooting

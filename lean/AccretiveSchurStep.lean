import Lean
import NovemberMassShooting
import CliffordMajoranaGW

/-!
# Strict Accretive Schur Complements, Cayley Wilson-Dirac Symbols, and Ratio-3 RG Centering

Kernel-checked constructive complex-rational (`QComplex` over `NovemberMassShooting.QRat`)
operator, spinor-symbol, and multiscale renormalization-group algebra for Workstreams 1-2:
- Merged `main` (`2bc49aaf`): `n1/research/cliff40_20261126/01/composed_kernel_and_gap.md`,
  `n1/research/cliff40_20261126/03/admitted_curved_history.md`,
  `n1/research/cliff40_20261126/05/covariant_dirac_reference.md`, and
  `n1/research/cliff40_20261126/16/mass_response/joint_mass_coarse_domain.md`;
- Companion open-PR research notes (not yet merged into `main`):
  `PR #273` (`cliff40-04`, branch `work/138-november-effective-inverse-jets`, commit
  `3bb55e9d`: `n1/research/cliff40_20261126/04/README.md`) and
  `PR #279` (`cliff40-17` / `B08`, branch `work/151-november-all-depth-calendar`, commit
  `aaa5fba9`: `n1/research/cliff40_20261126/17/all_depth_calendar_induction.md`);
- Upstream `OpenAI-QCD-20261104` `53f81ca`:
  `proof/YM/AnalyticBridge/NONFLAT_COVARIANCE_LOCALITY/Inverse.lean:31-79`,
  `proof/YM/QCD/Grass/Schur.lean`,
  `proof/YM/Further/CURVED_GAUSSIAN_JETS/LocalJets.lean:25-130`,
  `proof/YM/QCD/Lattice/Stencil.lean`, and
  `proof/YM/Massive/Finite/Core.lean:28-97`:

1. **Constructive `QComplex` Field, Hermitian/Skew-Hermitian Split, and Accretive Quadratic Forms
   (Section 1, 8 Public Theorems):**
   - Exact complex rationals `QComplex` (`re im : QRat`), conjugation, non-negative norm-squared
     `normSqC z = z.re^2 + z.im^2`, Brahmagupta-Fibonacci multiplicativity, and proof-gated
     two-sided inverse `invC z hz`;
   - Finite `m x n` complex matrices `CMat m n`, adjoint `adjCM`, sesquilinear inner product
     `innerC`, Hermitian/Skew-Hermitian decomposition `M = hermPart M + skewHermPart M`,
     real-part quadratic form `reQuadForm u M = Re <u, M u>`, complex Cauchy-Young and
     Cauchy-Schwarz inequalities, and strict accretive inverse coercivity
     `Re <w, A^{-1} w> = Re <u, A u> >= alpha ||u||^2 >= (alpha / M_sq) ||w||^2`.

2. **Strict Accretive Schur Preservation, Curved Gauge Perturbation Margin, and Woodbury Inverses
   (Section 2, 7 Public Theorems):**
   - Exact complex block LDU factorization;
   - Skew-adjoint coupling gain `schur_skew_coupling_accretive_gain` (`C = -B^*`, the Euclidean
     Wilson/staggered/RG block-averaging coupling): `S = D + B^* A^{-1} B` satisfies
     `Re <y, S y> = Re <y, D y> + Re <u, A u> >= delta ||y||^2 + alpha ||u||^2`;
   - Full-block accretivity inheritance `schur_full_block_accretive_preservation` via the
     Schur saddle point `x = -A^{-1} B y`;
   - Curved gauge-covariant perturbation margin `schur_curved_perturbation_accretive_margin`
     (`C = -B^* + DeltaC`): `Re <y, S y> >= (delta - beta_Delta^2 / (4 * alpha)) ||y||^2`,
     and general asymmetric off-diagonal budget `schur_general_offdiag_budget_margin`
     `Re <y, S y> >= (delta - beta_C * beta_B / alpha) ||y||^2`;
   - Exact two-sided Woodbury block-matrix inverse `woodbury_block_inverse_two_sided` and
     coarse resolvent identity `(D - C A^{-1} B)^{-1} = D^{-1} + D^{-1} C (A - B D^{-1} C)^{-1} B D^{-1}`
     with isometric RG block-averaging specialization (`cliff40-03` Eqs. (1)-(2)).

3. **Cayley Rational Circle & `4 x 4` Free Antiperiodic Wilson-Dirac Symbol
   (Section 3, 8 Public Theorems):**
   - Constructive rational circle `c(t) = (1 - t^2)/(1 + t^2)`, `s(t) = 2t/(1 + t^2)` with
     `1 + t^2 > 0` (`cayleyDen_pos`), `c(t)^2 + s(t)^2 = 1`, and `1 - c(t) = 2 t^2 / (1 + t^2) > 0`
     for `t != 0`;
   - Lifting of `CliffordMajoranaGW.gamma` to `CMat 4 4` (`gamma_mu^* = gamma_mu`,
     `{gamma_mu, gamma_nu} = 2 delta_{mu,nu} I_4`);
   - Exact normal modulus `D_0(m, t)^* D_0(m, t) = (m^2 + 2(1 + m)(1 - c(t))) I_4`,
     antiperiodic thermal-mode positivity even at `m = 0`, two-sided rational inverse
     `D_0(m, t)^{-1}` with massless identity `hermPart (D_0(0, t)^{-1}) = (1/2) I_4`
     (`cliff40-05` line 141), 4D Wilson-Dirac normal modulus, and Brillouin doubler corner
     separation (`(2 + m) I_4` in 1D and `(8 + m) I_4` at `(pi, pi, pi, pi)` vs IR `m I_4`).

4. **Ratio-`L = 3` Multi-Scale RG Calendar, Reference-Operator Centering, & Signed-Mass Floor
   (Section 4, 7 Public Theorems):**
   - Composed ratio-`3` Schur contact recursion `c_{j+1} = (1 + c_j)/3` closed form
     `c_j = (1 - 3^{-j})/2`, contrast `c_2 = 4/9 != 1/9`, and `j`-fold mass RG semigroup
     `m_j = 3^j m / (1 + c_j 3^j m)`;
   - Multi-scale geometric step-budget sum `sum_{j < N_RG} 3^{-j} = 3(1 - 3^{-N_RG})/2 < 3/2`;
   - Reference-operator centering `D_s - D^{(0)}_{N_RG - s} = R_blk(D_{s+1} - D^{(0)}_{N_RG - s - 1}) + Delta_curv_s`
     with exact UV vanishing on the massless slice (`mu_{N_RG} = 0`, where `D^{(0)}_0(V) = D_W(0; V)`
     is massless) and general massive/critical `B08` (`mu_s != 0`) contracted multiscale
     envelope carrying UV offset `err N_RG >= 0` (`|mu_{N_RG}|`) and relevant-mass forcing
     `c_mu * mu_max` (`PR #279` / `cliff40-17` at `aaa5fba9`);
   - Signed-mass single-step accretive floor `(1 - x/g) h - 2 L x >= h/2` for all
     `0 <= x <= r_1 := h / (4 L + 2 h / g)`.
-/

namespace AccretiveSchurStep

open NovemberMassShooting

/-! ## Internal Constructive `QRat` Helpers -/

private theorem qtwo_mul (x : QRat) : 2 * x = x + x := by
  have e2 : (2 : QRat) = 1 + 1 := by qnum
  rw [e2, qadd_mul, qone_mul]

private theorem qmul_two (x : QRat) : x * 2 = x + x := by
  rw [qmul_comm, qtwo_mul]

private theorem qinv_eq_of_mul_eq_one {a b : QRat} (ha : Ne a 0) (h : a * b = 1) :
    qinv a ha = b := by
  have hm := congrArg (fun z => qinv a ha * z) h
  dsimp only at hm
  rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul, qmul_one] at hm
  exact hm.symm

private theorem qle_total_local (x y : QRat) : x <= y \/ y <= x := by
  by_cases hnn : 0 <= x - y
  . exact Or.inr ((qsub_nonneg_iff x y).mp hnn)
  . apply Or.inl
    have habs : absQ (x - y) = -(x - y) := by unfold absQ; rw [if_neg hnn]
    have hp : x - y <= -(x - y) := by
      have h := (absQ_le_iff.mp (qle_refl (absQ (x - y)))).2
      rw [habs] at h
      exact h
    have hsum : (x - y) + (x - y) <= 0 := by
      have hm := qadd_le_add_right hp (x - y)
      rw [qneg_add_cancel] at hm
      exact hm
    have h2 : 2 * (x - y) <= 0 := by rw [qtwo_mul]; exact hsum
    have hm := qmul_le_mul_of_nonneg_left h2 (by qnum : (0 : QRat) <= mkQ 1 2 (by decide))
    have ec : mkQ 1 2 (by decide) * (2 * (x - y)) = x - y := by
      rw [<- qmul_assoc]
      have e12 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
      rw [e12, qone_mul]
    rw [ec, qmul_zero] at hm
    have hny : 0 <= y - x := by
      have hm2 := qadd_le_add_right hm (y - x)
      have ez : (x - y) + (y - x) = 0 := by
        rw [qsub_eq_add_neg, qsub_eq_add_neg]
        have e : (x + -y) + (y + -x) = (x + -x) + (y + -y) := by qring
        rw [e, qadd_neg_cancel, qadd_neg_cancel, qadd_zero]
      rw [ez, qzero_add] at hm2
      exact hm2
    exact (qsub_nonneg_iff y x).mp hny

private theorem qneg_nonneg_of_nonpos {x : QRat} (hx : x <= 0) : 0 <= -x := by
  have hm := qadd_le_add_right hx (-x)
  rw [qadd_neg_cancel, qzero_add] at hm
  exact hm

private theorem qneg_pos_of_nonpos_ne {x : QRat} (hx : x <= 0) (hne : Ne x 0) : 0 < -x := by
  refine And.intro (qneg_nonneg_of_nonpos hx) ?_
  intro h0
  apply hne
  have hm := congrArg Neg.neg h0
  rw [qneg_zero, qneg_neg] at hm
  exact hm.symm

private theorem qsq_nonneg (x : QRat) : 0 <= x * x := by
  rcases qle_total_local 0 x with hx | hx
  . exact qmul_nonneg hx hx
  . have hp := qmul_nonneg (qneg_nonneg_of_nonpos hx) (qneg_nonneg_of_nonpos hx)
    rw [qneg_mul, qmul_neg, qneg_neg] at hp
    exact hp

private theorem qsq_pos_of_ne_zero {x : QRat} (hne : Ne x 0) : 0 < x * x := by
  rcases qle_total_local 0 x with hx | hx
  . exact qmul_pos (And.intro hx (fun h => hne h.symm)) (And.intro hx (fun h => hne h.symm))
  . have hp := qmul_pos (qneg_pos_of_nonpos_ne hx hne) (qneg_pos_of_nonpos_ne hx hne)
    rw [qneg_mul, qmul_neg, qneg_neg] at hp
    exact hp

private theorem qsq_eq_zero_iff (x : QRat) : x * x = 0 <-> x = 0 := by
  constructor
  . intro h0
    by_cases hx : x = 0
    . exact hx
    . exact False.elim ((qne_of_gt (qsq_pos_of_ne_zero hx)) h0)
  . intro hx; rw [hx, qzero_mul]

private theorem absQ_of_nonneg_local {x : QRat} (hx : 0 <= x) : absQ x = x := by
  unfold absQ; rw [if_pos hx]

private theorem absQ_mul_pos_left {c : QRat} (hc : 0 < c) (x : QRat) :
    absQ (c * x) = c * absQ x := by
  unfold absQ
  by_cases hx : 0 <= x
  . rw [if_pos hx, if_pos (qmul_nonneg (qle_of_lt hc) hx)]
  . rw [if_neg hx]
    rcases qle_total_local x 0 with hxn | hxp
    . have hxne : Ne x 0 := fun h0 => hx (by rw [h0]; exact qle_refl 0)
      have hpos : 0 < c * (-x) := qmul_pos hc (qneg_pos_of_nonpos_ne hxn hxne)
      rw [qmul_neg] at hpos
      have hnle : Not (0 <= c * x) := by
        intro hge
        have hsum := qadd_lt_add_of_le_of_lt hge hpos
        rw [qadd_zero, qadd_neg_cancel] at hsum
        exact hsum.2 rfl
      rw [if_neg hnle, qmul_neg]
    . exact False.elim (hx hxp)

private theorem qadd_eq_zero_of_nonneg {a b : QRat}
    (ha : 0 <= a) (hb : 0 <= b) (hab : a + b = 0) : a = 0 /\ b = 0 := by
  have ha_le0 : a <= 0 := by
    have hm := qadd_le_add_right hb a
    rw [qzero_add, qadd_comm b a, hab] at hm
    exact hm
  have ha0 : a = 0 := qle_antisymm ha_le0 ha
  have hb0 : b = 0 := by rw [ha0, qzero_add] at hab; exact hab
  exact And.intro ha0 hb0

/-! Atomic 4-variable ring identities over `QRat` to keep `QComplex` proofs instantaneous. -/

private theorem qsub_sub_add4 (a b c d : QRat) : (a - b) - (c + d) = (a - c) - (b + d) := by
  apply (qsub_eq_zero_iff _ _).mp
  have e : ((a - b) - (c + d)) - ((a - c) - (b + d))
         = (a - a) + (b - b) + (c - c) + (d - d) := by qring
  rw [e]; simp only [qsub_self, qadd_zero]

private theorem qadd_add_sub4 (a b c d : QRat) : (a + b) + (c - d) = (a + c) + (b - d) := by
  apply (qsub_eq_zero_iff _ _).mp
  have e : ((a + b) + (c - d)) - ((a + c) + (b - d))
         = (a - a) + (b - b) + (c - c) + (d - d) := by qring
  rw [e]; simp only [qsub_self, qadd_zero]

private theorem qsub_add_sub4 (a b c d : QRat) : (a - b) + (c - d) = (a + c) - (b + d) := by
  apply (qsub_eq_zero_iff _ _).mp
  have e : ((a - b) + (c - d)) - ((a + c) - (b + d))
         = (a - a) + (b - b) + (c - c) + (d - d) := by qring
  rw [e]; simp only [qsub_self, qadd_zero]

private theorem qsub_sub_sub4 (a b c d : QRat) : (a - b) - (c - d) = (a - c) - (b - d) := by
  apply (qsub_eq_zero_iff _ _).mp
  have e : ((a - b) - (c - d)) - ((a - c) - (b - d))
         = (a - a) + (b - b) + (c - c) + (d - d) := by qring
  rw [e]; simp only [qsub_self, qadd_zero]

private theorem qbrahma_id (a b c d : QRat) :
    (a * c - b * d) * (a * c - b * d) + (a * d + b * c) * (a * d + b * c)
    = (a * a + b * b) * (c * c + d * d) := by
  rw [qsub_mul, qmul_sub, qmul_sub, qadd_mul, qmul_add, qmul_add,
      qadd_mul (a * a) (b * b), qmul_add (a * a), qmul_add (b * b)]
  have e1 : (a * c) * (a * c) = (a * a) * (c * c) := by qring
  have e2 : (b * d) * (b * d) = (b * b) * (d * d) := by qring
  have e3 : (a * d) * (a * d) = (a * a) * (d * d) := by qring
  have e4 : (b * c) * (b * c) = (b * b) * (c * c) := by qring
  have e5 : (a * c) * (b * d) = (a * d) * (b * c) := by qring
  have e6 : (b * d) * (a * c) = (a * d) * (b * c) := by qring
  have e7 : (b * c) * (a * d) = (a * d) * (b * c) := by qring
  rw [e1, e2, e3, e4, e5, e6, e7]
  have hgen : forall p q r s x : QRat,
      ((p - x) - (x - q)) + ((r + x) + (x + s)) = (p + r) + (s + q) := by
    intro p q r s x
    apply (qsub_eq_zero_iff _ _).mp
    have eq0 : (((p - x) - (x - q)) + ((r + x) + (x + s))) - ((p + r) + (s + q))
             = (p - p) + (q - q) + (r - r) + (s - s) + (x - x) + (x - x) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]
  exact hgen ((a * a) * (c * c)) ((b * b) * (d * d))
             ((a * a) * (d * d)) ((b * b) * (c * c)) ((a * d) * (b * c))

/-! ## Section 1: Constructive `QComplex`, Matrices, Hermitian Split, and Accretive Coercivity -/

/-- Exact constructive complex rationals `Q + i Q` over `NovemberMassShooting.QRat`. -/
structure QComplex where
  re : QRat
  im : QRat
  deriving DecidableEq

def zeroC : QComplex := QComplex.mk 0 0
def oneC  : QComplex := QComplex.mk 1 0
def iC    : QComplex := QComplex.mk 0 1

def ofQ (r : QRat) : QComplex := QComplex.mk r 0

def ofGaussInt (z : CliffordMajoranaGW.GaussInt) : QComplex :=
  QComplex.mk (ofInt z.re) (ofInt z.im)

def addC (z w : QComplex) : QComplex := QComplex.mk (z.re + w.re) (z.im + w.im)
def subC (z w : QComplex) : QComplex := QComplex.mk (z.re - w.re) (z.im - w.im)
def negC (z : QComplex) : QComplex := QComplex.mk (-z.re) (-z.im)
def conjC (z : QComplex) : QComplex := QComplex.mk z.re (-z.im)
def smulC (r : QRat) (z : QComplex) : QComplex := QComplex.mk (r * z.re) (r * z.im)

def mulC (z w : QComplex) : QComplex :=
  QComplex.mk (z.re * w.re - z.im * w.im) (z.re * w.im + z.im * w.re)

def normSqC (z : QComplex) : QRat :=
  z.re * z.re + z.im * z.im

def invC (z : QComplex) (hz : 0 < normSqC z) : QComplex :=
  QComplex.mk (qdiv z.re (normSqC z) (qne_of_gt hz))
              (qdiv (-z.im) (normSqC z) (qne_of_gt hz))

private theorem qcomplex_ext {z w : QComplex} (hre : z.re = w.re) (him : z.im = w.im) :
    z = w := by
  cases z; cases w; dsimp only at hre him; rw [hre, him]

private theorem addC_comm (z w : QComplex) : addC z w = addC w z :=
  qcomplex_ext (qadd_comm z.re w.re) (qadd_comm z.im w.im)

private theorem addC_assoc (u v w : QComplex) :
    addC (addC u v) w = addC u (addC v w) :=
  qcomplex_ext (qadd_assoc u.re v.re w.re) (qadd_assoc u.im v.im w.im)

private theorem zero_addC (z : QComplex) : addC zeroC z = z :=
  qcomplex_ext (qzero_add z.re) (qzero_add z.im)

private theorem addC_zero (z : QComplex) : addC z zeroC = z :=
  qcomplex_ext (qadd_zero z.re) (qadd_zero z.im)

private theorem addC_neg_cancel (z : QComplex) : addC z (negC z) = zeroC :=
  qcomplex_ext (qadd_neg_cancel z.re) (qadd_neg_cancel z.im)

private theorem neg_addC_cancel (z : QComplex) : addC (negC z) z = zeroC :=
  qcomplex_ext (qneg_add_cancel z.re) (qneg_add_cancel z.im)

private theorem subC_eq_add_neg (z w : QComplex) : subC z w = addC z (negC w) :=
  qcomplex_ext (qsub_eq_add_neg z.re w.re) (qsub_eq_add_neg z.im w.im)

private theorem subC_self (z : QComplex) : subC z z = zeroC :=
  qcomplex_ext (qsub_self z.re) (qsub_self z.im)

private theorem negC_neg (z : QComplex) : negC (negC z) = z :=
  qcomplex_ext (qneg_neg z.re) (qneg_neg z.im)

private theorem negC_add (z w : QComplex) : negC (addC z w) = addC (negC z) (negC w) :=
  qcomplex_ext (qneg_add z.re w.re) (qneg_add z.im w.im)

private theorem mulC_comm (z w : QComplex) : mulC z w = mulC w z := by
  apply qcomplex_ext
  . dsimp only [mulC]; rw [qmul_comm z.re w.re, qmul_comm z.im w.im]
  . dsimp only [mulC]; rw [qmul_comm z.re w.im, qmul_comm z.im w.re, qadd_comm]

private theorem mulC_assoc (u v w : QComplex) :
    mulC (mulC u v) w = mulC u (mulC v w) := by
  apply qcomplex_ext
  . dsimp only [mulC]
    rw [qsub_mul, qadd_mul, qmul_sub, qmul_add,
        qmul_assoc, qmul_assoc, qmul_assoc, qmul_assoc,
        qsub_sub_add4, qadd_comm (u.im * (v.im * w.re))]
  . dsimp only [mulC]
    rw [qsub_mul, qadd_mul, qmul_add, qmul_sub,
        qmul_assoc, qmul_assoc, qmul_assoc, qmul_assoc]
    have h4 : forall a b c d : QRat, (a - b) + (c + d) = (a + c) + (d - b) := by
      intro a b c d
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((a - b) + (c + d)) - ((a + c) + (d - b))
               = (a - a) + (b - b) + (c - c) + (d - d) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact h4 _ _ _ _

private theorem one_mulC (z : QComplex) : mulC oneC z = z := by
  apply qcomplex_ext
  . dsimp only [mulC, oneC]; rw [qone_mul, qzero_mul, qsub_eq_add_neg, qneg_zero, qadd_zero]
  . dsimp only [mulC, oneC]; rw [qone_mul, qzero_mul, qadd_zero]

private theorem mulC_one (z : QComplex) : mulC z oneC = z := by
  rw [mulC_comm, one_mulC]

private theorem zero_mulC (z : QComplex) : mulC zeroC z = zeroC := by
  apply qcomplex_ext
  . dsimp only [mulC, zeroC]; rw [qzero_mul, qzero_mul, qsub_self]
  . dsimp only [mulC, zeroC]; rw [qzero_mul, qzero_mul, qadd_zero]

private theorem mulC_zero (z : QComplex) : mulC z zeroC = zeroC := by
  rw [mulC_comm, zero_mulC]

private theorem mulC_add (u v w : QComplex) :
    mulC u (addC v w) = addC (mulC u v) (mulC u w) := by
  apply qcomplex_ext
  . dsimp only [mulC, addC]; rw [qmul_add, qmul_add, qsub_add_sub4]
  . dsimp only [mulC, addC]
    rw [qmul_add, qmul_add]
    have e : forall a b c d : QRat, (a + b) + (c + d) = (a + c) + (b + d) := by
      intro a b c d
      rw [qadd_assoc a b, <- qadd_assoc b c d, qadd_comm b c, qadd_assoc c b d, <- qadd_assoc]
    exact e (u.re * v.im) (u.re * w.im) (u.im * v.re) (u.im * w.re)

private theorem add_mulC (u v w : QComplex) :
    mulC (addC u v) w = addC (mulC u w) (mulC v w) := by
  rw [mulC_comm, mulC_add, mulC_comm w u, mulC_comm w v]

private theorem mulC_neg (z w : QComplex) : mulC z (negC w) = negC (mulC z w) := by
  apply qcomplex_ext
  . dsimp only [mulC, negC]
    rw [qmul_neg, qmul_neg, qsub_eq_add_neg (- (z.re * w.re)), qneg_neg,
        qsub_eq_add_neg (z.re * w.re), qneg_add, qneg_neg]
  . dsimp only [mulC, negC]; rw [qmul_neg, qmul_neg, qneg_add]

private theorem neg_mulC (z w : QComplex) : mulC (negC z) w = negC (mulC z w) := by
  rw [mulC_comm, mulC_neg, mulC_comm]

private theorem mulC_sub (u v w : QComplex) :
    mulC u (subC v w) = subC (mulC u v) (mulC u w) := by
  rw [subC_eq_add_neg, mulC_add, mulC_neg, <- subC_eq_add_neg]

private theorem sub_mulC (u v w : QComplex) :
    mulC (subC u v) w = subC (mulC u w) (mulC v w) := by
  rw [subC_eq_add_neg, add_mulC, neg_mulC, <- subC_eq_add_neg]

private theorem smulC_eq_mul_ofQ (r : QRat) (z : QComplex) :
    smulC r z = mulC (ofQ r) z := by
  apply qcomplex_ext
  . dsimp only [smulC, mulC, ofQ]; rw [qzero_mul, qsub_eq_add_neg, qneg_zero, qadd_zero]
  . dsimp only [smulC, mulC, ofQ]; rw [qzero_mul, qadd_zero]

/-- **Theorem 1:** Conjugation involution, ring homomorphism, and `z^* z = |z|^2` identities
    on `QComplex`. -/
theorem qcomplex_conj_and_normSq_identities (z w : QComplex) :
    conjC (conjC z) = z
    /\ conjC (addC z w) = addC (conjC z) (conjC w)
    /\ conjC (mulC z w) = mulC (conjC w) (conjC z)
    /\ mulC (conjC z) z = ofQ (normSqC z)
    /\ mulC z (conjC z) = ofQ (normSqC z)
    /\ (addC z (conjC z)).re = 2 * z.re
    /\ (addC z (conjC z)).im = 0
    /\ (subC z (conjC z)).re = 0 := by
  refine And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_ ?_))))))
  . exact qcomplex_ext rfl (qneg_neg z.im)
  . exact qcomplex_ext rfl (qneg_add z.im w.im)
  . apply qcomplex_ext
    . dsimp only [conjC, mulC]
      rw [qneg_mul, qmul_neg, qneg_neg, qmul_comm z.re w.re, qmul_comm z.im w.im]
    . dsimp only [conjC, mulC]
      rw [qneg_add, qmul_neg, qneg_mul, qmul_comm w.re z.im, qmul_comm w.im z.re, qadd_comm]
  . apply qcomplex_ext
    . dsimp only [mulC, conjC, ofQ, normSqC]
      rw [qneg_mul, qsub_eq_add_neg, qneg_neg]
    . dsimp only [mulC, conjC, ofQ]
      rw [qneg_mul, qmul_comm z.im z.re, qadd_neg_cancel]
  . rw [mulC_comm]
    apply qcomplex_ext
    . dsimp only [mulC, conjC, ofQ, normSqC]
      rw [qneg_mul, qsub_eq_add_neg, qneg_neg]
    . dsimp only [mulC, conjC, ofQ]
      rw [qneg_mul, qmul_comm z.im z.re, qadd_neg_cancel]
  . dsimp only [addC, conjC]; rw [qtwo_mul]
  . dsimp only [addC, conjC]; exact qadd_neg_cancel z.im
  . dsimp only [subC, conjC]; exact qsub_self z.re

/-- **Theorem 2:** Non-negativity, strict positivity iff nonzero, and Brahmagupta-Fibonacci
    multiplicativity `|z w|^2 = |z|^2 |w|^2` for `normSqC`. -/
theorem qcomplex_normSq_pos_and_multiplicative (z w : QComplex) :
    0 <= normSqC z
    /\ (0 < normSqC z <-> Ne z zeroC)
    /\ normSqC (mulC z w) = normSqC z * normSqC w := by
  refine And.intro ?_ (And.intro ?_ ?_)
  . unfold normSqC
    exact qadd_le_add (qsq_nonneg z.re) (qsq_nonneg z.im)
  . constructor
    . intro hpos hz0
      rw [hz0] at hpos
      unfold normSqC zeroC at hpos
      dsimp only at hpos
      rw [qzero_mul, qadd_zero] at hpos
      exact hpos.2 rfl
    . intro hne
      unfold normSqC
      by_cases hre : z.re = 0
      . have him : Ne z.im 0 := fun him0 => hne (qcomplex_ext hre him0)
        rw [hre, qzero_mul, qzero_add]
        exact qsq_pos_of_ne_zero him
      . exact qadd_lt_add_of_lt_of_le (qsq_pos_of_ne_zero hre) (qsq_nonneg z.im)
  . unfold normSqC mulC
    dsimp only
    exact qbrahma_id z.re z.im w.re w.im

/-- **Theorem 3:** Constructive two-sided complex inverse `invC z hz` and reciprocal norm-squared. -/
theorem qcomplex_inv_two_sided_and_normSq (z : QComplex) (hz : 0 < normSqC z) :
    mulC z (invC z hz) = oneC
    /\ mulC (invC z hz) z = oneC
    /\ (invC z hz).re = qdiv z.re (normSqC z) (qne_of_gt hz)
    /\ normSqC (invC z hz) = qinv (normSqC z) (qne_of_gt hz) := by
  have hmul : mulC z (invC z hz) = oneC := by
    apply qcomplex_ext
    . dsimp only [mulC, invC, oneC]
      unfold qdiv
      rw [<- qmul_assoc z.re z.re, <- qmul_assoc z.im (-z.im), qmul_neg, qneg_mul,
          qsub_eq_add_neg, qneg_neg, <- qadd_mul]
      exact qmul_qinv_cancel (normSqC z) (qne_of_gt hz)
    . dsimp only [mulC, invC, oneC]
      unfold qdiv
      rw [<- qmul_assoc z.re (-z.im), <- qmul_assoc z.im z.re, <- qadd_mul,
          qmul_neg, qmul_comm z.im z.re, qneg_add_cancel, qzero_mul]
  refine And.intro hmul (And.intro ?_ (And.intro rfl ?_))
  . rw [mulC_comm]; exact hmul
  . have hprod := (qcomplex_normSq_pos_and_multiplicative z (invC z hz)).2.2
    rw [hmul] at hprod
    have hone : normSqC oneC = 1 := by
      unfold normSqC oneC; dsimp only; rw [qone_mul, qzero_mul, qadd_zero]
    rw [hone] at hprod
    exact (qinv_eq_of_mul_eq_one (qne_of_gt hz) hprod.symm).symm

/-! ### Finite `QComplex` Vectors, Matrices, Adjoint, and Sesquilinear Quadratic Forms -/

def sumFinQ : {n : Nat} -> (Fin n -> QRat) -> QRat
  | 0, _ => 0
  | n + 1, f =>
      f (Fin.mk 0 (Nat.zero_lt_succ n))
      + sumFinQ (fun i : Fin n => f (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2)))

def sumFinC : {n : Nat} -> (Fin n -> QComplex) -> QComplex
  | 0, _ => zeroC
  | n + 1, f =>
      addC (f (Fin.mk 0 (Nat.zero_lt_succ n)))
           (sumFinC (fun i : Fin n => f (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2))))

private theorem sumFinQ_congr {n : Nat} {f g : Fin n -> QRat}
    (h : forall i : Fin n, f i = g i) : sumFinQ f = sumFinQ g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    dsimp only [sumFinQ]
    rw [h (Fin.mk 0 (Nat.zero_lt_succ n)),
        ih (fun i => h (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2)))]

private theorem sumFinQ_zero (n : Nat) : sumFinQ (fun _ : Fin n => (0 : QRat)) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => dsimp only [sumFinQ]; rw [ih, qadd_zero]

private theorem sumFinQ_add {n : Nat} (f g : Fin n -> QRat) :
    sumFinQ (fun i => f i + g i) = sumFinQ f + sumFinQ g := by
  induction n with
  | zero => dsimp only [sumFinQ]; exact (qadd_zero 0).symm
  | succ n ih =>
    dsimp only [sumFinQ]; rw [ih]
    have e : forall a b c d : QRat, (a + b) + (c + d) = (a + c) + (b + d) := by
      intro a b c d
      rw [qadd_assoc a b, <- qadd_assoc b c d, qadd_comm b c, qadd_assoc c b d, <- qadd_assoc]
    exact (e _ _ _ _).symm

private theorem sumFinQ_smul {n : Nat} (c : QRat) (f : Fin n -> QRat) :
    sumFinQ (fun i => c * f i) = c * sumFinQ f := by
  induction n with
  | zero => dsimp only [sumFinQ]; exact (qmul_zero c).symm
  | succ n ih => dsimp only [sumFinQ]; rw [ih, qmul_add]

private theorem sumFinQ_nonneg {n : Nat} {f : Fin n -> QRat}
    (hf : forall i : Fin n, 0 <= f i) : 0 <= sumFinQ f := by
  induction n with
  | zero => dsimp only [sumFinQ]; exact qle_refl 0
  | succ n ih =>
    dsimp only [sumFinQ]
    exact qadd_le_add (hf (Fin.mk 0 (Nat.zero_lt_succ n)))
      (ih (fun i => hf (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2))))

private theorem sumFinQ_eq_zero_of_nonneg {n : Nat} {f : Fin n -> QRat}
    (hf : forall i : Fin n, 0 <= f i) (h0 : sumFinQ f = 0) :
    forall i : Fin n, f i = 0 := by
  induction n with
  | zero => intro i; exact Fin.elim0 i
  | succ n ih =>
    dsimp only [sumFinQ] at h0
    have htail_nn : 0 <= sumFinQ (fun j : Fin n => f (Fin.mk (j.1 + 1) (Nat.succ_lt_succ j.2))) :=
      sumFinQ_nonneg (fun j => hf (Fin.mk (j.1 + 1) (Nat.succ_lt_succ j.2)))
    have hsp := qadd_eq_zero_of_nonneg (hf (Fin.mk 0 (Nat.zero_lt_succ n))) htail_nn h0
    intro i
    cases i with
    | mk iv hip =>
      cases iv with
      | zero => exact hsp.1
      | succ iv' =>
        exact ih (fun j => hf (Fin.mk (j.1 + 1) (Nat.succ_lt_succ j.2)))
                 hsp.2 (Fin.mk iv' (Nat.lt_of_succ_lt_succ hip))

private theorem sumFinQ_ge_at {n : Nat} {f : Fin n -> QRat}
    (hf : forall i : Fin n, 0 <= f i) (i0 : Fin n) : f i0 <= sumFinQ f := by
  induction n with
  | zero => exact Fin.elim0 i0
  | succ n ih =>
    cases i0 with
    | mk iv hip =>
      cases iv with
      | zero =>
        dsimp only [sumFinQ]
        have htail := sumFinQ_nonneg (fun j : Fin n => hf (Fin.mk (j.1 + 1) (Nat.succ_lt_succ j.2)))
        have hm := qadd_le_add_right htail (f (Fin.mk 0 hip))
        rw [qzero_add, qadd_comm] at hm
        exact hm
      | succ iv' =>
        dsimp only [sumFinQ]
        have htail := ih (fun j => hf (Fin.mk (j.1 + 1) (Nat.succ_lt_succ j.2)))
                         (Fin.mk iv' (Nat.lt_of_succ_lt_succ hip))
        have hm := qadd_le_add (hf (Fin.mk 0 (Nat.zero_lt_succ n))) htail
        rw [qzero_add] at hm
        exact hm

private theorem sumFinC_re {n : Nat} (f : Fin n -> QComplex) :
    (sumFinC f).re = sumFinQ (fun i => (f i).re) := by
  induction n with
  | zero => rfl
  | succ n ih => dsimp only [sumFinC, sumFinQ, addC]; rw [ih]

private theorem sumFinC_im {n : Nat} (f : Fin n -> QComplex) :
    (sumFinC f).im = sumFinQ (fun i => (f i).im) := by
  induction n with
  | zero => rfl
  | succ n ih => dsimp only [sumFinC, sumFinQ, addC]; rw [ih]

private theorem sumFinC_congr {n : Nat} {f g : Fin n -> QComplex}
    (h : forall i : Fin n, f i = g i) : sumFinC f = sumFinC g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    dsimp only [sumFinC]
    rw [h (Fin.mk 0 (Nat.zero_lt_succ n)),
        ih (fun i => h (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2)))]

private theorem sumFinC_zero (n : Nat) : sumFinC (fun _ : Fin n => zeroC) = zeroC := by
  induction n with
  | zero => rfl
  | succ n ih => dsimp only [sumFinC]; rw [ih, addC_zero]

private theorem sumFinC_add {n : Nat} (f g : Fin n -> QComplex) :
    sumFinC (fun i => addC (f i) (g i)) = addC (sumFinC f) (sumFinC g) := by
  apply qcomplex_ext
  . dsimp only [addC]; rw [sumFinC_re, sumFinC_re, sumFinC_re, <- sumFinQ_add]
  . dsimp only [addC]; rw [sumFinC_im, sumFinC_im, sumFinC_im, <- sumFinQ_add]

private theorem sumFinC_neg {n : Nat} (f : Fin n -> QComplex) :
    sumFinC (fun i => negC (f i)) = negC (sumFinC f) := by
  induction n with
  | zero => rfl
  | succ n ih => dsimp only [sumFinC]; rw [ih, negC_add]

private theorem sumFinC_sub {n : Nat} (f g : Fin n -> QComplex) :
    sumFinC (fun i => subC (f i) (g i)) = subC (sumFinC f) (sumFinC g) := by
  have heq : (fun i => subC (f i) (g i)) = (fun i => addC (f i) (negC (g i))) := by
    funext i; exact subC_eq_add_neg (f i) (g i)
  rw [heq, sumFinC_add, sumFinC_neg, <- subC_eq_add_neg]

private theorem sumFinC_conj {n : Nat} (f : Fin n -> QComplex) :
    conjC (sumFinC f) = sumFinC (fun i => conjC (f i)) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    dsimp only [sumFinC]
    rw [(qcomplex_conj_and_normSq_identities _ _).2.1, ih]

private theorem sumFinC_mul_left {n : Nat} (c : QComplex) (f : Fin n -> QComplex) :
    sumFinC (fun i => mulC c (f i)) = mulC c (sumFinC f) := by
  induction n with
  | zero => dsimp only [sumFinC]; exact (mulC_zero c).symm
  | succ n ih => dsimp only [sumFinC]; rw [ih, mulC_add]

private theorem sumFinC_mul_right {n : Nat} (f : Fin n -> QComplex) (c : QComplex) :
    sumFinC (fun i => mulC (f i) c) = mulC (sumFinC f) c := by
  induction n with
  | zero => dsimp only [sumFinC]; exact (zero_mulC c).symm
  | succ n ih => dsimp only [sumFinC]; rw [ih, add_mulC]

private theorem sumFinC_swap {m n : Nat} (f : Fin m -> Fin n -> QComplex) :
    sumFinC (fun i => sumFinC (fun j => f i j))
    = sumFinC (fun j => sumFinC (fun i => f i j)) := by
  induction m with
  | zero =>
    dsimp only [sumFinC]
    exact (sumFinC_zero n).symm
  | succ m ih =>
    dsimp only [sumFinC]
    rw [ih, <- sumFinC_add]

private theorem sumFinC_delta_left {n : Nat} (i : Fin n) (f : Fin n -> QComplex) :
    sumFinC (fun k => mulC (if i = k then oneC else zeroC) (f k)) = f i := by
  induction n with
  | zero => exact Fin.elim0 i
  | succ n ih =>
    cases i with
    | mk iv hip =>
      cases iv with
      | zero =>
        dsimp only [sumFinC]
        have h0 : (Fin.mk 0 hip : Fin (n + 1)) = Fin.mk 0 (Nat.zero_lt_succ n) := rfl
        rw [if_pos h0, one_mulC]
        have htail : sumFinC (fun k : Fin n =>
            mulC (if (Fin.mk 0 hip : Fin (n + 1)) = Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2) then oneC else zeroC)
                 (f (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2)))) = zeroC := by
          rw [sumFinC_congr (g := fun _ => zeroC)]
          . exact sumFinC_zero n
          . intro k
            have hne : Ne (Fin.mk 0 hip : Fin (n + 1)) (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2)) := by
              intro he; cases he
            rw [if_neg hne, zero_mulC]
        rw [htail, addC_zero]
      | succ iv' =>
        dsimp only [sumFinC]
        have hne0 : Ne (Fin.mk (iv' + 1) hip : Fin (n + 1)) (Fin.mk 0 (Nat.zero_lt_succ n)) := by
          intro he; cases he
        rw [if_neg hne0, zero_mulC, zero_addC]
        have heq_tail : (fun k : Fin n =>
            mulC (if (Fin.mk (iv' + 1) hip : Fin (n + 1)) = Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2) then oneC else zeroC)
                 (f (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2))))
          = (fun k : Fin n =>
            mulC (if (Fin.mk iv' (Nat.lt_of_succ_lt_succ hip) : Fin n) = k then oneC else zeroC)
                 (f (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2)))) := by
          funext k
          by_cases hk : (Fin.mk iv' (Nat.lt_of_succ_lt_succ hip) : Fin n) = k
          . have hk' : (Fin.mk (iv' + 1) hip : Fin (n + 1)) = Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2) := by
              cases k with
              | mk kv hkp =>
                have hv : iv' = kv := congrArg Fin.val hk
                subst hv; rfl
            rw [if_pos hk, if_pos hk']
          . have hk' : Ne (Fin.mk (iv' + 1) hip : Fin (n + 1)) (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2)) := by
              intro he
              apply hk
              cases k with
              | mk kv hkp =>
                have hv : iv' + 1 = kv + 1 := congrArg Fin.val he
                have hv' : iv' = kv := Nat.succ.inj hv
                subst hv'; rfl
            rw [if_neg hk, if_neg hk']
        rw [sumFinC_congr (fun k => congrFun heq_tail k)]
        exact ih (Fin.mk iv' (Nat.lt_of_succ_lt_succ hip))
                 (fun k => f (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2)))

private theorem sumFinC_delta_right {n : Nat} (f : Fin n -> QComplex) (j : Fin n) :
    sumFinC (fun k => mulC (f k) (if k = j then oneC else zeroC)) = f j := by
  have heq : (fun k => mulC (f k) (if k = j then oneC else zeroC))
           = (fun k => mulC (if j = k then oneC else zeroC) (f k)) := by
    funext k
    rw [mulC_comm]
    by_cases hkj : k = j
    . subst hkj; simp only [ite_true]
    . have hjk : Ne j k := fun h => hkj h.symm
      rw [if_neg hkj, if_neg hjk]
  rw [sumFinC_congr (fun k => congrFun heq k)]
  exact sumFinC_delta_left j f

abbrev CVec (n : Nat) := Fin n -> QComplex
abbrev CMat (m n : Nat) := Fin m -> Fin n -> QComplex

def zeroCV (n : Nat) : CVec n := fun _ => zeroC
def addCV {n : Nat} (u v : CVec n) : CVec n := fun i => addC (u i) (v i)
def subCV {n : Nat} (u v : CVec n) : CVec n := fun i => subC (u i) (v i)
def negCV {n : Nat} (u : CVec n) : CVec n := fun i => negC (u i)
def smulCV {n : Nat} (r : QRat) (u : CVec n) : CVec n := fun i => smulC r (u i)
def smulCCV {n : Nat} (c : QComplex) (u : CVec n) : CVec n := fun i => mulC c (u i)

def zeroCM (m n : Nat) : CMat m n := fun _ _ => zeroC
def idCM (n : Nat) : CMat n n := fun i j => if i = j then oneC else zeroC
def addCM {m n : Nat} (A B : CMat m n) : CMat m n := fun i j => addC (A i j) (B i j)
def subCM {m n : Nat} (A B : CMat m n) : CMat m n := fun i j => subC (A i j) (B i j)
def negCM {m n : Nat} (A : CMat m n) : CMat m n := fun i j => negC (A i j)
def smulCM {m n : Nat} (r : QRat) (A : CMat m n) : CMat m n := fun i j => smulC r (A i j)
def smulCCM {m n : Nat} (c : QComplex) (A : CMat m n) : CMat m n := fun i j => mulC c (A i j)
def adjCM {m n : Nat} (A : CMat m n) : CMat n m := fun i j => conjC (A j i)

def mulCM {m k n : Nat} (A : CMat m k) (B : CMat k n) : CMat m n :=
  fun i j => sumFinC (fun l => mulC (A i l) (B l j))

def applyCM {m n : Nat} (M : CMat m n) (x : CVec n) : CVec m :=
  fun i => sumFinC (fun j => mulC (M i j) (x j))

/-- Sesquilinear inner product `<u, v> = sum_i conj(u_i) * v_i` (conjugate-linear in `u`,
    linear in `v`). -/
def innerC {n : Nat} (u v : CVec n) : QComplex :=
  sumFinC (fun i => mulC (conjC (u i)) (v i))

def vecNormSq {n : Nat} (u : CVec n) : QRat :=
  sumFinQ (fun i => normSqC (u i))

def reQuadForm {n : Nat} (u : CVec n) (M : CMat n n) : QRat :=
  (innerC u (applyCM M u)).re

def hermPart {n : Nat} (M : CMat n n) : CMat n n :=
  smulCM (mkQ 1 2 (by decide)) (addCM M (adjCM M))

def skewHermPart {n : Nat} (M : CMat n n) : CMat n n :=
  smulCM (mkQ 1 2 (by decide)) (subCM M (adjCM M))

private theorem addCM_comm {m n : Nat} (A B : CMat m n) : addCM A B = addCM B A := by
  funext i j; exact addC_comm (A i j) (B i j)

private theorem addCM_assoc {m n : Nat} (A B C : CMat m n) :
    addCM (addCM A B) C = addCM A (addCM B C) := by
  funext i j; exact addC_assoc (A i j) (B i j) (C i j)

private theorem addCM_zero {m n : Nat} (A : CMat m n) : addCM A (zeroCM m n) = A := by
  funext i j; exact addC_zero (A i j)

private theorem zero_addCM {m n : Nat} (A : CMat m n) : addCM (zeroCM m n) A = A := by
  funext i j; exact zero_addC (A i j)

private theorem addCM_neg_cancel {m n : Nat} (A : CMat m n) : addCM A (negCM A) = zeroCM m n := by
  funext i j; exact addC_neg_cancel (A i j)

private theorem subCM_eq_add_neg {m n : Nat} (A B : CMat m n) :
    subCM A B = addCM A (negCM B) := by
  funext i j; exact subC_eq_add_neg (A i j) (B i j)

private theorem subCM_self {m n : Nat} (A : CMat m n) : subCM A A = zeroCM m n := by
  funext i j; exact subC_self (A i j)

private theorem negCM_neg {m n : Nat} (A : CMat m n) : negCM (negCM A) = A := by
  funext i j; exact negC_neg (A i j)

private theorem mulCM_assoc {a b c d : Nat} (A : CMat a b) (B : CMat b c) (C : CMat c d) :
    mulCM (mulCM A B) C = mulCM A (mulCM B C) := by
  funext i l
  dsimp only [mulCM]
  have hL : (fun k => mulC (sumFinC (fun j => mulC (A i j) (B j k))) (C k l))
          = (fun k => sumFinC (fun j => mulC (mulC (A i j) (B j k)) (C k l))) := by
    funext k; exact (sumFinC_mul_right _ _).symm
  have hR : (fun j => mulC (A i j) (sumFinC (fun k => mulC (B j k) (C k l))))
          = (fun j => sumFinC (fun k => mulC (A i j) (mulC (B j k) (C k l)))) := by
    funext j; exact (sumFinC_mul_left _ _).symm
  rw [sumFinC_congr (fun k => congrFun hL k),
      sumFinC_congr (fun j => congrFun hR j),
      sumFinC_swap]
  exact sumFinC_congr (fun j => sumFinC_congr (fun k => mulC_assoc _ _ _))

private theorem mulCM_id_left {m n : Nat} (A : CMat m n) : mulCM (idCM m) A = A := by
  funext i j; exact sumFinC_delta_left i (fun k => A k j)

private theorem mulCM_id_right {m n : Nat} (A : CMat m n) : mulCM A (idCM n) = A := by
  funext i j; exact sumFinC_delta_right (fun k => A i k) j

private theorem mulCM_zero_left {m k n : Nat} (B : CMat k n) :
    mulCM (zeroCM m k) B = zeroCM m n := by
  funext i j; dsimp only [mulCM, zeroCM]
  rw [sumFinC_congr (fun l => zero_mulC (B l j))]; exact sumFinC_zero k

private theorem mulCM_zero_right {m k n : Nat} (A : CMat m k) :
    mulCM A (zeroCM k n) = zeroCM m n := by
  funext i j; dsimp only [mulCM, zeroCM]
  rw [sumFinC_congr (fun l => mulC_zero (A i l))]; exact sumFinC_zero k

private theorem mulCM_add_right {m k n : Nat} (A : CMat m k) (B C : CMat k n) :
    mulCM A (addCM B C) = addCM (mulCM A B) (mulCM A C) := by
  funext i j; dsimp only [mulCM, addCM]
  rw [sumFinC_congr (fun l => mulC_add (A i l) (B l j) (C l j)), sumFinC_add]

private theorem mulCM_add_left {m k n : Nat} (A B : CMat m k) (C : CMat k n) :
    mulCM (addCM A B) C = addCM (mulCM A C) (mulCM B C) := by
  funext i j; dsimp only [mulCM, addCM]
  rw [sumFinC_congr (fun l => add_mulC (A i l) (B i l) (C l j)), sumFinC_add]

private theorem mulCM_neg_right {m k n : Nat} (A : CMat m k) (B : CMat k n) :
    mulCM A (negCM B) = negCM (mulCM A B) := by
  funext i j; dsimp only [mulCM, negCM]
  rw [sumFinC_congr (fun l => mulC_neg (A i l) (B l j)), sumFinC_neg]

private theorem mulCM_neg_left {m k n : Nat} (A : CMat m k) (B : CMat k n) :
    mulCM (negCM A) B = negCM (mulCM A B) := by
  funext i j; dsimp only [mulCM, negCM]
  rw [sumFinC_congr (fun l => neg_mulC (A i l) (B l j)), sumFinC_neg]

private theorem mulCM_sub_right {m k n : Nat} (A : CMat m k) (B C : CMat k n) :
    mulCM A (subCM B C) = subCM (mulCM A B) (mulCM A C) := by
  rw [subCM_eq_add_neg, mulCM_add_right, mulCM_neg_right, <- subCM_eq_add_neg]

private theorem mulCM_sub_left {m k n : Nat} (A B : CMat m k) (C : CMat k n) :
    mulCM (subCM A B) C = subCM (mulCM A C) (mulCM B C) := by
  rw [subCM_eq_add_neg, mulCM_add_left, mulCM_neg_left, <- subCM_eq_add_neg]

private theorem applyCM_mul {a b c : Nat} (A : CMat a b) (B : CMat b c) (x : CVec c) :
    applyCM (mulCM A B) x = applyCM A (applyCM B x) := by
  funext i
  dsimp only [applyCM, mulCM]
  have hL : (fun k => mulC (sumFinC (fun j => mulC (A i j) (B j k))) (x k))
          = (fun k => sumFinC (fun j => mulC (mulC (A i j) (B j k)) (x k))) := by
    funext k; exact (sumFinC_mul_right _ _).symm
  have hR : (fun j => mulC (A i j) (sumFinC (fun k => mulC (B j k) (x k))))
          = (fun j => sumFinC (fun k => mulC (A i j) (mulC (B j k) (x k)))) := by
    funext j; exact (sumFinC_mul_left _ _).symm
  rw [sumFinC_congr (fun k => congrFun hL k),
      sumFinC_congr (fun j => congrFun hR j),
      sumFinC_swap]
  exact sumFinC_congr (fun j => sumFinC_congr (fun k => mulC_assoc _ _ _))

private theorem applyCM_id {n : Nat} (x : CVec n) : applyCM (idCM n) x = x := by
  funext i; exact sumFinC_delta_left i x

private theorem applyCM_add_mat {m n : Nat} (A B : CMat m n) (x : CVec n) :
    applyCM (addCM A B) x = addCV (applyCM A x) (applyCM B x) := by
  funext i; dsimp only [applyCM, addCM, addCV]
  rw [sumFinC_congr (fun j => add_mulC (A i j) (B i j) (x j)), sumFinC_add]

private theorem applyCM_sub_mat {m n : Nat} (A B : CMat m n) (x : CVec n) :
    applyCM (subCM A B) x = subCV (applyCM A x) (applyCM B x) := by
  funext i; dsimp only [applyCM, subCM, subCV]
  rw [sumFinC_congr (fun j => sub_mulC (A i j) (B i j) (x j)), sumFinC_sub]

private theorem applyCM_neg_mat {m n : Nat} (A : CMat m n) (x : CVec n) :
    applyCM (negCM A) x = negCV (applyCM A x) := by
  funext i; dsimp only [applyCM, negCM, negCV]
  rw [sumFinC_congr (fun j => neg_mulC (A i j) (x j)), sumFinC_neg]

private theorem applyCM_add_vec {m n : Nat} (A : CMat m n) (x y : CVec n) :
    applyCM A (addCV x y) = addCV (applyCM A x) (applyCM A y) := by
  funext i; dsimp only [applyCM, addCV]
  rw [sumFinC_congr (fun j => mulC_add (A i j) (x j) (y j)), sumFinC_add]

private theorem applyCM_neg_vec {m n : Nat} (A : CMat m n) (x : CVec n) :
    applyCM A (negCV x) = negCV (applyCM A x) := by
  funext i; dsimp only [applyCM, negCV]
  rw [sumFinC_congr (fun j => mulC_neg (A i j) (x j)), sumFinC_neg]

private theorem innerC_add_right {n : Nat} (u v w : CVec n) :
    innerC u (addCV v w) = addC (innerC u v) (innerC u w) := by
  dsimp only [innerC, addCV]
  rw [sumFinC_congr (fun i => mulC_add (conjC (u i)) (v i) (w i)), sumFinC_add]

private theorem innerC_sub_right {n : Nat} (u v w : CVec n) :
    innerC u (subCV v w) = subC (innerC u v) (innerC u w) := by
  dsimp only [innerC, subCV]
  rw [sumFinC_congr (fun i => mulC_sub (conjC (u i)) (v i) (w i)), sumFinC_sub]

private theorem innerC_neg_right {n : Nat} (u v : CVec n) :
    innerC u (negCV v) = negC (innerC u v) := by
  dsimp only [innerC, negCV]
  rw [sumFinC_congr (fun i => mulC_neg (conjC (u i)) (v i)), sumFinC_neg]

private theorem innerC_add_left {n : Nat} (u v w : CVec n) :
    innerC (addCV u v) w = addC (innerC u w) (innerC v w) := by
  dsimp only [innerC, addCV]
  have hc : forall i : Fin n,
      mulC (conjC (addC (u i) (v i))) (w i)
      = addC (mulC (conjC (u i)) (w i)) (mulC (conjC (v i)) (w i)) := by
    intro i
    rw [(qcomplex_conj_and_normSq_identities (u i) (v i)).2.1, add_mulC]
  rw [sumFinC_congr hc, sumFinC_add]

private theorem innerC_zero_left {n : Nat} (v : CVec n) :
    innerC (zeroCV n) v = zeroC := by
  dsimp only [innerC, zeroCV]
  have hc : forall i : Fin n, mulC (conjC zeroC) (v i) = zeroC := by
    intro i
    have hcz : conjC zeroC = zeroC := qcomplex_ext rfl qneg_zero
    rw [hcz, zero_mulC]
  rw [sumFinC_congr hc, sumFinC_zero]

private theorem innerC_zero_right {n : Nat} (u : CVec n) :
    innerC u (zeroCV n) = zeroC := by
  dsimp only [innerC, zeroCV]
  rw [sumFinC_congr (fun i => mulC_zero (conjC (u i))), sumFinC_zero]

/-- **Theorem 4:** Adjoint transpose relation `<u, M v> = <M^* u, v>`, conjugate symmetry,
    and positive-definiteness of `vecNormSq`. -/
theorem innerC_adjoint_and_vecNormSq_pos {m n : Nat}
    (M : CMat m n) (u : CVec m) (v : CVec n) :
    innerC u (applyCM M v) = innerC (applyCM (adjCM M) u) v
    /\ innerC u ( zeroCV m ) = zeroC
    /\ conjC (innerC v v) = innerC v v
    /\ innerC v v = ofQ (vecNormSq v)
    /\ 0 <= vecNormSq v
    /\ (0 < vecNormSq v <-> Exists (fun j : Fin n => Ne (v j) zeroC)) := by
  have hadj : innerC u (applyCM M v) = innerC (applyCM (adjCM M) u) v := by
    dsimp only [innerC, applyCM, adjCM]
    have hL : (fun i : Fin m => mulC (conjC (u i)) (sumFinC (fun j => mulC (M i j) (v j))))
            = (fun i : Fin m => sumFinC (fun j => mulC (conjC (u i)) (mulC (M i j) (v j)))) := by
      funext i; exact (sumFinC_mul_left _ _).symm
    have hR : (fun j : Fin n => mulC (conjC (sumFinC (fun i => mulC (conjC (M i j)) (u i)))) (v j))
            = (fun j : Fin n => sumFinC (fun i => mulC (conjC (u i)) (mulC (M i j) (v j)))) := by
      funext j
      rw [sumFinC_conj, <- sumFinC_mul_right]
      apply sumFinC_congr
      intro i
      have hid := qcomplex_conj_and_normSq_identities (conjC (M i j)) (u i)
      rw [hid.2.2.1, (qcomplex_conj_and_normSq_identities (M i j) zeroC).1, mulC_assoc]
    rw [sumFinC_congr (fun i => congrFun hL i),
        sumFinC_congr (fun j => congrFun hR j),
        sumFinC_swap]
  have hself : innerC v v = ofQ (vecNormSq v) := by
    dsimp only [innerC, vecNormSq]
    rw [sumFinC_congr (fun j => (qcomplex_conj_and_normSq_identities (v j) zeroC).2.2.2.1)]
    apply qcomplex_ext
    . rw [sumFinC_re]; rfl
    . rw [sumFinC_im]; dsimp only [ofQ]; exact sumFinQ_zero n
  have hconj_self : conjC (innerC v v) = innerC v v := by
    rw [hself]; exact qcomplex_ext rfl qneg_zero
  have hnn : 0 <= vecNormSq v :=
    sumFinQ_nonneg (fun j => (qcomplex_normSq_pos_and_multiplicative (v j) zeroC).1)
  have hex_of_pos : forall {k : Nat} (w : CVec k),
      0 < vecNormSq w -> Exists (fun j : Fin k => Ne (w j) zeroC) := by
    intro k
    induction k with
    | zero =>
      intro w hw
      unfold vecNormSq sumFinQ at hw
      exact False.elim (hw.2 rfl)
    | succ k ihk =>
      intro w hw
      by_cases hw0 : w (Fin.mk 0 (Nat.zero_lt_succ k)) = zeroC
      . dsimp only [vecNormSq, sumFinQ] at hw
        have hz : normSqC (w (Fin.mk 0 (Nat.zero_lt_succ k))) = 0 := by
          rw [hw0]; unfold normSqC zeroC; dsimp only; rw [qzero_mul, qadd_zero]
        rw [hz, qzero_add] at hw
        cases ihk (fun j : Fin k => w (Fin.mk (j.1 + 1) (Nat.succ_lt_succ j.2))) hw with
        | intro j' hj' =>
          exact Exists.intro (Fin.mk (j'.1 + 1) (Nat.succ_lt_succ j'.2)) hj'
      . exact Exists.intro (Fin.mk 0 (Nat.zero_lt_succ k)) hw0
  refine And.intro hadj (And.intro (innerC_zero_right u) (And.intro hconj_self
    (And.intro hself (And.intro hnn ?_))))
  constructor
  . exact hex_of_pos v
  . intro hex
    cases hex with
    | intro j0 hj0 =>
      have hj_pos : 0 < normSqC (v j0) :=
        (qcomplex_normSq_pos_and_multiplicative (v j0) zeroC).2.1.mpr hj0
      have hle := sumFinQ_ge_at
        (fun j => (qcomplex_normSq_pos_and_multiplicative (v j) zeroC).1) j0
      exact qlt_of_lt_of_le hj_pos hle

private theorem innerC_conj_symm {n : Nat} (u v : CVec n) :
    conjC (innerC u v) = innerC v u := by
  dsimp only [innerC]
  rw [sumFinC_conj]
  apply sumFinC_congr
  intro i
  rw [(qcomplex_conj_and_normSq_identities (conjC (u i)) (v i)).2.2.1,
      (qcomplex_conj_and_normSq_identities (u i) zeroC).1]

/-- **Theorem 5:** Canonical Hermitian / skew-Hermitian decomposition `M = H + K` on `CMat n n`
    with `H^* = H`, `K^* = -K`, and uniqueness. -/
theorem hermitian_skewHermitian_matrix_decomposition {n : Nat} (M : CMat n n) :
    addCM (hermPart M) (skewHermPart M) = M
    /\ adjCM (hermPart M) = hermPart M
    /\ adjCM (skewHermPart M) = negCM (skewHermPart M)
    /\ (forall H K : CMat n n,
          addCM H K = M -> adjCM H = H -> adjCM K = negCM K ->
          H = hermPart M /\ K = skewHermPart M) := by
  have hhalf_sum : forall a b : QRat,
      mkQ 1 2 (by decide) * (a + b) + mkQ 1 2 (by decide) * (a - b) = a := by
    intro a b
    rw [<- qmul_add]
    have eab : (a + b) + (a - b) = 2 * a := by
      rw [qtwo_mul]
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((a + b) + (a - b)) - (a + a) = (a - a) + (a - a) + (b - b) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [eab, <- qmul_assoc]
    have eh2 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
    rw [eh2, qone_mul]
  have hsum : addCM (hermPart M) (skewHermPart M) = M := by
    funext i j
    dsimp only [addCM, hermPart, skewHermPart, smulCM, smulC, addC, subC]
    exact qcomplex_ext (hhalf_sum _ _) (hhalf_sum _ _)
  have hadjH : adjCM (hermPart M) = hermPart M := by
    funext i j
    dsimp only [adjCM, hermPart, smulCM, smulC, addCM, addC, conjC]
    apply qcomplex_ext
    . dsimp only; rw [qadd_comm]
    . dsimp only; rw [<- qmul_neg, qneg_add, qneg_neg, qadd_comm]
  have hadjK : adjCM (skewHermPart M) = negCM (skewHermPart M) := by
    funext i j
    dsimp only [adjCM, skewHermPart, negCM, smulCM, smulC, subCM, subC, conjC]
    have h1 : forall a b : QRat, mkQ 1 2 (by decide) * (b - a) = -(mkQ 1 2 (by decide) * (a - b)) := by
      intro a b
      rw [<- qmul_neg]
      congr 1
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : (b - a) - (-(a - b)) = (a - a) + (b - b) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    have h2 : forall a b : QRat,
        -(mkQ 1 2 (by decide) * (b - (-a))) = -(mkQ 1 2 (by decide) * (a - (-b))) := by
      intro a b
      congr 2
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : (b - (-a)) - (a - (-b)) = (a - a) + (b - b) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact qcomplex_ext (h1 _ _) (h2 _ _)
  refine And.intro hsum (And.intro hadjH (And.intro hadjK ?_))
  intro H K hHK hH hK
  have hadjM : adjCM M = subCM H K := by
    have hm : adjCM (addCM H K) = adjCM M := congrArg adjCM hHK
    have hexp : adjCM (addCM H K) = addCM (adjCM H) (adjCM K) := by
      funext i j; exact (qcomplex_conj_and_normSq_identities (H j i) (K j i)).2.1
    rw [hexp, hH, hK, <- subCM_eq_add_neg] at hm
    exact hm.symm
  constructor
  . funext i j
    have h1 : (addCM M (adjCM M)) i j = addC (addC (H i j) (K i j)) (subC (H i j) (K i j)) := by
      rw [hadjM, <- hHK]; rfl
    dsimp only [hermPart, smulCM]
    rw [h1]
    dsimp only [smulC, addC, subC]
    have hcancel : forall a b : QRat, mkQ 1 2 (by decide) * ((a + b) + (a - b)) = a := by
      intro a b
      rw [qmul_add]; exact hhalf_sum a b
    exact (qcomplex_ext (hcancel _ _) (hcancel _ _)).symm
  . funext i j
    have h1 : (subCM M (adjCM M)) i j = subC (addC (H i j) (K i j)) (subC (H i j) (K i j)) := by
      rw [hadjM, <- hHK]; rfl
    dsimp only [skewHermPart, smulCM]
    rw [h1]
    dsimp only [smulC, addC, subC]
    have hcancel : forall a b : QRat, mkQ 1 2 (by decide) * ((a + b) - (a - b)) = b := by
      intro a b
      have e : (a + b) - (a - b) = 2 * b := by
        rw [qtwo_mul]
        apply (qsub_eq_zero_iff _ _).mp
        have eq0 : ((a + b) - (a - b)) - (b + b) = (a - a) + (b - b) + (b - b) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      rw [e, <- qmul_assoc]
      have eh2 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
      rw [eh2, qone_mul]
    exact (qcomplex_ext (hcancel _ _) (hcancel _ _)).symm

/-- **Theorem 6:** `reQuadForm u M` depends solely on `hermPart M`, while `skewHermPart M`
    has identically zero real quadratic form and `hermPart M` has identically zero imaginary
    quadratic form. -/
theorem reQuadForm_hermitian_projection_and_skew_vanishing {n : Nat}
    (u : CVec n) (M : CMat n n) :
    (innerC u (applyCM (hermPart M) u)).im = 0
    /\ (innerC u (applyCM (skewHermPart M) u)).re = 0
    /\ reQuadForm u M = reQuadForm u (hermPart M)
    /\ reQuadForm u M
       = mkQ 1 2 (by decide) * ((innerC u (applyCM M u)).re + (innerC (applyCM M u) u).re) := by
  have hsmul_inner : forall (r : QRat) (A : CMat n n),
      innerC u (applyCM (smulCM r A) u) = smulC r (innerC u (applyCM A u)) := by
    intro r A
    have happ : applyCM (smulCM r A) u = fun i => mulC (ofQ r) (applyCM A u i) := by
      funext i
      dsimp only [applyCM, smulCM]
      rw [<- sumFinC_mul_left]
      apply sumFinC_congr
      intro j
      rw [smulC_eq_mul_ofQ, mulC_assoc]
    rw [happ]
    dsimp only [innerC]
    have hpull : (fun i => mulC (conjC (u i)) (mulC (ofQ r) (applyCM A u i)))
               = (fun i => mulC (ofQ r) (mulC (conjC (u i)) (applyCM A u i))) := by
      funext i
      rw [<- mulC_assoc, mulC_comm (conjC (u i)) (ofQ r), mulC_assoc]
    rw [sumFinC_congr (fun i => congrFun hpull i), sumFinC_mul_left, <- smulC_eq_mul_ofQ]
  have hadj_q : innerC u (applyCM (adjCM M) u) = conjC (innerC u (applyCM M u)) := by
    have h1 := (innerC_adjoint_and_vecNormSq_pos M u u).1
    have hadj2 : adjCM (adjCM M) = M := by
      funext i j; exact (qcomplex_conj_and_normSq_identities (M i j) zeroC).1
    have h1' := (innerC_adjoint_and_vecNormSq_pos (adjCM M) u u).1
    rw [hadj2] at h1'
    rw [h1', <- innerC_conj_symm]
  let z := innerC u (applyCM M u)
  have hH_val : innerC u (applyCM (hermPart M) u) = smulC (mkQ 1 2 (by decide)) (addC z (conjC z)) := by
    unfold hermPart
    rw [hsmul_inner, applyCM_add_mat, innerC_add_right, hadj_q]
  have hK_val : innerC u (applyCM (skewHermPart M) u) = smulC (mkQ 1 2 (by decide)) (subC z (conjC z)) := by
    unfold skewHermPart
    rw [hsmul_inner, applyCM_sub_mat, innerC_sub_right, hadj_q]
  have himH : (innerC u (applyCM (hermPart M) u)).im = 0 := by
    rw [hH_val]; dsimp only [smulC]
    rw [(qcomplex_conj_and_normSq_identities z zeroC).2.2.2.2.2.2.1, qmul_zero]
  have hreK : (innerC u (applyCM (skewHermPart M) u)).re = 0 := by
    rw [hK_val]; dsimp only [smulC]
    rw [(qcomplex_conj_and_normSq_identities z zeroC).2.2.2.2.2.2.2, qmul_zero]
  have hreM : reQuadForm u M = reQuadForm u (hermPart M) := by
    unfold reQuadForm
    have hdecomp := (hermitian_skewHermitian_matrix_decomposition M).1
    conv => lhs; rw [<- hdecomp]
    rw [applyCM_add_mat, innerC_add_right]
    dsimp only [addC]
    rw [hreK, qadd_zero]
  refine And.intro himH (And.intro hreK (And.intro hreM ?_))
  unfold reQuadForm
  have hconj_re : (innerC (applyCM M u) u).re = z.re := by
    rw [<- innerC_conj_symm u (applyCM M u)]; rfl
  rw [hconj_re, <- qtwo_mul z.re, <- qmul_assoc]
  have eh2 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
  rw [eh2, qone_mul]

private theorem vecNormSq_linear_combo {n : Nat} (a : QRat) (u v : CVec n) :
    vecNormSq (addCV (smulCV a u) v)
    = (a * a) * vecNormSq u + 2 * a * (innerC u v).re + vecNormSq v := by
  have hpt : forall i : Fin n,
      normSqC (addC (smulC a (u i)) (v i))
      = ((a * a) * normSqC (u i) + (2 * a) * (mulC (conjC (u i)) (v i)).re) + normSqC (v i) := by
    intro i
    let ur := (u i).re; let ui := (u i).im; let vr := (v i).re; let vi := (v i).im
    change (a * ur + vr) * (a * ur + vr) + (a * ui + vi) * (a * ui + vi)
         = ((a * a) * (ur * ur + ui * ui) + (2 * a) * (ur * vr - (-ui) * vi)) + (vr * vr + vi * vi)
    rw [qneg_mul, qsub_eq_add_neg (ur * vr), qneg_neg]
    have hsq : forall r x y : QRat,
        (r * x + y) * (r * x + y) = (r * r) * (x * x) + (2 * r) * (x * y) + y * y := by
      intro r x y
      rw [qadd_mul, qmul_add, qmul_add, qtwo_mul, qadd_mul]
      have e1 : (r * x) * (r * x) = (r * r) * (x * x) := by qring
      have e2 : (r * x) * y = r * (x * y) := by qring
      have e3 : y * (r * x) = r * (x * y) := by qring
      rw [e1, e2, e3]
      let A := (r * r) * (x * x); let B := r * (x * y); let C := y * y
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((A + B) + (B + C)) - ((A + (B + B)) + C)
               = (A - A) + (B - B) + (B - B) + (C - C) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [hsq a ur vr, hsq a ui vi, qmul_add (a * a), qmul_add (2 * a)]
    let P1 := (a * a) * (ur * ur); let P2 := (a * a) * (ui * ui)
    let Q1 := (2 * a) * (ur * vr); let Q2 := (2 * a) * (ui * vi)
    let R1 := vr * vr; let R2 := vi * vi
    have h6 : forall p1 q1 r1 p2 q2 r2 : QRat,
        ((p1 + q1 + r1) + (p2 + q2 + r2)) - (((p1 + p2) + (q1 + q2)) + (r1 + r2)) = 0 := by
      intro p1 q1 r1 p2 q2 r2
      have eq0 : ((p1 + q1 + r1) + (p2 + q2 + r2)) - (((p1 + p2) + (q1 + q2)) + (r1 + r2))
               = (p1 - p1) + (p2 - p2) + (q1 - q1) + (q2 - q2) + (r1 - r1) + (r2 - r2) := by
        qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact (qsub_eq_zero_iff _ _).mp (h6 P1 Q1 R1 P2 Q2 R2)
  unfold vecNormSq addCV smulCV innerC
  rw [sumFinQ_congr hpt, sumFinQ_add, sumFinQ_add, sumFinQ_smul, sumFinQ_smul, sumFinC_re]

/-- **Theorem 7:** Constructive complex Cauchy-Young and Cauchy-Schwarz inequalities over
    `CVec n` (requiring zero square roots). -/
theorem cauchy_young_complex_inner_bound {n : Nat} (u v : CVec n) :
    (forall (eps : QRat) (heps : 0 < eps),
      2 * absQ ((innerC u v).re)
        <= eps * vecNormSq u + qdiv (vecNormSq v) eps (qne_of_gt heps))
    /\ ((innerC u v).re * (innerC u v).re <= vecNormSq u * vecNormSq v)
    /\ (normSqC (innerC u v) <= vecNormSq u * vecNormSq v) := by
  have hcy : forall (eps : QRat) (heps : 0 < eps),
      2 * absQ ((innerC u v).re)
        <= eps * vecNormSq u + qdiv (vecNormSq v) eps (qne_of_gt heps) := by
    intro eps heps
    have h1_nn : 0 <= vecNormSq (addCV (smulCV eps u) (negCV v)) :=
      (innerC_adjoint_and_vecNormSq_pos (idCM n) (zeroCV n) _).2.2.2.2.1
    have h2_nn : 0 <= vecNormSq (addCV (smulCV eps u) v) :=
      (innerC_adjoint_and_vecNormSq_pos (idCM n) (zeroCV n) _).2.2.2.2.1
    have hvn_neg : vecNormSq (negCV v) = vecNormSq v := by
      unfold vecNormSq negCV
      apply sumFinQ_congr
      intro i; unfold normSqC negC; dsimp only
      rw [qneg_mul, qmul_neg, qneg_neg, qneg_mul, qmul_neg, qneg_neg]
    rw [vecNormSq_linear_combo, innerC_neg_right, hvn_neg] at h1_nn
    rw [vecNormSq_linear_combo] at h2_nn
    dsimp only [negC] at h1_nn
    rw [qmul_neg] at h1_nn
    let B := (eps * eps) * vecNormSq u + vecNormSq v
    let X := 2 * eps * (innerC u v).re
    have hle_pos : X <= B := by
      have e : ((eps * eps) * vecNormSq u + -X + vecNormSq v) = B - X := by
        dsimp only [B]; apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (((eps * eps) * vecNormSq u + -X + vecNormSq v)) - (((eps * eps) * vecNormSq u + vecNormSq v) - X)
                 = ((eps * eps) * vecNormSq u - (eps * eps) * vecNormSq u) + (vecNormSq v - vecNormSq v) + (X - X) := by
          qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      rw [e] at h1_nn
      exact (qsub_nonneg_iff B X).mp h1_nn
    have hle_neg : -B <= X := by
      have e : ((eps * eps) * vecNormSq u + X + vecNormSq v) = X - (-B) := by
        dsimp only [B]; apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (((eps * eps) * vecNormSq u + X + vecNormSq v)) - (X - -((eps * eps) * vecNormSq u + vecNormSq v))
                 = ((eps * eps) * vecNormSq u - (eps * eps) * vecNormSq u) + (vecNormSq v - vecNormSq v) + (X - X) := by
          qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      rw [e] at h2_nn
      exact (qsub_nonneg_iff X (-B)).mp h2_nn
    have habs : absQ X <= B := absQ_le_iff.mpr (And.intro hle_neg hle_pos)
    have h2eps : 0 < 2 * eps := qmul_pos (by qnum : (0 : QRat) < 2) heps
    have habsX : absQ X = (2 * eps) * absQ ((innerC u v).re) := absQ_mul_pos_left h2eps _
    rw [habsX] at habs
    have hm := qmul_le_mul_of_nonneg_left habs (qle_of_lt (qinv_pos heps))
    have eL : qinv eps (qne_of_gt heps) * ((2 * eps) * absQ ((innerC u v).re))
            = 2 * absQ ((innerC u v).re) := by
      let ie := qinv eps (qne_of_gt heps)
      let A := absQ ((innerC u v).re)
      have ec : ie * ((2 * eps) * A) = 2 * (ie * eps) * A := by qring
      rw [ec]; dsimp only [ie]; rw [qinv_qmul_cancel, qmul_one]
    have eR : qinv eps (qne_of_gt heps) * B
            = eps * vecNormSq u + qdiv (vecNormSq v) eps (qne_of_gt heps) := by
      dsimp only [B]; rw [qmul_add]
      congr 1
      . rw [<- qmul_assoc, <- qmul_assoc, qinv_qmul_cancel, qone_mul]
      . unfold qdiv; rw [qmul_comm]
    rw [eL, eR] at hm
    exact hm
  have hcs_full : normSqC (innerC u v) <= vecNormSq u * vecNormSq v := by
    let U := vecNormSq u
    let V := vecNormSq v
    let c := innerC u v
    by_cases hU0 : U = 0
    . have hall0 : forall i : Fin n, normSqC (u i) = 0 :=
        sumFinQ_eq_zero_of_nonneg
          (fun i => (qcomplex_normSq_pos_and_multiplicative (u i) zeroC).1) hU0
      have hu0 : u = zeroCV n := by
        funext i
        by_cases hi : u i = zeroC
        . exact hi
        . exact False.elim ((qne_of_gt ((qcomplex_normSq_pos_and_multiplicative (u i) zeroC).2.1.mpr hi)) (hall0 i))
      have hc0 : c = zeroC := by dsimp only [c]; rw [hu0, innerC_zero_left]
      change normSqC c <= U * V
      rw [hc0, hU0, qzero_mul]
      unfold normSqC zeroC; dsimp only; rw [qzero_mul, qadd_zero]; exact qle_refl 0
    . have hU_nn : 0 <= U := (innerC_adjoint_and_vecNormSq_pos (idCM n) (zeroCV n) u).2.2.2.2.1
      have hU_pos : 0 < U := And.intro hU_nn (fun h => hU0 h.symm)
      let w : CVec n := subCV (smulCV U v) (smulCCV c u)
      have hw_nn : 0 <= vecNormSq w :=
        (innerC_adjoint_and_vecNormSq_pos (idCM n) (zeroCV n) w).2.2.2.2.1
      have hw_eq : ofQ (vecNormSq w) = innerC w w :=
        ((innerC_adjoint_and_vecNormSq_pos (idCM n) (zeroCV n) w).2.2.2.1).symm
      have hlin_r : forall (z : QComplex) (x y : CVec n),
          innerC x (smulCCV z y) = mulC z (innerC x y) := by
        intro z x y; dsimp only [innerC, smulCCV]
        rw [<- sumFinC_mul_left]
        exact sumFinC_congr (fun i => by
          rw [<- mulC_assoc, mulC_comm (conjC (x i)) z, mulC_assoc])
      have hlin_l : forall (z : QComplex) (x y : CVec n),
          innerC (smulCCV z x) y = mulC (conjC z) (innerC x y) := by
        intro z x y; dsimp only [innerC, smulCCV]
        rw [<- sumFinC_mul_left]
        exact sumFinC_congr (fun i => by
          rw [(qcomplex_conj_and_normSq_identities z (x i)).2.2.1,
              mulC_comm (conjC (x i)) (conjC z), mulC_assoc])
      have hsmul_eq : smulCV U v = smulCCV (ofQ U) v := by
        funext i; exact smulC_eq_mul_ofQ U (v i)
      have hconj_U : conjC (ofQ U) = ofQ U := qcomplex_ext rfl qneg_zero
      have hexp : innerC w w = ofQ (U * (U * V - normSqC c)) := by
        dsimp only [w]
        have hsub_l : forall x1 x2 y : CVec n,
            innerC (fun i => subC (x1 i) (x2 i)) y = subC (innerC x1 y) (innerC x2 y) := by
          intro x1 x2 y; dsimp only [innerC]
          have hc_sub : forall i : Fin n,
              mulC (conjC (subC (x1 i) (x2 i))) (y i)
              = subC (mulC (conjC (x1 i)) (y i)) (mulC (conjC (x2 i)) (y i)) := by
            intro i
            rw [subC_eq_add_neg, (qcomplex_conj_and_normSq_identities _ _).2.1, add_mulC]
            have hcn : conjC (negC (x2 i)) = negC (conjC (x2 i)) := qcomplex_ext rfl rfl
            rw [hcn, neg_mulC, <- subC_eq_add_neg]
          rw [sumFinC_congr hc_sub, sumFinC_sub]
        change innerC (fun i => subC (smulCV U v i) (smulCCV c u i))
                      (subCV (smulCV U v) (smulCCV c u)) = _
        rw [hsub_l, innerC_sub_right, innerC_sub_right, hsmul_eq,
            hlin_l, hlin_r, hlin_l, hlin_r, hlin_l, hlin_r, hlin_l, hlin_r, hconj_U]
        have hvv : innerC v v = ofQ V :=
          (innerC_adjoint_and_vecNormSq_pos (idCM n) (zeroCV n) v).2.2.2.1
        have huu : innerC u u = ofQ U :=
          (innerC_adjoint_and_vecNormSq_pos (idCM n) (zeroCV n) u).2.2.2.1
        have hvu : innerC v u = conjC c := (innerC_conj_symm u v).symm
        have huv : innerC u v = c := rfl
        rw [hvv, huu, hvu, huv]
        have hcc : mulC c (conjC c) = ofQ (normSqC c) :=
          (qcomplex_conj_and_normSq_identities c zeroC).2.2.2.2.1
        have hcc' : mulC (conjC c) c = ofQ (normSqC c) :=
          (qcomplex_conj_and_normSq_identities c zeroC).2.2.2.1
        have e_mid : mulC (conjC c) (mulC (ofQ U) c) = mulC (ofQ U) (ofQ (normSqC c)) := by
          rw [<- mulC_assoc (conjC c) (ofQ U) c, mulC_comm (conjC c) (ofQ U),
              mulC_assoc (ofQ U) (conjC c) c, hcc']
        have e_last : mulC (conjC c) (mulC c (ofQ U)) = mulC (ofQ (normSqC c)) (ofQ U) := by
          rw [<- mulC_assoc (conjC c) c (ofQ U), hcc']
        rw [hcc, e_mid, e_last]
        apply qcomplex_ext
        . dsimp only [subC, mulC, ofQ]
          simp only [qzero_mul, qmul_zero, qadd_zero, qsub_eq_add_neg _ 0, qneg_zero]
          rw [qmul_sub U (U * V) (normSqC c), qmul_comm (normSqC c) U]
          have hcancel : forall a b : QRat, (a - b) - (b - b) = a - b := by
            intro a b; rw [qsub_self, qsub_eq_add_neg _ 0, qneg_zero, qadd_zero]
          exact hcancel (U * (U * V)) (U * normSqC c)
        . dsimp only [subC, mulC, ofQ]
          simp only [qzero_mul, qmul_zero, qadd_zero, qsub_self]
      have hre_eq : vecNormSq w = U * (U * V - normSqC c) :=
        congrArg QComplex.re (hw_eq.trans hexp)
      rw [hre_eq] at hw_nn
      have hm := qmul_le_mul_of_nonneg_left hw_nn (qle_of_lt (qinv_pos hU_pos))
      rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul, qmul_zero] at hm
      exact (qsub_nonneg_iff (U * V) (normSqC c)).mp hm
  refine And.intro hcy (And.intro ?_ hcs_full)
  have hre_le : (innerC u v).re * (innerC u v).re <= normSqC (innerC u v) := by
    unfold normSqC
    have him_nn := qsq_nonneg (innerC u v).im
    have hm := qadd_le_add_right him_nn ((innerC u v).re * (innerC u v).re)
    rw [qzero_add, qadd_comm] at hm
    exact hm
  exact qle_trans hre_le hcs_full

/-- **Theorem 8:** Strict accretive operator norm floor `||A x||^2 >= alpha^2 ||x||^2` and
    inverse coercivity `Re <w, R w> = Re <R w, A (R w)> >= alpha ||R w||^2 >= (alpha / M_sq) ||w||^2`
    whenever `A R = I_m`. -/
theorem accretive_inverse_coercivity_and_norm_floor {m : Nat}
    (A R : CMat m m) (alpha : QRat)
    (halpha : 0 <= alpha)
    (hacc : forall x : CVec m, alpha * vecNormSq x <= reQuadForm x A)
    (hAR : mulCM A R = idCM m) :
    (forall x : CVec m, (alpha * alpha) * vecNormSq x <= vecNormSq (applyCM A x))
    /\ (0 < alpha -> forall x : CVec m, applyCM A x = zeroCV m -> x = zeroCV m)
    /\ (forall w : CVec m,
          reQuadForm w R = reQuadForm (applyCM R w) A
          /\ alpha * vecNormSq (applyCM R w) <= reQuadForm w R
          /\ 0 <= reQuadForm w R)
    /\ (forall (M_sq : QRat) (hM : 0 < M_sq),
          (forall x : CVec m, vecNormSq (applyCM A x) <= M_sq * vecNormSq x) ->
          forall w : CVec m,
            qdiv alpha M_sq (qne_of_gt hM) * vecNormSq w <= reQuadForm w R) := by
  have hnorm_floor : forall x : CVec m,
      (alpha * alpha) * vecNormSq x <= vecNormSq (applyCM A x) := by
    intro x
    let U := vecNormSq x
    by_cases hU0 : U = 0
    . dsimp only [U] at hU0
      rw [hU0, qmul_zero]
      exact (innerC_adjoint_and_vecNormSq_pos (idCM m) (zeroCV m) (applyCM A x)).2.2.2.2.1
    . have hU_nn := (innerC_adjoint_and_vecNormSq_pos (idCM m) (zeroCV m) x).2.2.2.2.1
      have hU_pos : 0 < U := And.intro hU_nn (fun h => hU0 h.symm)
      have haU_nn : 0 <= alpha * U := qmul_nonneg halpha hU_nn
      have hhx : alpha * U <= (innerC x (applyCM A x)).re := hacc x
      have hre_nn : 0 <= (innerC x (applyCM A x)).re := qle_trans haU_nn hhx
      have hsq_le : (alpha * U) * (alpha * U)
                 <= (innerC x (applyCM A x)).re * (innerC x (applyCM A x)).re :=
        qle_trans (qmul_le_mul_of_nonneg_right hhx haU_nn)
                  (qmul_le_mul_of_nonneg_left hhx hre_nn)
      have hcs := (cauchy_young_complex_inner_bound x (applyCM A x)).2.1
      have hcomb := qle_trans hsq_le hcs
      have heL : (alpha * U) * (alpha * U) = U * ((alpha * alpha) * U) := by qring
      rw [heL] at hcomb
      have hm := qmul_le_mul_of_nonneg_left hcomb (qle_of_lt (qinv_pos hU_pos))
      rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul, <- qmul_assoc, qinv_qmul_cancel, qone_mul] at hm
      exact hm
  have hker : 0 < alpha -> forall x : CVec m, applyCM A x = zeroCV m -> x = zeroCV m := by
    intro ha_pos x hAx0
    have hfl := hnorm_floor x
    have hz_norm : vecNormSq (zeroCV m) = 0 := by
      unfold vecNormSq zeroCV
      rw [sumFinQ_congr (g := fun _ => 0)]
      . exact sumFinQ_zero m
      . intro i; unfold normSqC zeroC; dsimp only; rw [qzero_mul, qadd_zero]
    rw [hAx0, hz_norm] at hfl
    have ha2_pos : 0 < alpha * alpha := qmul_pos ha_pos ha_pos
    have hx_le0 : vecNormSq x <= 0 := by
      have hm := qmul_le_mul_of_nonneg_left hfl (qle_of_lt (qinv_pos ha2_pos))
      rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul, qmul_zero] at hm
      exact hm
    have hx0 : vecNormSq x = 0 :=
      qle_antisymm hx_le0 (innerC_adjoint_and_vecNormSq_pos (idCM m) (zeroCV m) x).2.2.2.2.1
    funext i
    by_cases hi : x i = zeroC
    . exact hi
    . exfalso
      have hpos := (innerC_adjoint_and_vecNormSq_pos (idCM m) (zeroCV m) x).2.2.2.2.2.mpr
        (Exists.intro i hi)
      rw [hx0] at hpos
      exact hpos.2 rfl
  have hinv_id : forall w : CVec m, reQuadForm w R = reQuadForm (applyCM R w) A := by
    intro w
    let u := applyCM R w
    have hAu : applyCM A u = w := by
      dsimp only [u]; rw [<- applyCM_mul, hAR, applyCM_id]
    unfold reQuadForm
    change (innerC w u).re = (innerC u (applyCM A u)).re
    rw [<- hAu, <- innerC_conj_symm u (applyCM A u)]; rfl
  have hinv_all : forall w : CVec m,
      reQuadForm w R = reQuadForm (applyCM R w) A
      /\ alpha * vecNormSq (applyCM R w) <= reQuadForm w R
      /\ 0 <= reQuadForm w R := by
    intro w
    have hid := hinv_id w
    have hlo : alpha * vecNormSq (applyCM R w) <= reQuadForm w R := by
      rw [hid]; exact hacc (applyCM R w)
    have hnn : 0 <= reQuadForm w R :=
      qle_trans (qmul_nonneg halpha
        (innerC_adjoint_and_vecNormSq_pos (idCM m) (zeroCV m) (applyCM R w)).2.2.2.2.1) hlo
    exact And.intro hid (And.intro hlo hnn)
  refine And.intro hnorm_floor (And.intro hker (And.intro hinv_all ?_))
  intro M_sq hM hM_bd w
  let u := applyCM R w
  have hAu : applyCM A u = w := by dsimp only [u]; rw [<- applyCM_mul, hAR, applyCM_id]
  have hw_le : vecNormSq w <= M_sq * vecNormSq u := by
    rw [<- hAu]; exact hM_bd u
  have hm1 := qmul_le_mul_of_nonneg_left hw_le
    (qdiv_nonneg halpha hM)
  have eR : qdiv alpha M_sq (qne_of_gt hM) * (M_sq * vecNormSq u) = alpha * vecNormSq u := by
    rw [<- qmul_assoc, qdiv_mul_cancel]
  rw [eR] at hm1
  exact qle_trans hm1 (hinv_all w).2.1

/-! ## Section 2: Strict Accretive Schur Complement & Two-Sided Woodbury Block Inverse -/

structure CBlock2 (m n : Nat) where
  ul : CMat m m
  ur : CMat m n
  ll : CMat n m
  lr : CMat n n

def idCBlock2 (m n : Nat) : CBlock2 m n :=
  { ul := idCM m, ur := zeroCM m n, ll := zeroCM n m, lr := idCM n }

def diagCBlock2 {m n : Nat} (A : CMat m m) (D : CMat n n) : CBlock2 m n :=
  { ul := A, ur := zeroCM m n, ll := zeroCM n m, lr := D }

def mulCBlock2 {m n : Nat} (X Y : CBlock2 m n) : CBlock2 m n :=
  { ul := addCM (mulCM X.ul Y.ul) (mulCM X.ur Y.ll)
    ur := addCM (mulCM X.ul Y.ur) (mulCM X.ur Y.lr)
    ll := addCM (mulCM X.ll Y.ul) (mulCM X.lr Y.ll)
    lr := addCM (mulCM X.ll Y.ur) (mulCM X.lr Y.lr) }

/-- Exact Schur complement `S = D - C R B` for a `2 x 2` complex block matrix with
    fine-block inverse `R = A^{-1}`. -/
def schurComp {m n : Nat} (R : CMat m m) (B : CMat m n) (C : CMat n m) (D : CMat n n) :
    CMat n n :=
  subCM D (mulCM C (mulCM R B))

/-- Real quadratic form of a `2 x 2` complex block operator on `(x, y) in CVec m x CVec n`. -/
def reBlockQuadForm {m n : Nat} (M : CBlock2 m n) (x : CVec m) (y : CVec n) : QRat :=
  (innerC x (addCV (applyCM M.ul x) (applyCM M.ur y))).re
  + (innerC y (addCV (applyCM M.ll x) (applyCM M.lr y))).re

/-- **Theorem 9:** Exact `2 x 2` complex block LDU factorization `M = L_fac * diag(A, S) * U_fac`
    and two-sided invertibility of the triangular factors. -/
theorem schur_ldu_complex_block_factorization {m n : Nat}
    (A R : CMat m m) (B : CMat m n) (C : CMat n m) (D : CMat n n)
    (hAR : mulCM A R = idCM m) (hRA : mulCM R A = idCM m) :
    let L_fac : CBlock2 m n :=
      { ul := idCM m, ur := zeroCM m n, ll := mulCM C R, lr := idCM n }
    let L_inv : CBlock2 m n :=
      { ul := idCM m, ur := zeroCM m n, ll := negCM (mulCM C R), lr := idCM n }
    let U_fac : CBlock2 m n :=
      { ul := idCM m, ur := mulCM R B, ll := zeroCM n m, lr := idCM n }
    let U_inv : CBlock2 m n :=
      { ul := idCM m, ur := negCM (mulCM R B), ll := zeroCM n m, lr := idCM n }
    let S := schurComp R B C D
    mulCBlock2 L_fac (mulCBlock2 (diagCBlock2 A S) U_fac)
      = { ul := A, ur := B, ll := C, lr := D }
    /\ mulCBlock2 L_fac L_inv = idCBlock2 m n
    /\ mulCBlock2 L_inv L_fac = idCBlock2 m n
    /\ mulCBlock2 U_fac U_inv = idCBlock2 m n
    /\ mulCBlock2 U_inv U_fac = idCBlock2 m n := by
  dsimp only [mulCBlock2, diagCBlock2, idCBlock2, schurComp]
  refine And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_ ?_)))
  . congr 1
    . simp only [mulCM_id_left, mulCM_id_right, mulCM_zero_left, mulCM_zero_right, addCM_zero, zero_addCM]
    . simp only [mulCM_id_left, mulCM_id_right, mulCM_zero_left, mulCM_zero_right, addCM_zero, zero_addCM]
      rw [<- mulCM_assoc, hAR, mulCM_id_left]
    . simp only [mulCM_id_left, mulCM_id_right, mulCM_zero_left, mulCM_zero_right, addCM_zero, zero_addCM]
      rw [mulCM_assoc, hRA, mulCM_id_right]
    . simp only [mulCM_id_left, mulCM_id_right, mulCM_zero_left, mulCM_zero_right, addCM_zero, zero_addCM]
      have hcr : mulCM (mulCM C R) (mulCM A (mulCM R B)) = mulCM C (mulCM R B) := by
        rw [mulCM_assoc C R (mulCM A (mulCM R B)), <- mulCM_assoc R A (mulCM R B),
            hRA, mulCM_id_left]
      rw [hcr]
      funext i j
      dsimp only [addCM, subCM]
      have hcancel : forall z w : QComplex, addC w (subC z w) = z := by
        intro z w
        apply qcomplex_ext
        . dsimp only [addC, subC]
          apply (qsub_eq_zero_iff _ _).mp
          have eq0 : (w.re + (z.re - w.re)) - z.re = (z.re - z.re) + (w.re - w.re) := by qring
          rw [eq0]; simp only [qsub_self, qadd_zero]
        . dsimp only [addC, subC]
          apply (qsub_eq_zero_iff _ _).mp
          have eq0 : (w.im + (z.im - w.im)) - z.im = (z.im - z.im) + (w.im - w.im) := by qring
          rw [eq0]; simp only [qsub_self, qadd_zero]
      exact hcancel (D i j) (mulCM C (mulCM R B) i j)
  . congr 1
    . rw [mulCM_id_left, mulCM_zero_left, addCM_zero]
    . rw [mulCM_zero_right, mulCM_zero_left, addCM_zero]
    . rw [mulCM_id_right, mulCM_id_left, addCM_neg_cancel]
    . rw [mulCM_zero_right, mulCM_id_left, zero_addCM]
  . congr 1
    . rw [mulCM_id_left, mulCM_zero_left, addCM_zero]
    . rw [mulCM_zero_right, mulCM_zero_left, addCM_zero]
    . rw [mulCM_id_right, mulCM_id_left, addCM_comm, addCM_neg_cancel]
    . rw [mulCM_zero_right, mulCM_id_left, zero_addCM]
  . congr 1
    . rw [mulCM_id_left, mulCM_zero_right, addCM_zero]
    . rw [mulCM_id_left, mulCM_id_right, addCM_comm, addCM_neg_cancel]
    . rw [mulCM_zero_left, mulCM_zero_right, addCM_zero]
    . rw [mulCM_zero_left, mulCM_id_left, zero_addCM]
  . congr 1
    . rw [mulCM_id_left, mulCM_zero_right, addCM_zero]
    . rw [mulCM_id_left, mulCM_id_right, addCM_neg_cancel]
    . rw [mulCM_zero_left, mulCM_zero_right, addCM_zero]
    . rw [mulCM_zero_left, mulCM_id_left, zero_addCM]

/-- **Theorem 10 (`schur_skew_coupling_accretive_gain`):**
    In the anti-symmetric / skew-adjoint Euclidean fermion & RG block-averaging coupling
    `C = -B^*`, `S = D + B^* R B` satisfies the exact quadratic-form identity
    `Re <y, S y> = Re <y, D y> + Re <u, A u>` (`u = R B y`, `A u = B y`), giving strict
    accretive gain `Re <y, S y> >= delta ||y||^2 + alpha ||u||^2 >= delta ||y||^2`. -/
theorem schur_skew_coupling_accretive_gain {m n : Nat}
    (A R : CMat m m) (B : CMat m n) (D : CMat n n)
    (alpha delta : QRat)
    (halpha : 0 <= alpha)
    (hA_acc : forall x : CVec m, alpha * vecNormSq x <= reQuadForm x A)
    (hD_acc : forall y : CVec n, delta * vecNormSq y <= reQuadForm y D)
    (hAR : mulCM A R = idCM m) :
    let S := schurComp R B (negCM (adjCM B)) D
    S = addCM D (mulCM (adjCM B) (mulCM R B))
    /\ (forall y : CVec n,
          let u := applyCM R (applyCM B y)
          applyCM A u = applyCM B y
          /\ reQuadForm y S = reQuadForm y D + reQuadForm u A
          /\ delta * vecNormSq y + alpha * vecNormSq u <= reQuadForm y S
          /\ delta * vecNormSq y <= reQuadForm y S)
    /\ (forall (M_sq : QRat) (hM : 0 < M_sq),
          (forall x : CVec m, vecNormSq (applyCM A x) <= M_sq * vecNormSq x) ->
          forall y : CVec n,
            delta * vecNormSq y + qdiv alpha M_sq (qne_of_gt hM) * vecNormSq (applyCM B y)
              <= reQuadForm y S) := by
  let S := schurComp R B (negCM (adjCM B)) D
  have hS_eq : S = addCM D (mulCM (adjCM B) (mulCM R B)) := by
    dsimp only [S, schurComp]
    rw [mulCM_neg_left, subCM_eq_add_neg, negCM_neg]
  have hpt : forall y : CVec n,
      let u := applyCM R (applyCM B y)
      applyCM A u = applyCM B y
      /\ reQuadForm y S = reQuadForm y D + reQuadForm u A
      /\ delta * vecNormSq y + alpha * vecNormSq u <= reQuadForm y S
      /\ delta * vecNormSq y <= reQuadForm y S := by
    intro y
    dsimp only
    let u := applyCM R (applyCM B y)
    have hAu : applyCM A u = applyCM B y := by
      dsimp only [u]; rw [<- applyCM_mul, hAR, applyCM_id]
    have hquad : reQuadForm y S = reQuadForm y D + reQuadForm u A := by
      rw [hS_eq]
      unfold reQuadForm
      rw [applyCM_add_mat, innerC_add_right]
      dsimp only [addC]
      congr 1
      rw [applyCM_mul (adjCM B) (mulCM R B) y, applyCM_mul R B y]
      have hadjB := (innerC_adjoint_and_vecNormSq_pos (adjCM B) y u).1
      have hadj2 : adjCM (adjCM B) = B := by
        funext i j; exact (qcomplex_conj_and_normSq_identities (B i j) zeroC).1
      rw [hadj2] at hadjB
      rw [hadjB]
      have hinv := (accretive_inverse_coercivity_and_norm_floor A R alpha halpha hA_acc hAR).2.2.1 (applyCM B y)
      exact hinv.1
    have hgain : delta * vecNormSq y + alpha * vecNormSq u <= reQuadForm y S := by
      rw [hquad]
      exact qadd_le_add (hD_acc y) (hA_acc u)
    have hfloor : delta * vecNormSq y <= reQuadForm y S := by
      have hu_nn := qmul_nonneg halpha
        (innerC_adjoint_and_vecNormSq_pos (idCM m) (zeroCV m) u).2.2.2.2.1
      have hm := qadd_le_add_right hu_nn (delta * vecNormSq y)
      rw [qzero_add, qadd_comm] at hm
      exact qle_trans hm hgain
    exact And.intro hAu (And.intro hquad (And.intro hgain hfloor))
  refine And.intro hS_eq (And.intro hpt ?_)
  intro M_sq hM hM_bd y
  have hcoerc := (accretive_inverse_coercivity_and_norm_floor A R alpha halpha hA_acc hAR).2.2.2
    M_sq hM hM_bd (applyCM B y)
  have hid := (accretive_inverse_coercivity_and_norm_floor A R alpha halpha hA_acc hAR).2.2.1 (applyCM B y)
  rw [hid.1] at hcoerc
  have hquad := (hpt y).2.1
  rw [hquad]
  exact qadd_le_add (hD_acc y) hcoerc

/-- **Theorem 11:** Full-block accretivity preservation under Schur complementation for
    arbitrary off-diagonal blocks `B, C`, proved by evaluating the full `2 x 2` quadratic
    form on the Schur saddle `x = -R B y`. -/
theorem schur_full_block_accretive_preservation {m n : Nat}
    (M : CBlock2 m n) (R : CMat m m) (mu : QRat)
    (hmu : 0 <= mu)
    (hM_acc : forall (x : CVec m) (y : CVec n),
      mu * (vecNormSq x + vecNormSq y) <= reBlockQuadForm M x y)
    (hAR : mulCM M.ul R = idCM m) :
    let S := schurComp R M.ur M.ll M.lr
    forall y : CVec n,
      let x_sad := negCV (applyCM R (applyCM M.ur y))
      reQuadForm y S = reBlockQuadForm M x_sad y
      /\ mu * (vecNormSq x_sad + vecNormSq y) <= reQuadForm y S
      /\ mu * vecNormSq y <= reQuadForm y S := by
  intro S y x_sad
  have htop : addCV (applyCM M.ul x_sad) (applyCM M.ur y) = zeroCV m := by
    dsimp only [x_sad]
    rw [applyCM_neg_vec, <- applyCM_mul, hAR, applyCM_id]
    funext i; exact neg_addC_cancel (applyCM M.ur y i)
  have hbot : addCV (applyCM M.ll x_sad) (applyCM M.lr y) = applyCM S y := by
    dsimp only [x_sad, S, schurComp]
    rw [applyCM_neg_vec, <- applyCM_mul M.ll R, <- applyCM_mul (mulCM M.ll R) M.ur,
        mulCM_assoc M.ll R M.ur, applyCM_sub_mat]
    funext i
    dsimp only [addCV, subCV, negCV]
    rw [addC_comm, <- subC_eq_add_neg]
  have hid : reQuadForm y S = reBlockQuadForm M x_sad y := by
    unfold reBlockQuadForm reQuadForm
    rw [htop, hbot, innerC_zero_right]
    dsimp only [zeroC]
    rw [qzero_add]
  have h1 : mu * (vecNormSq x_sad + vecNormSq y) <= reQuadForm y S := by
    rw [hid]; exact hM_acc x_sad y
  have h2 : mu * vecNormSq y <= reQuadForm y S := by
    have hx_nn := (innerC_adjoint_and_vecNormSq_pos (idCM m) (zeroCV m) x_sad).2.2.2.2.1
    have hsum_ge : vecNormSq y <= vecNormSq x_sad + vecNormSq y := by
      have hm := qadd_le_add_right hx_nn (vecNormSq y)
      rw [qzero_add, qadd_comm (vecNormSq x_sad) (vecNormSq y)] at hm
      rw [qadd_comm]
      exact hm
    exact qle_trans (qmul_le_mul_of_nonneg_left hsum_ge hmu) h1
  exact And.intro hid (And.intro h1 h2)

/-- **Theorem 12:** Curved gauge-covariant perturbation margin for `C = -B^* + DeltaC`:
    the `+alpha ||u||^2` fine-mode coercivity from `-B^* A^{-1} B` absorbs `u = A^{-1} B y`
    via Cauchy-Young (`eps = 2 * alpha`), yielding `Re <y, S y> >= (delta - beta_Delta^2 / (4 * alpha)) ||y||^2`
    independent of `||B||`. -/
theorem schur_curved_perturbation_accretive_margin {m n : Nat}
    (A R : CMat m m) (B : CMat m n) (DeltaC : CMat n m) (D : CMat n n)
    (alpha delta beta_sq : QRat)
    (halpha : 0 < alpha)
    (hA_acc : forall x : CVec m, alpha * vecNormSq x <= reQuadForm x A)
    (hD_acc : forall y : CVec n, delta * vecNormSq y <= reQuadForm y D)
    (hDelta_bd : forall y : CVec n, vecNormSq (applyCM (adjCM DeltaC) y) <= beta_sq * vecNormSq y)
    (hAR : mulCM A R = idCM m) :
    let h4a : 0 < 4 * alpha := qmul_pos (by qnum : (0 : QRat) < 4) halpha
    let S := schurComp R B (addCM (negCM (adjCM B)) DeltaC) D
    forall y : CVec n,
      (delta - qdiv beta_sq (4 * alpha) (qne_of_gt h4a)) * vecNormSq y
        <= reQuadForm y S := by
  have h4a : 0 < 4 * alpha := qmul_pos (by qnum : (0 : QRat) < 4) halpha
  have h2a : 0 < 2 * alpha := qmul_pos (by qnum : (0 : QRat) < 2) halpha
  dsimp only
  intro y
  let S := schurComp R B (addCM (negCM (adjCM B)) DeltaC) D
  let S0 := schurComp R B (negCM (adjCM B)) D
  let u := applyCM R (applyCM B y)
  have hS_split : applyCM S y = subCV (applyCM S0 y) (applyCM DeltaC u) := by
    dsimp only [S, S0, schurComp, u]
    rw [mulCM_add_left, applyCM_sub_mat, applyCM_sub_mat, applyCM_add_mat,
        applyCM_mul DeltaC (mulCM R B) y, applyCM_mul R B y]
    funext i
    dsimp only [subCV, addCV, subC, addC]
    have hsub3 : forall a b c : QRat, a - (b + c) = (a - b) - c := by
      intro a b c
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : (a - (b + c)) - ((a - b) - c) = (a - a) + (b - b) + (c - c) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact qcomplex_ext (hsub3 _ _ _) (hsub3 _ _ _)
  have hre_split : reQuadForm y S = reQuadForm y S0 - (innerC (applyCM (adjCM DeltaC) y) u).re := by
    unfold reQuadForm
    rw [hS_split, innerC_sub_right]
    dsimp only [subC]
    congr 1
    have hadj := (innerC_adjoint_and_vecNormSq_pos DeltaC y u).1
    rw [hadj]
  have hgain0 := (schur_skew_coupling_accretive_gain A R B D alpha delta
    (qle_of_lt halpha) hA_acc hD_acc hAR).2.1 y
  dsimp only at hgain0
  let v_pert := applyCM (adjCM DeltaC) y
  have hcy := (cauchy_young_complex_inner_bound u v_pert).1 (2 * alpha) h2a
  have hinner_symm : (innerC v_pert u).re = (innerC u v_pert).re := by
    rw [<- innerC_conj_symm u v_pert]; rfl
  have hpert_le : (innerC v_pert u).re
               <= alpha * vecNormSq u + qdiv (vecNormSq v_pert) (4 * alpha) (qne_of_gt h4a) := by
    have hle_abs : (innerC u v_pert).re <= absQ ((innerC u v_pert).re) :=
      (absQ_le_iff.mp (qle_refl _)).2
    have hm1 := qmul_le_mul_of_nonneg_left hle_abs (by qnum : (0 : QRat) <= 2)
    have hm2 := qle_trans hm1 hcy
    have hm3 := qmul_le_mul_of_nonneg_left hm2 (by qnum : (0 : QRat) <= mkQ 1 2 (by decide))
    have eL : mkQ 1 2 (by decide) * (2 * (innerC u v_pert).re) = (innerC v_pert u).re := by
      rw [<- qmul_assoc]
      have eh2 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
      rw [eh2, qone_mul, hinner_symm]
    have eR : mkQ 1 2 (by decide) * ((2 * alpha) * vecNormSq u + qdiv (vecNormSq v_pert) (2 * alpha) (qne_of_gt h2a))
            = alpha * vecNormSq u + qdiv (vecNormSq v_pert) (4 * alpha) (qne_of_gt h4a) := by
      rw [qmul_add]
      congr 1
      . have ec : mkQ 1 2 (by decide) * ((2 * alpha) * vecNormSq u)
                = (mkQ 1 2 (by decide) * 2) * alpha * vecNormSq u := by qring
        rw [ec]
        have eh2 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
        rw [eh2, qone_mul]
      . rw [eq_qdiv_iff _ _ _ (qne_of_gt h4a)]
        have e4 : (4 : QRat) * alpha = 2 * (2 * alpha) := by
          have e42 : (4 : QRat) = 2 * 2 := by qnum
          rw [e42, qmul_assoc]
        rw [e4]
        let qv := qdiv (vecNormSq v_pert) (2 * alpha) (qne_of_gt h2a)
        let A2 := 2 * alpha
        have ec : (mkQ 1 2 (by decide) * qv) * (2 * A2)
                = (mkQ 1 2 (by decide) * 2) * (qv * A2) := by qring
        rw [ec]
        have eh2 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
        rw [eh2, qone_mul]; dsimp only [qv, A2]; rw [qdiv_mul_cancel]
    rw [eL, eR] at hm3
    exact hm3
  have hv_bd : qdiv (vecNormSq v_pert) (4 * alpha) (qne_of_gt h4a)
            <= qdiv beta_sq (4 * alpha) (qne_of_gt h4a) * vecNormSq y := by
    unfold qdiv
    have hm := qmul_le_mul_of_nonneg_right (hDelta_bd y) (qle_of_lt (qinv_pos h4a))
    have eR : (beta_sq * vecNormSq y) * qinv (4 * alpha) (qne_of_gt h4a)
            = (beta_sq * qinv (4 * alpha) (qne_of_gt h4a)) * vecNormSq y := by qring
    rw [eR] at hm
    exact hm
  have hpert_tot := qle_trans hpert_le
    (qadd_le_add (qle_refl (alpha * vecNormSq u)) hv_bd)
  rw [hre_split, qsub_mul]
  let D0 := delta * vecNormSq y
  let U0 := alpha * vecNormSq u
  let P0 := qdiv beta_sq (4 * alpha) (qne_of_gt h4a) * vecNormSq y
  let I0 := (innerC v_pert u).re
  change D0 - P0 <= reQuadForm y S0 - I0
  have h1 : D0 + U0 <= reQuadForm y S0 := hgain0.2.2.1
  have h2 : I0 <= U0 + P0 := hpert_tot
  rw [<- qsub_nonneg_iff]
  have hid_alg : (reQuadForm y S0 - I0) - (D0 - P0)
               = (reQuadForm y S0 - (D0 + U0)) + ((U0 + P0) - I0) := by
    let S_val := reQuadForm y S0
    have hgen : forall s i d u p : QRat,
        (s - i) - (d - p) = (s - (d + u)) + ((u + p) - i) := by
      intro s i d u p
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((s - i) - (d - p)) - ((s - (d + u)) + ((u + p) - i))
               = (s - s) + (i - i) + (d - d) + (u - u) + (p - p) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact hgen S_val I0 D0 U0 P0
  rw [hid_alg]
  exact qadd_le_add ((qsub_nonneg_iff _ _).mpr h1) ((qsub_nonneg_iff _ _).mpr h2)

/-- **Theorem 13:** General asymmetric off-diagonal Schur accretivity budget
    (`OpenAI-QCD-20261104` `53f81ca` `proof/YM/QCD/Grass/Schur.lean` &
    `proof/YM/Further/CURVED_GAUSSIAN_JETS/LocalJets.lean:25-130`; companion `PR #273`
    `3bb55e9d` `04/README.md`): if `||B y||^2 <= beta_B^2 ||y||^2` and
    `||C^* y||^2 <= beta_C^2 ||y||^2`,
    then `Re <y, (D - C R B) y> >= (delta - beta_C * beta_B / alpha) ||y||^2`. -/
theorem schur_general_offdiag_budget_margin {m n : Nat}
    (A R : CMat m m) (B : CMat m n) (C : CMat n m) (D : CMat n n)
    (alpha delta beta_B beta_C : QRat)
    (halpha : 0 < alpha) (hbB : 0 <= beta_B) (hbC : 0 <= beta_C)
    (hA_acc : forall x : CVec m, alpha * vecNormSq x <= reQuadForm x A)
    (hD_acc : forall y : CVec n, delta * vecNormSq y <= reQuadForm y D)
    (hB_bd : forall y : CVec n, vecNormSq (applyCM B y) <= (beta_B * beta_B) * vecNormSq y)
    (hC_bd : forall y : CVec n, vecNormSq (applyCM (adjCM C) y) <= (beta_C * beta_C) * vecNormSq y)
    (hAR : mulCM A R = idCM m) :
    let S := schurComp R B C D
    forall y : CVec n,
      (delta - qdiv (beta_C * beta_B) alpha (qne_of_gt halpha)) * vecNormSq y
        <= reQuadForm y S := by
  intro S y
  let u := applyCM R (applyCM B y)
  let cy := applyCM (adjCM C) y
  have hAu : applyCM A u = applyCM B y := by
    dsimp only [u]; rw [<- applyCM_mul, hAR, applyCM_id]
  have hu_bd : vecNormSq u <= qdiv (beta_B * beta_B) (alpha * alpha)
      (qne_of_gt (qmul_pos halpha halpha)) * vecNormSq y := by
    have hfl := (accretive_inverse_coercivity_and_norm_floor A R alpha
      (qle_of_lt halpha) hA_acc hAR).1 u
    rw [hAu] at hfl
    have hcomb := qle_trans hfl (hB_bd y)
    have ha2_pos : 0 < alpha * alpha := qmul_pos halpha halpha
    have hm := qmul_le_mul_of_nonneg_left hcomb (qle_of_lt (qinv_pos ha2_pos))
    rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul] at hm
    have eR : qinv (alpha * alpha) (qne_of_gt ha2_pos) * ((beta_B * beta_B) * vecNormSq y)
            = qdiv (beta_B * beta_B) (alpha * alpha) (qne_of_gt ha2_pos) * vecNormSq y := by
      unfold qdiv; qring
    rw [eR] at hm
    exact hm
  have hoff_bd : (innerC cy u).re
              <= qdiv (beta_C * beta_B) alpha (qne_of_gt halpha) * vecNormSq y := by
    have hcs := (cauchy_young_complex_inner_bound cy u).2.1
    have hcy_nn := (innerC_adjoint_and_vecNormSq_pos (idCM m) (zeroCV m) cy).2.2.2.2.1
    have hu_nn := (innerC_adjoint_and_vecNormSq_pos (idCM m) (zeroCV m) u).2.2.2.2.1
    have hy_nn := (innerC_adjoint_and_vecNormSq_pos (idCM n) (zeroCV n) y).2.2.2.2.1
    have hprod_le : vecNormSq cy * vecNormSq u
                 <= (qdiv (beta_C * beta_B) alpha (qne_of_gt halpha) * vecNormSq y)
                    * (qdiv (beta_C * beta_B) alpha (qne_of_gt halpha) * vecNormSq y) := by
      have hm1 := qmul_le_mul_of_nonneg_right (hC_bd y) hu_nn
      have hbC2_nn : 0 <= (beta_C * beta_C) * vecNormSq y :=
        qmul_nonneg (qmul_nonneg hbC hbC) hy_nn
      have hm2 := qmul_le_mul_of_nonneg_left hu_bd hbC2_nn
      have htr := qle_trans hm1 hm2
      have ha2_pos : 0 < alpha * alpha := qmul_pos halpha halpha
      have heq_rhs : ((beta_C * beta_C) * vecNormSq y)
                     * (qdiv (beta_B * beta_B) (alpha * alpha) (qne_of_gt ha2_pos) * vecNormSq y)
                   = (qdiv (beta_C * beta_B) alpha (qne_of_gt halpha) * vecNormSq y)
                     * (qdiv (beta_C * beta_B) alpha (qne_of_gt halpha) * vecNormSq y) := by
        unfold qdiv
        have hinv_sq : qinv (alpha * alpha) (qne_of_gt ha2_pos)
                     = qinv alpha (qne_of_gt halpha) * qinv alpha (qne_of_gt halpha) := by
          apply qinv_eq_of_mul_eq_one
          let ia := qinv alpha (qne_of_gt halpha)
          have ea : (alpha * alpha) * (ia * ia) = (alpha * ia) * (alpha * ia) := by qring
          rw [ea]; dsimp only [ia]; rw [qmul_qinv_cancel, qmul_one]
        rw [hinv_sq]
        let ia := qinv alpha (qne_of_gt halpha)
        let Y := vecNormSq y
        have hpoly : forall bc bb i yv : QRat,
            ((bc * bc) * yv) * (((bb * bb) * (i * i)) * yv)
            = ((bc * bb * i) * yv) * ((bc * bb * i) * yv) := by
          intro bc bb i yv; qring
        exact hpoly beta_C beta_B ia Y
      rw [<- heq_rhs]
      exact htr
    have hsq_le := qle_trans hcs hprod_le
    let R_bd := qdiv (beta_C * beta_B) alpha (qne_of_gt halpha) * vecNormSq y
    have hR_nn : 0 <= R_bd :=
      qmul_nonneg (qdiv_nonneg (qmul_nonneg hbC hbB) halpha) hy_nn
    by_cases hle : (innerC cy u).re <= R_bd
    . exact hle
    . rcases qle_total_local (innerC cy u).re R_bd with hle' | hge
      . exact hle'
      . have hlt : R_bd < (innerC cy u).re :=
          And.intro hge (fun h => hle (by rw [<- h]; exact qle_refl R_bd))
        have hI_pos : 0 < (innerC cy u).re := qlt_of_le_of_lt hR_nn hlt
        have hdiff_pos : 0 < (innerC cy u).re - R_bd := (qsub_pos_iff _ _).mpr hlt
        have hsum_pos : 0 < (innerC cy u).re + R_bd :=
          qadd_lt_add_of_lt_of_le hI_pos hR_nn
        have hsq_gt : R_bd * R_bd < (innerC cy u).re * (innerC cy u).re := by
          rw [<- qsub_pos_iff]
          have hfac : forall x r : QRat, x * x - r * r = (x - r) * (x + r) := by
            intro x r
            rw [qsub_mul, qmul_add, qmul_add, qmul_comm r x]
            apply (qsub_eq_zero_iff _ _).mp
            let XX := x * x; let XR := x * r; let RR := r * r
            have eq0 : (XX - RR) - ((XX + XR) - (XR + RR))
                     = (XX - XX) + (XR - XR) + (RR - RR) := by qring
            rw [eq0]; simp only [qsub_self, qadd_zero]
          rw [hfac]
          exact qmul_pos hdiff_pos hsum_pos
        exact False.elim ((qlt_of_le_of_lt hsq_le hsq_gt).2 rfl)
  have hre_S : reQuadForm y S = reQuadForm y D - (innerC cy u).re := by
    unfold reQuadForm
    dsimp only [S, schurComp]
    rw [applyCM_sub_mat, innerC_sub_right]
    dsimp only [subC]
    congr 1
    rw [applyCM_mul C (mulCM R B) y, applyCM_mul R B y]
    exact congrArg QComplex.re ((innerC_adjoint_and_vecNormSq_pos C y u).1)
  rw [hre_S, qsub_mul]
  rw [<- qsub_nonneg_iff]
  have hid_sub : forall d1 i1 d0 p0 : QRat,
      (d1 - i1) - (d0 - p0) = (d1 - d0) + (p0 - i1) := by
    intro d1 i1 d0 p0
    apply (qsub_eq_zero_iff _ _).mp
    have eq0 : ((d1 - i1) - (d0 - p0)) - ((d1 - d0) + (p0 - i1))
             = (d1 - d1) + (i1 - i1) + (d0 - d0) + (p0 - p0) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]
  rw [hid_sub]
  exact qadd_le_add ((qsub_nonneg_iff _ _).mpr (hD_acc y))
                    ((qsub_nonneg_iff _ _).mpr hoff_bd)

/-- Explicit `2 x 2` Woodbury block inverse given fine inverse `R = A^{-1}` and coarse
    Schur-complement inverse `W = S^{-1}`. -/
def woodburyBlockInv {m n : Nat}
    (R : CMat m m) (B : CMat m n) (C : CMat n m) (W : CMat n n) : CBlock2 m n :=
  { ul := addCM R (mulCM (mulCM R B) (mulCM W (mulCM C R)))
    ur := negCM (mulCM (mulCM R B) W)
    ll := negCM (mulCM W (mulCM C R))
    lr := W }

/-- **Theorem 14:** Exact two-sided Woodbury block-matrix inverse `M * M^{-1} = I` and
    `M^{-1} * M = I` over `CBlock2 m n`. -/
theorem woodbury_block_inverse_two_sided {m n : Nat}
    (A R : CMat m m) (B : CMat m n) (C : CMat n m) (D W : CMat n n)
    (hAR : mulCM A R = idCM m) (hRA : mulCM R A = idCM m)
    (hSW : mulCM (schurComp R B C D) W = idCM n)
    (hWS : mulCM W (schurComp R B C D) = idCM n) :
    let M : CBlock2 m n := { ul := A, ur := B, ll := C, lr := D }
    let Minv := woodburyBlockInv R B C W
    mulCBlock2 M Minv = idCBlock2 m n
    /\ mulCBlock2 Minv M = idCBlock2 m n := by
  dsimp only [woodburyBlockInv, mulCBlock2, idCBlock2]
  have hadd_sub_diff : forall {p q : Nat} (X Y Z : CMat p q),
      addCM (addCM X Y) (negCM Z) = subCM X (subCM Z Y) := by
    intro p q X Y Z; funext i j; dsimp only [addCM, negCM, subCM]
    have hgen : forall x y z : QRat, (x + y) + (-z) = x - (z - y) := by
      intro x y z
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((x + y) + (-z)) - (x - (z - y)) = (x - x) + (y - y) + (z - z) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact qcomplex_ext (hgen _ _ _) (hgen _ _ _)
  constructor
  . congr 1
    . rw [mulCM_add_right, hAR, <- mulCM_assoc A (mulCM R B), <- mulCM_assoc A R B,
          hAR, mulCM_id_left, mulCM_neg_right, addCM_assoc, addCM_neg_cancel, addCM_zero]
    . rw [mulCM_neg_right, <- mulCM_assoc A (mulCM R B) W, <- mulCM_assoc A R B,
          hAR, mulCM_id_left, addCM_comm, addCM_neg_cancel]
    . rw [mulCM_add_right, mulCM_neg_right, hadd_sub_diff]
      have hassoc1 : mulCM C (mulCM (mulCM R B) (mulCM W (mulCM C R)))
                   = mulCM (mulCM C (mulCM R B)) (mulCM W (mulCM C R)) := by
        rw [<- mulCM_assoc C (mulCM R B)]
      rw [hassoc1, <- mulCM_sub_left D (mulCM C (mulCM R B))]
      change subCM (mulCM C R) (mulCM (schurComp R B C D) (mulCM W (mulCM C R))) = zeroCM n m
      rw [<- mulCM_assoc (schurComp R B C D) W, hSW, mulCM_id_left, subCM_self]
    . rw [mulCM_neg_right, addCM_comm, <- subCM_eq_add_neg,
          <- mulCM_assoc C (mulCM R B) W, <- mulCM_sub_left D (mulCM C (mulCM R B))]
      exact hSW
  . congr 1
    . rw [mulCM_add_left, hRA, mulCM_neg_left,
          mulCM_assoc (mulCM R B) (mulCM W (mulCM C R)) A,
          mulCM_assoc W (mulCM C R) A, mulCM_assoc C R A, hRA, mulCM_id_right,
          mulCM_assoc (mulCM R B) W C,
          addCM_assoc, addCM_neg_cancel, addCM_zero]
    . rw [mulCM_add_left, mulCM_neg_left, hadd_sub_diff]
      have e1 : mulCM (mulCM (mulCM R B) W) D = mulCM (mulCM R B) (mulCM W D) :=
        mulCM_assoc (mulCM R B) W D
      have e2 : mulCM (mulCM (mulCM R B) (mulCM W (mulCM C R))) B
              = mulCM (mulCM R B) (mulCM W (mulCM C (mulCM R B))) := by
        rw [mulCM_assoc (mulCM R B) (mulCM W (mulCM C R)) B,
            mulCM_assoc W (mulCM C R) B, mulCM_assoc C R B]
      rw [e1, e2, <- mulCM_sub_right (mulCM R B), <- mulCM_sub_right W]
      change subCM (mulCM R B) (mulCM (mulCM R B) (mulCM W (schurComp R B C D))) = zeroCM m n
      rw [hWS, mulCM_id_right, subCM_self]
    . rw [mulCM_neg_left, mulCM_assoc W (mulCM C R) A, mulCM_assoc C R A, hRA, mulCM_id_right,
          addCM_comm, addCM_neg_cancel]
    . rw [mulCM_neg_left, addCM_comm, <- subCM_eq_add_neg,
          mulCM_assoc W (mulCM C R) B, mulCM_assoc C R B, <- mulCM_sub_right W]
      exact hWS

/-- **Theorem 15:** Dual Woodbury / Sherman-Morrison-Woodbury coarse resolvent identity
    `(D - C A^{-1} B)^{-1} = D^{-1} + D^{-1} C (A - B D^{-1} C)^{-1} B D^{-1}` and its
    isometric RG block-averaging identity `I_n - Q (A + Q^* Q)^{-1} Q^*` (`cliff40-03` Eqs. (1)-(2)). -/
theorem woodbury_coarse_resolvent_and_averaging_defect {m n : Nat}
    (A R_A : CMat m m) (B : CMat m n) (C : CMat n m) (D R_D : CMat n n)
    (W_dual : CMat m m)
    (hAR : mulCM A R_A = idCM m) (hRA : mulCM R_A A = idCM m)
    (hDR : mulCM D R_D = idCM n) (hRD : mulCM R_D D = idCM n)
    (hDualR : mulCM (schurComp R_D C B A) W_dual = idCM m)
    (hDualL : mulCM W_dual (schurComp R_D C B A) = idCM m) :
    let S := schurComp R_A B C D
    let W := addCM R_D (mulCM (mulCM R_D C) (mulCM W_dual (mulCM B R_D)))
    (mulCM S W = idCM n /\ mulCM W S = idCM n)
    /\ (forall (Q : CMat n m) (G_inv : CMat m m),
          mulCM (adjCM Q) Q = idCM m ->
          mulCM (addCM A (idCM m)) G_inv = idCM m ->
          mulCM (addCM (idCM n) (mulCM Q (mulCM R_A (adjCM Q))))
                (subCM (idCM n) (mulCM Q (mulCM G_inv (adjCM Q))))
            = idCM n) := by
  let S := schurComp R_A B C D
  let S_dual := schurComp R_D C B A
  let W := addCM R_D (mulCM (mulCM R_D C) (mulCM W_dual (mulCM B R_D)))
  have hBRC : mulCM B (mulCM R_D C) = subCM A S_dual := by
    dsimp only [S_dual, schurComp]
    funext i j; dsimp only [subCM, subC]
    have hgen : forall a x : QRat, x = a - (a - x) := by
      intro a x; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : x - (a - (a - x)) = (a - a) + (x - x) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact qcomplex_ext (hgen _ _) (hgen _ _)
  have hSW : mulCM S W = idCM n := by
    dsimp only [S, W, schurComp]
    rw [mulCM_sub_left, mulCM_add_right, mulCM_add_right, hDR,
        <- mulCM_assoc D (mulCM R_D C), <- mulCM_assoc D R_D C, hDR, mulCM_id_left]
    have hmid : mulCM (mulCM C (mulCM R_A B)) (mulCM (mulCM R_D C) (mulCM W_dual (mulCM B R_D)))
              = subCM (mulCM C (mulCM W_dual (mulCM B R_D)))
                      (mulCM (mulCM C (mulCM R_A B)) R_D) := by
      have ea : mulCM (mulCM C (mulCM R_A B)) (mulCM (mulCM R_D C) (mulCM W_dual (mulCM B R_D)))
              = mulCM C (mulCM R_A (mulCM (mulCM B (mulCM R_D C)) (mulCM W_dual (mulCM B R_D)))) := by
        rw [mulCM_assoc C (mulCM R_A B), mulCM_assoc R_A B,
            <- mulCM_assoc B (mulCM R_D C)]
      rw [ea, hBRC, mulCM_sub_left, <- mulCM_assoc S_dual W_dual, hDualR, mulCM_id_left,
          mulCM_sub_right R_A, <- mulCM_assoc R_A A, hRA, mulCM_id_left, mulCM_sub_right C]
      have eb : mulCM C (mulCM R_A (mulCM B R_D)) = mulCM (mulCM C (mulCM R_A B)) R_D := by
        rw [mulCM_assoc C (mulCM R_A B), mulCM_assoc R_A B]
      rw [eb]
    rw [hmid]
    funext i j; dsimp only [subCM, addCM]
    have hgen : forall e x y : QRat, (e + x) - (y + (x - y)) = e := by
      intro e x y; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((e + x) - (y + (x - y))) - e = (e - e) + (x - x) + (y - y) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact qcomplex_ext (hgen _ _ _) (hgen _ _ _)
  have hWS : mulCM W S = idCM n := by
    dsimp only [S, W, schurComp]
    rw [mulCM_sub_right, mulCM_add_left, mulCM_add_left, hRD,
        mulCM_assoc (mulCM R_D C) (mulCM W_dual (mulCM B R_D)) D,
        mulCM_assoc W_dual (mulCM B R_D) D, mulCM_assoc B R_D D, hRD, mulCM_id_right]
    have hmid : mulCM (mulCM (mulCM R_D C) (mulCM W_dual (mulCM B R_D))) (mulCM C (mulCM R_A B))
              = subCM (mulCM (mulCM R_D C) (mulCM W_dual B))
                      (mulCM R_D (mulCM C (mulCM R_A B))) := by
      have ea : mulCM (mulCM (mulCM R_D C) (mulCM W_dual (mulCM B R_D))) (mulCM C (mulCM R_A B))
              = mulCM (mulCM R_D C) (mulCM W_dual (mulCM (mulCM B (mulCM R_D C)) (mulCM R_A B))) := by
        rw [mulCM_assoc (mulCM R_D C), mulCM_assoc W_dual (mulCM B R_D),
            <- mulCM_assoc (mulCM B R_D) C, mulCM_assoc B R_D C]
      rw [ea, hBRC, mulCM_sub_left, mulCM_sub_right W_dual,
          <- mulCM_assoc W_dual S_dual, hDualL, mulCM_id_left,
          <- mulCM_assoc W_dual A, mulCM_assoc W_dual A (mulCM R_A B),
          <- mulCM_assoc A R_A B, hAR, mulCM_id_left, mulCM_sub_right (mulCM R_D C),
          mulCM_assoc R_D C (mulCM R_A B)]
    rw [hmid]
    funext i j; dsimp only [subCM, addCM]
    have hgen : forall e x y : QRat, (e + x) - (y + (x - y)) = e := by
      intro e x y; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((e + x) - (y + (x - y))) - e = (e - e) + (x - x) + (y - y) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact qcomplex_ext (hgen _ _ _) (hgen _ _ _)
  refine And.intro (And.intro hSW hWS) ?_
  intro Q G_inv hQQ hG
  rw [mulCM_sub_right, mulCM_id_right, mulCM_add_left, mulCM_id_left]
  have hprod : mulCM (mulCM Q (mulCM R_A (adjCM Q))) (mulCM Q (mulCM G_inv (adjCM Q)))
             = subCM (mulCM Q (mulCM R_A (adjCM Q))) (mulCM Q (mulCM G_inv (adjCM Q))) := by
    have ea : mulCM (mulCM Q (mulCM R_A (adjCM Q))) (mulCM Q (mulCM G_inv (adjCM Q)))
            = mulCM Q (mulCM R_A (mulCM (mulCM (adjCM Q) Q) (mulCM G_inv (adjCM Q)))) := by
      rw [mulCM_assoc Q (mulCM R_A (adjCM Q)), mulCM_assoc R_A (adjCM Q),
          <- mulCM_assoc (adjCM Q) Q]
    rw [ea, hQQ, mulCM_id_left]
    have hRG : mulCM R_A G_inv = subCM R_A G_inv := by
      have hm := congrArg (mulCM R_A) hG
      rw [mulCM_id_right, <- mulCM_assoc R_A (addCM A (idCM m)) G_inv,
          mulCM_add_right, hRA, mulCM_id_right, mulCM_add_left, mulCM_id_left] at hm
      funext i j; dsimp only [subCM]
      have hij : addC (G_inv i j) (mulCM R_A G_inv i j) = R_A i j := congrFun (congrFun hm i) j
      apply qcomplex_ext
      . have hr := congrArg QComplex.re hij; dsimp only [addC] at hr
        dsimp only [subC]; rw [<- hr]
        apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (mulCM R_A G_inv i j).re - (((G_inv i j).re + (mulCM R_A G_inv i j).re) - (G_inv i j).re)
                 = ((G_inv i j).re - (G_inv i j).re) + ((mulCM R_A G_inv i j).re - (mulCM R_A G_inv i j).re) := by
          qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      . have hi := congrArg QComplex.im hij; dsimp only [addC] at hi
        dsimp only [subC]; rw [<- hi]
        apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (mulCM R_A G_inv i j).im - (((G_inv i j).im + (mulCM R_A G_inv i j).im) - (G_inv i j).im)
                 = ((G_inv i j).im - (G_inv i j).im) + ((mulCM R_A G_inv i j).im - (mulCM R_A G_inv i j).im) := by
          qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [<- mulCM_assoc R_A G_inv (adjCM Q), hRG, mulCM_sub_left, mulCM_sub_right Q]
  rw [hprod]
  funext i j; dsimp only [subCM, addCM]
  have hgen : forall e x y : QRat, (e + x) - (y + (x - y)) = e := by
    intro e x y; apply (qsub_eq_zero_iff _ _).mp
    have eq0 : ((e + x) - (y + (x - y))) - e = (e - e) + (x - x) + (y - y) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]
  exact qcomplex_ext (hgen _ _ _) (hgen _ _ _)

/-! ## Section 3: Cayley Rational Circle & `4 x 4` Antiperiodic Wilson-Dirac Symbol -/

def cayleyDen (t : QRat) : QRat := 1 + t * t

theorem cayleyDen_pos (t : QRat) : 0 < cayleyDen t :=
  qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) (qsq_nonneg t)

/-- Constructive rational circle cosine `c(t) = (1 - t^2)/(1 + t^2)`. -/
def cayleyCos (t : QRat) : QRat :=
  qdiv (1 - t * t) (cayleyDen t) (qne_of_gt (cayleyDen_pos t))

/-- Constructive rational circle sine `s(t) = 2t/(1 + t^2)`. -/
def cayleySin (t : QRat) : QRat :=
  qdiv (2 * t) (cayleyDen t) (qne_of_gt (cayleyDen_pos t))

/-- **Theorem 16:** Exact Cayley rational circle identities `c(t)^2 + s(t)^2 = 1`,
    `1 - c(t) = 2 t^2 / (1 + t^2)`, `1 + c(t) = 2 / (1 + t^2) > 0`, and strict gap
    `0 < 1 - c(t) <-> t != 0`. -/
theorem cayley_circle_unit_and_gap_identities (t : QRat) :
    0 < cayleyDen t
    /\ cayleyCos t * cayleyCos t + cayleySin t * cayleySin t = 1
    /\ 1 - cayleyCos t = qdiv (2 * (t * t)) (cayleyDen t) (qne_of_gt (cayleyDen_pos t))
    /\ 1 + cayleyCos t = qdiv 2 (cayleyDen t) (qne_of_gt (cayleyDen_pos t))
    /\ 0 <= 1 - cayleyCos t
    /\ -1 < cayleyCos t
    /\ cayleyCos t <= 1
    /\ (0 < 1 - cayleyCos t <-> Ne t 0) := by
  have hden := cayleyDen_pos t
  have hunit : cayleyCos t * cayleyCos t + cayleySin t * cayleySin t = 1 := by
    unfold cayleyCos cayleySin qdiv
    let iD := qinv (cayleyDen t) (qne_of_gt hden)
    have hpull : ((1 - t * t) * iD) * ((1 - t * t) * iD) + ((2 * t) * iD) * ((2 * t) * iD)
               = ((1 - t * t) * (1 - t * t) + (2 * t) * (2 * t)) * (iD * iD) := by
      let A := 1 - t * t; let B := 2 * t
      have e1 : (A * iD) * (A * iD) = (A * A) * (iD * iD) := by qring
      have e2 : (B * iD) * (B * iD) = (B * B) * (iD * iD) := by qring
      rw [e1, e2, <- qadd_mul]
    rw [hpull]
    have hpyth : (1 - t * t) * (1 - t * t) + (2 * t) * (2 * t) = cayleyDen t * cayleyDen t := by
      unfold cayleyDen
      let U := t * t
      have e2t : (2 * t) * (2 * t) = 4 * U := by
        have e22 : (2 : QRat) * 2 = 4 := by qnum
        have ea : (2 * t) * (2 * t) = (2 * 2) * (t * t) := by qring
        rw [ea, e22]
      rw [e2t, qsub_mul, qmul_sub, qmul_sub, qadd_mul, qmul_add, qmul_add]
      simp only [qone_mul, qmul_one]
      have hgen_pyth : forall u : QRat,
          ((1 - u) - (u - u * u)) + 4 * u = (1 + u) + (u + u * u) := by
        intro u
        have e4 : (4 : QRat) * u = ((u + u) + u) + u := by
          have n4 : (4 : QRat) = ((1 + 1) + 1) + 1 := by qnum
          rw [n4, qadd_mul, qadd_mul, qadd_mul, qone_mul]
        rw [e4]
        let uu := u * u
        apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (((1 - u) - (u - uu)) + (((u + u) + u) + u)) - ((1 + u) + (u + uu))
                 = (1 - 1) + (u - u) + (u - u) + (u - u) + (u - u) + (uu - uu) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      exact hgen_pyth U
    rw [hpyth]
    have hc : forall d i : QRat, (d * d) * (i * i) = (d * i) * (d * i) := by
      intro d i; qring
    rw [hc (cayleyDen t) iD]; dsimp only [iD]; rw [qmul_qinv_cancel, qmul_one]
  have h1mc : 1 - cayleyCos t = qdiv (2 * (t * t)) (cayleyDen t) (qne_of_gt hden) := by
    rw [eq_qdiv_iff _ _ _ (qne_of_gt hden), qsub_mul, qone_mul]
    unfold cayleyCos; rw [qdiv_mul_cancel]
    unfold cayleyDen
    have hgen : forall u : QRat, (1 + u) - (1 - u) = 2 * u := by
      intro u; rw [qtwo_mul]; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((1 + u) - (1 - u)) - (u + u) = (1 - 1) + (u - u) + (u - u) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact hgen (t * t)
  have h1pc : 1 + cayleyCos t = qdiv 2 (cayleyDen t) (qne_of_gt hden) := by
    rw [eq_qdiv_iff _ _ _ (qne_of_gt hden), qadd_mul, qone_mul]
    unfold cayleyCos; rw [qdiv_mul_cancel]
    unfold cayleyDen
    have hgen : forall u : QRat, (1 + u) + (1 - u) = 2 := by
      intro u
      have e2 : (2 : QRat) = 1 + 1 := by qnum
      rw [e2]; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((1 + u) + (1 - u)) - (1 + 1) = (1 - 1) + (1 - 1) + (u - u) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact hgen (t * t)
  have hnn : 0 <= 1 - cayleyCos t := by
    rw [h1mc]
    exact qdiv_nonneg (qmul_nonneg (by qnum : (0 : QRat) <= 2) (qsq_nonneg t)) hden
  have hgt_m1 : -1 < cayleyCos t := by
    rw [<- qsub_pos_iff]
    have es : cayleyCos t - (-1) = 1 + cayleyCos t := by
      rw [qsub_eq_add_neg, qneg_neg, qadd_comm]
    rw [es, h1pc]
    exact qdiv_pos (by qnum : (0 : QRat) < 2) hden
  have hle_1 : cayleyCos t <= 1 := (qsub_nonneg_iff 1 (cayleyCos t)).mp hnn
  refine And.intro hden (And.intro hunit (And.intro h1mc (And.intro h1pc
    (And.intro hnn (And.intro hgt_m1 (And.intro hle_1 ?_))))))
  rw [h1mc]
  constructor
  . intro hpos ht0
    have hm := qmul_pos hpos hden
    rw [qdiv_mul_cancel] at hm
    rw [ht0, qzero_mul, qmul_zero] at hm
    exact hm.2 rfl
  . intro ht_ne
    exact qdiv_pos (qmul_pos (by qnum : (0 : QRat) < 2) (qsq_pos_of_ne_zero ht_ne)) hden

/-- Lift `CliffordMajoranaGW.gamma` (`4 x 4` Euclidean Hermitian gamma matrices over `Z[i]`)
    into `CMat 4 4` over `QComplex`. -/
def gammaC (mu : Fin 4) : CMat 4 4 :=
  fun i j => ofGaussInt (CliffordMajoranaGW.gamma mu i j)

/-- **Theorem 17:** Every lifted `gammaC mu` is Hermitian (`gamma_mu^* = gamma_mu`), involutive
    (`gamma_mu^2 = I_4`), and satisfies `{gamma_mu, gamma_nu} = 0` for `mu != nu`. -/
theorem gammaC_hermitian_and_clifford :
    (forall mu : Fin 4, adjCM (gammaC mu) = gammaC mu)
    /\ (forall mu : Fin 4, mulCM (gammaC mu) (gammaC mu) = idCM 4)
    /\ (forall mu nu : Fin 4,
          Ne mu nu ->
          addCM (mulCM (gammaC mu) (gammaC nu)) (mulCM (gammaC nu) (gammaC mu)) = zeroCM 4 4) := by
  refine And.intro ?_ (And.intro ?_ ?_)
  . intro mu; funext i j; revert mu i j; decide
  . intro mu; funext i j; revert mu i j; decide
  . intro mu nu hne; funext i j; revert mu nu hne i j; decide

/-- Internal normal-operator lemma for `D = a * I_n + i * H` when `H^* = H` and
    `H^2 = h_sq * I_n`: proves `D^* = a * I_n - i * H`, `D^* D = D D^* = (a^2 + h_sq) * I_n`,
    `hermPart D = a * I_n`, and `reQuadForm psi D = a * ||psi||^2`. -/
private theorem normal_scalar_plus_i_hermitian {n : Nat}
    (a h_sq : QRat) (H : CMat n n)
    (hH_adj : adjCM H = H)
    (hH_sq : mulCM H H = smulCM h_sq (idCM n)) :
    let D := addCM (smulCM a (idCM n)) (smulCCM iC H)
    let D_adj := subCM (smulCM a (idCM n)) (smulCCM iC H)
    adjCM D = D_adj
    /\ mulCM D_adj D = smulCM (a * a + h_sq) (idCM n)
    /\ mulCM D D_adj = smulCM (a * a + h_sq) (idCM n)
    /\ hermPart D = smulCM a (idCM n)
    /\ (forall psi : CVec n, reQuadForm psi D = a * vecNormSq psi) := by
  let D := addCM (smulCM a (idCM n)) (smulCCM iC H)
  let D_adj := subCM (smulCM a (idCM n)) (smulCCM iC H)
  have hadj_aI : adjCM (smulCM a (idCM n)) = smulCM a (idCM n) := by
    funext i j
    dsimp only [adjCM, smulCM, idCM]
    by_cases hij : j = i
    . subst hij; simp only [ite_true]; unfold smulC oneC conjC; dsimp only; rw [qmul_zero, qneg_zero]
    . have hji : Ne i j := fun h => hij h.symm
      rw [if_neg hij, if_neg hji]
      unfold smulC zeroC conjC; dsimp only; rw [qmul_zero, qneg_zero]
  have hadj_iH : adjCM (smulCCM iC H) = negCM (smulCCM iC H) := by
    have hi_conj : forall z : QComplex, conjC (mulC iC z) = negC (mulC iC (conjC z)) := by
      intro z
      apply qcomplex_ext
      . dsimp only [conjC, mulC, iC, negC]
        simp only [qzero_mul, qone_mul, qsub_eq_add_neg 0, qzero_add, qneg_neg]
      . dsimp only [conjC, mulC, iC, negC]
        simp only [qzero_mul, qone_mul, qzero_add]
    funext i j
    dsimp only [adjCM, smulCCM, negCM]
    rw [hi_conj]
    have hji : conjC (H j i) = H i j := congrFun (congrFun hH_adj i) j
    rw [hji]
  have hadjD : adjCM D = D_adj := by
    funext i j
    dsimp only [D, D_adj, adjCM, addCM, subCM]
    rw [(qcomplex_conj_and_normSq_identities _ _).2.1]
    have h1 : conjC (smulCM a (idCM n) j i) = smulCM a (idCM n) i j :=
      congrFun (congrFun hadj_aI i) j
    have h2 : conjC (smulCCM iC H j i) = negC (smulCCM iC H i j) :=
      congrFun (congrFun hadj_iH i) j
    rw [h1, h2, <- subC_eq_add_neg]
  have hsmul_mul_left : forall (c : QComplex) (X Y : CMat n n),
      mulCM (smulCCM c X) Y = smulCCM c (mulCM X Y) := by
    intro c X Y; funext i j; dsimp only [mulCM, smulCCM]
    rw [<- sumFinC_mul_left]
    exact sumFinC_congr (fun k => mulC_assoc c (X i k) (Y k j))
  have hsmul_mul_right : forall (c : QComplex) (X Y : CMat n n),
      mulCM X (smulCCM c Y) = smulCCM c (mulCM X Y) := by
    intro c X Y; funext i j; dsimp only [mulCM, smulCCM]
    rw [<- sumFinC_mul_left]
    exact sumFinC_congr (fun k => by
      rw [<- mulC_assoc, mulC_comm (X i k) c, mulC_assoc])
  have hsmulQ_eq : forall (r : QRat) (X : CMat n n),
      smulCM r X = smulCCM (ofQ r) X := by
    intro r X; funext i j; exact smulC_eq_mul_ofQ r (X i j)
  have hi_sq : mulC iC iC = negC oneC := by
    apply qcomplex_ext
    . dsimp only [mulC, iC, negC, oneC]; qnum
    . dsimp only [mulC, iC, negC, oneC]; qnum
  have hmod1 : mulCM D_adj D = smulCM (a * a + h_sq) (idCM n) := by
    dsimp only [D, D_adj]
    rw [mulCM_add_right, mulCM_sub_left, mulCM_sub_left, hsmulQ_eq a (idCM n)]
    simp only [hsmul_mul_left, hsmul_mul_right, mulCM_id_left, mulCM_id_right, hH_sq,
               hsmulQ_eq h_sq (idCM n)]
    funext i j
    dsimp only [addCM, subCM, smulCCM, smulCM]
    have hmid_eq : mulC (ofQ a) (mulC iC (H i j)) = mulC iC (mulC (ofQ a) (H i j)) := by
      rw [<- mulC_assoc, mulC_comm (ofQ a) iC, mulC_assoc]
    rw [hmid_eq, <- mulC_assoc iC iC, hi_sq, neg_mulC, one_mulC]
    have hcomb : forall x y z : QComplex, addC (subC x y) (subC y (negC z)) = addC x z := by
      intro x y z
      have hgen : forall xr yr zr : QRat, (xr - yr) + (yr - (-zr)) = xr + zr := by
        intro xr yr zr; apply (qsub_eq_zero_iff _ _).mp
        have eq0 : ((xr - yr) + (yr - (-zr))) - (xr + zr)
                 = (xr - xr) + (yr - yr) + (zr - zr) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      exact qcomplex_ext (hgen _ _ _) (hgen _ _ _)
    rw [hcomb]
    rw [<- mulC_assoc (ofQ a) (ofQ a), <- add_mulC]
    have hofQ_alg : addC (mulC (ofQ a) (ofQ a)) (ofQ h_sq) = ofQ (a * a + h_sq) := by
      apply qcomplex_ext
      . dsimp only [addC, mulC, ofQ]; rw [qzero_mul, qsub_eq_add_neg _ 0, qneg_zero, qadd_zero]
      . dsimp only [addC, mulC, ofQ]; rw [qmul_zero, qzero_mul, qadd_zero, qadd_zero]
    rw [hofQ_alg, <- smulC_eq_mul_ofQ]
  have hmod2 : mulCM D D_adj = smulCM (a * a + h_sq) (idCM n) := by
    dsimp only [D, D_adj]
    rw [mulCM_sub_right, mulCM_add_left, mulCM_add_left, hsmulQ_eq a (idCM n)]
    simp only [hsmul_mul_left, hsmul_mul_right, mulCM_id_left, mulCM_id_right, hH_sq,
               hsmulQ_eq h_sq (idCM n)]
    funext i j
    dsimp only [addCM, subCM, smulCCM, smulCM]
    have hmid_eq : mulC (ofQ a) (mulC iC (H i j)) = mulC iC (mulC (ofQ a) (H i j)) := by
      rw [<- mulC_assoc, mulC_comm (ofQ a) iC, mulC_assoc]
    rw [hmid_eq, <- mulC_assoc iC iC, hi_sq, neg_mulC, one_mulC]
    have hcomb : forall x y z : QComplex, subC (addC x y) (addC y (negC z)) = addC x z := by
      intro x y z
      have hgen : forall xr yr zr : QRat, (xr + yr) - (yr + (-zr)) = xr + zr := by
        intro xr yr zr; apply (qsub_eq_zero_iff _ _).mp
        have eq0 : ((xr + yr) - (yr + (-zr))) - (xr + zr)
                 = (xr - xr) + (yr - yr) + (zr - zr) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      exact qcomplex_ext (hgen _ _ _) (hgen _ _ _)
    rw [hcomb, <- mulC_assoc (ofQ a) (ofQ a), <- add_mulC]
    have hofQ_alg : addC (mulC (ofQ a) (ofQ a)) (ofQ h_sq) = ofQ (a * a + h_sq) := by
      apply qcomplex_ext
      . dsimp only [addC, mulC, ofQ]; rw [qzero_mul, qsub_eq_add_neg _ 0, qneg_zero, qadd_zero]
      . dsimp only [addC, mulC, ofQ]; rw [qmul_zero, qzero_mul, qadd_zero, qadd_zero]
    rw [hofQ_alg, <- smulC_eq_mul_ofQ]
  have hherm : hermPart D = smulCM a (idCM n) := by
    unfold hermPart
    rw [hadjD]
    funext i j
    dsimp only [D, D_adj, smulCM, addCM, subCM, smulC, addC, subC]
    have hgen : forall x y : QRat, mkQ 1 2 (by decide) * ((x + y) + (x - y)) = x := by
      intro x y
      have e : (x + y) + (x - y) = 2 * x := by
        rw [qtwo_mul]; apply (qsub_eq_zero_iff _ _).mp
        have eq0 : ((x + y) + (x - y)) - (x + x) = (x - x) + (x - x) + (y - y) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      rw [e, <- qmul_assoc]
      have eh2 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
      rw [eh2, qone_mul]
    exact qcomplex_ext (hgen _ _) (hgen _ _)
  refine And.intro hadjD (And.intro hmod1 (And.intro hmod2 (And.intro hherm ?_)))
  intro psi
  rw [(reQuadForm_hermitian_projection_and_skew_vanishing psi D).2.2.1, hherm]
  unfold reQuadForm
  have happ : applyCM (smulCM a (idCM n)) psi = smulCCV (ofQ a) psi := by
    have hid_psi := applyCM_id psi
    have h1 : applyCM (smulCM a (idCM n)) psi = smulCCV (ofQ a) (applyCM (idCM n) psi) := by
      funext i; dsimp only [applyCM, smulCM, smulCCV]
      rw [<- sumFinC_mul_left]
      exact sumFinC_congr (fun j => by rw [smulC_eq_mul_ofQ, mulC_assoc])
    rw [h1, hid_psi]
  rw [happ]
  dsimp only [innerC, smulCCV]
  have hpull : (fun i => mulC (conjC (psi i)) (mulC (ofQ a) (psi i)))
             = (fun i => mulC (ofQ a) (mulC (conjC (psi i)) (psi i))) := by
    funext i; rw [<- mulC_assoc, mulC_comm (conjC (psi i)) (ofQ a), mulC_assoc]
  rw [sumFinC_congr (fun i => congrFun hpull i), sumFinC_mul_left]
  change (mulC (ofQ a) (innerC psi psi)).re = a * vecNormSq psi
  rw [(innerC_adjoint_and_vecNormSq_pos (idCM n) (zeroCV n) psi).2.2.2.1]
  dsimp only [mulC, ofQ]
  rw [qzero_mul, qsub_eq_add_neg _ 0, qneg_zero, qadd_zero]

/-- `4 x 4` 1D / temporal Wilson-Dirac symbol `(1 + m - c) I_4 + i s gamma_0`. -/
def wilsonSymbol1D (m c s : QRat) : CMat 4 4 :=
  addCM (smulCM (1 + m - c) (idCM 4))
        (smulCCM iC (smulCM s (gammaC CliffordMajoranaGW.i0)))

/-- Cayley-parametrized 1D Wilson-Dirac symbol `D_0(m, t) = (1 + m - c(t)) I_4 + i s(t) gamma_0`. -/
def wilsonCayley1D (m t : QRat) : CMat 4 4 :=
  wilsonSymbol1D m (cayleyCos t) (cayleySin t)

private theorem smulCM_adj {n : Nat} (s : QRat) (M : CMat n n) (hM : adjCM M = M) :
    adjCM (smulCM s M) = smulCM s M := by
  funext i j; dsimp only [adjCM, smulCM, smulC, conjC]
  have hij : conjC (M j i) = M i j := congrFun (congrFun hM i) j
  have hre : (conjC (M j i)).re = (M i j).re := congrArg QComplex.re hij
  have him : (conjC (M j i)).im = (M i j).im := congrArg QComplex.im hij
  dsimp only [conjC] at hre him
  exact qcomplex_ext (by dsimp only; rw [hre]) (by dsimp only; rw [<- qmul_neg, him])

private theorem smulCM_mul_smulCM {n : Nat} (r s : QRat) (A B : CMat n n) :
    mulCM (smulCM r A) (smulCM s B) = smulCM (r * s) (mulCM A B) := by
  funext i j
  dsimp only [mulCM, smulCM]
  rw [smulC_eq_mul_ofQ, <- sumFinC_mul_left]
  apply sumFinC_congr
  intro k
  rw [smulC_eq_mul_ofQ r, smulC_eq_mul_ofQ s]
  have hofQ_mul : mulC (ofQ (r * s)) (mulC (A i k) (B k j))
                = mulC (mulC (ofQ r) (A i k)) (mulC (ofQ s) (B k j)) := by
    have hr : ofQ (r * s) = mulC (ofQ r) (ofQ s) := by
      apply qcomplex_ext
      . dsimp only [ofQ, mulC]; rw [qzero_mul, qsub_eq_add_neg _ 0, qneg_zero, qadd_zero]
      . dsimp only [ofQ, mulC]; rw [qmul_zero, qzero_mul, qadd_zero]
    rw [hr, mulC_assoc (ofQ r) (ofQ s), <- mulC_assoc (ofQ s) (A i k) (B k j),
        mulC_comm (ofQ s) (A i k), mulC_assoc (A i k) (ofQ s) (B k j), <- mulC_assoc]
  exact hofQ_mul.symm

/-- **Theorem 18:** Exact `4 x 4` 1D Wilson-Dirac normal modulus identity
    `D(m, c, s)^* D(m, c, s) = D(m, c, s) D(m, c, s)^* = ((1 + m - c)^2 + s^2) I_4`
    and circle reduction `(m^2 + 2(1 + m)(1 - c)) I_4` when `c^2 + s^2 = 1`. -/
theorem wilson_dirac_1d_normal_modulus_identity (m c s : QRat) :
    let D := wilsonSymbol1D m c s
    adjCM D = subCM (smulCM (1 + m - c) (idCM 4))
                    (smulCCM iC (smulCM s (gammaC CliffordMajoranaGW.i0)))
    /\ mulCM (adjCM D) D = smulCM ((1 + m - c) * (1 + m - c) + s * s) (idCM 4)
    /\ mulCM D (adjCM D) = smulCM ((1 + m - c) * (1 + m - c) + s * s) (idCM 4)
    /\ (forall psi : CVec 4, reQuadForm psi D = (1 + m - c) * vecNormSq psi)
    /\ (c * c + s * s = 1 ->
          (1 + m - c) * (1 + m - c) + s * s = m * m + 2 * (1 + m) * (1 - c)) := by
  let g0 := gammaC CliffordMajoranaGW.i0
  have hg0_adj := gammaC_hermitian_and_clifford.1 CliffordMajoranaGW.i0
  have hg0_sq := gammaC_hermitian_and_clifford.2.1 CliffordMajoranaGW.i0
  have hH_adj : adjCM (smulCM s g0) = smulCM s g0 := smulCM_adj s g0 hg0_adj
  have hH_sq : mulCM (smulCM s g0) (smulCM s g0) = smulCM (s * s) (idCM 4) := by
    rw [smulCM_mul_smulCM, hg0_sq]
  have hnorm := normal_scalar_plus_i_hermitian (1 + m - c) (s * s) (smulCM s g0) hH_adj hH_sq
  dsimp only at hnorm
  refine And.intro hnorm.1 (And.intro ?_ (And.intro ?_ (And.intro hnorm.2.2.2.2 ?_)))
  . dsimp only [wilsonSymbol1D]; rw [hnorm.1]; exact hnorm.2.1
  . dsimp only [wilsonSymbol1D]; rw [hnorm.1]; exact hnorm.2.2.1
  . intro hcs
    let M1 := 1 + m
    have eL : (M1 - c) * (M1 - c) + s * s = M1 * M1 - 2 * (M1 * c) + (c * c + s * s) := by
      rw [qsub_mul, qmul_sub, qmul_sub, qmul_comm c M1, qtwo_mul]
      let A := M1 * M1; let B := M1 * c; let CC := c * c; let SS := s * s
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : (((A - B) - (B - CC)) + SS) - ((A - (B + B)) + (CC + SS))
               = (A - A) + (B - B) + (B - B) + (CC - CC) + (SS - SS) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    change (M1 - c) * (M1 - c) + s * s = m * m + 2 * M1 * (1 - c)
    rw [eL, hcs]
    have eM1 : M1 * M1 = 1 + 2 * m + m * m := by
      dsimp only [M1]
      rw [qadd_mul, qmul_add, qmul_add, qtwo_mul]
      simp only [qone_mul, qmul_one]
      have hgen : forall x xx : QRat, (1 + x) + (x + xx) = (1 + (x + x)) + xx := by
        intro x xx; apply (qsub_eq_zero_iff _ _).mp
        have eq0 : ((1 + x) + (x + xx)) - ((1 + (x + x)) + xx)
                 = (1 - 1) + (x - x) + (x - x) + (xx - xx) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      exact hgen m (m * m)
    have eR : m * m + 2 * M1 * (1 - c) = m * m + (2 + 2 * m) - 2 * (M1 * c) := by
      rw [qmul_sub, qmul_one, qmul_assoc 2 M1 c]
      have e2M : 2 * M1 = 2 + 2 * m := by
        dsimp only [M1]; rw [qmul_add, qmul_one]
      rw [e2M]
      have hgen : forall a b y : QRat, a + (b - y) = (a + b) - y := by
        intro a b y; apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (a + (b - y)) - ((a + b) - y) = (a - a) + (b - b) + (y - y) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      exact hgen (m * m) (2 + 2 * m) (2 * (M1 * c))
    rw [eM1, eR]
    have hfin : forall mm tm y : QRat,
        ((1 + tm + mm) - y) + 1 = (mm + (2 + tm)) - y := by
      intro mm tm y
      have e2 : (2 : QRat) = 1 + 1 := by qnum
      rw [e2]; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : (((1 + tm + mm) - y) + 1) - ((mm + ((1 + 1) + tm)) - y)
               = (1 - 1) + (1 - 1) + (tm - tm) + (mm - mm) + (y - y) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact hfin (m * m) (2 * m) (2 * (M1 * c))

/-- Exact Cayley modulus scalar `Delta(m, t) = m^2 + 4(1 + m) t^2 / (1 + t^2)`. -/
def wilsonCayleyModulus (m t : QRat) : QRat :=
  m * m + qdiv (4 * (1 + m) * (t * t)) (cayleyDen t) (qne_of_gt (cayleyDen_pos t))

/-- **Theorem 19:** Cayley-parametrized 1D Wilson-Dirac modulus identity
    `D_0(m, t)^* D_0(m, t) = D_0(m, t) D_0(m, t)^* = Delta(m, t) I_4` and spinor quadratic form. -/
theorem wilson_cayley_normal_modulus_and_quadratic_form (m t : QRat) :
    let D0 := wilsonCayley1D m t
    mulCM (adjCM D0) D0 = smulCM (wilsonCayleyModulus m t) (idCM 4)
    /\ mulCM D0 (adjCM D0) = smulCM (wilsonCayleyModulus m t) (idCM 4)
    /\ (forall psi : CVec 4,
          reQuadForm psi D0
            = (m + qdiv (2 * (t * t)) (cayleyDen t) (qne_of_gt (cayleyDen_pos t)))
              * vecNormSq psi) := by
  have hcay := cayley_circle_unit_and_gap_identities t
  have h1d := wilson_dirac_1d_normal_modulus_identity m (cayleyCos t) (cayleySin t)
  dsimp only at h1d
  have hmod_eq : (1 + m - cayleyCos t) * (1 + m - cayleyCos t) + cayleySin t * cayleySin t
               = wilsonCayleyModulus m t := by
    rw [h1d.2.2.2.2 hcay.2.1, hcay.2.2.1]
    unfold wilsonCayleyModulus
    congr 1
    rw [eq_qdiv_iff _ _ _ (qne_of_gt (cayleyDen_pos t))]
    let qg := qdiv (2 * (t * t)) (cayleyDen t) (qne_of_gt (cayleyDen_pos t))
    let D := cayleyDen t
    have ea : (2 * (1 + m) * qg) * D = 2 * (1 + m) * (qg * D) := by
      rw [qmul_assoc]
    rw [ea]; dsimp only [qg, D]; rw [qdiv_mul_cancel]
    have e4 : (4 : QRat) = 2 * 2 := by qnum
    rw [e4]
    let M1 := 1 + m; let TT := t * t
    qring
  refine And.intro ?_ (And.intro ?_ ?_)
  . dsimp only [wilsonCayley1D]
    rw [h1d.2.1, hmod_eq]
  . dsimp only [wilsonCayley1D]
    rw [h1d.2.2.1, hmod_eq]
  . intro psi
    dsimp only [wilsonCayley1D]
    rw [h1d.2.2.2.1 psi]
    congr 1
    have hshift : forall x c0 : QRat, 1 + x - c0 = x + (1 - c0) := by
      intro x c0; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : (1 + x - c0) - (x + (1 - c0)) = (1 - 1) + (x - x) + (c0 - c0) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [hshift, hcay.2.2.1]

/-- Constructive rational inverse `D_0(m, t)^{-1} = Delta(m, t)^{-1} D_0(m, t)^*` on any
    antiperiodic thermal mode `t != 0` with `1 + m > 0`. -/
def wilsonCayley1DInv (m t : QRat) (ht : Ne t 0) (hm1 : 0 < 1 + m) : CMat 4 4 :=
  have hmod_pos : 0 < wilsonCayleyModulus m t :=
    qadd_lt_add_of_le_of_lt (qsq_nonneg m)
      (qdiv_pos (qmul_pos (qmul_pos (by qnum : (0 : QRat) < 4) hm1) (qsq_pos_of_ne_zero ht))
                (cayleyDen_pos t))
  smulCM (qinv (wilsonCayleyModulus m t) (qne_of_gt hmod_pos)) (adjCM (wilsonCayley1D m t))

/-- **Theorem 20:** Antiperiodic thermal-mode strict positivity (including at `m = 0`),
    two-sided rational invertibility `D_0 D_0^{-1} = I_4 = D_0^{-1} D_0`, and exact massless
    propagator real-part identity `hermPart (D_0(0, t)^{-1}) = (1/2) I_4` (`cliff40-05` line 141). -/
theorem antiperiodic_thermal_mode_positivity_and_inverse
    (m t : QRat) (ht : Ne t 0) (hm1 : 0 < 1 + m) :
    let h0_1 : 0 < (1 : QRat) + 0 := by qnum
    0 < wilsonCayleyModulus m t
    /\ (forall psi : CVec 4,
          Exists (fun i : Fin 4 => Ne (psi i) zeroC) ->
          0 < reQuadForm psi (wilsonCayley1D 0 t))
    /\ mulCM (wilsonCayley1D m t) (wilsonCayley1DInv m t ht hm1) = idCM 4
    /\ mulCM (wilsonCayley1DInv m t ht hm1) (wilsonCayley1D m t) = idCM 4
    /\ hermPart (wilsonCayley1DInv 0 t ht h0_1) = smulCM (mkQ 1 2 (by decide)) (idCM 4) := by
  have h0_1 : 0 < (1 : QRat) + 0 := by qnum
  have hmod_pos : 0 < wilsonCayleyModulus m t :=
    qadd_lt_add_of_le_of_lt (qsq_nonneg m)
      (qdiv_pos (qmul_pos (qmul_pos (by qnum : (0 : QRat) < 4) hm1) (qsq_pos_of_ne_zero ht))
                (cayleyDen_pos t))
  have hm0_pos : forall psi : CVec 4,
      Exists (fun i : Fin 4 => Ne (psi i) zeroC) ->
      0 < reQuadForm psi (wilsonCayley1D 0 t) := by
    intro psi hpsi
    rw [(wilson_cayley_normal_modulus_and_quadratic_form 0 t).2.2 psi, qzero_add]
    have hgap := (cayley_circle_unit_and_gap_identities t).2.2.2.2.2.2.2.mpr ht
    rw [(cayley_circle_unit_and_gap_identities t).2.2.1] at hgap
    have hv_pos := (innerC_adjoint_and_vecNormSq_pos (idCM 4) (zeroCV 4) psi).2.2.2.2.2.mpr hpsi
    exact qmul_pos hgap hv_pos
  have hsmul_pull_r : forall (r : QRat) (X Y : CMat 4 4),
      mulCM X (smulCM r Y) = smulCM r (mulCM X Y) := by
    intro r X Y; funext i j; dsimp only [mulCM, smulCM]
    rw [smulC_eq_mul_ofQ, <- sumFinC_mul_left]
    exact sumFinC_congr (fun k => by
      rw [smulC_eq_mul_ofQ, <- mulC_assoc, mulC_comm (X i k) (ofQ r), mulC_assoc])
  have hsmul_pull_l : forall (r : QRat) (X Y : CMat 4 4),
      mulCM (smulCM r X) Y = smulCM r (mulCM X Y) := by
    intro r X Y; funext i j; dsimp only [mulCM, smulCM]
    rw [smulC_eq_mul_ofQ, <- sumFinC_mul_left]
    exact sumFinC_congr (fun k => by rw [smulC_eq_mul_ofQ, mulC_assoc])
  have hsmul_assoc : forall (r s : QRat) (X : CMat 4 4),
      smulCM r (smulCM s X) = smulCM (r * s) X := by
    intro r s X; funext i j; dsimp only [smulCM, smulC]
    exact qcomplex_ext (qmul_assoc r s _).symm (qmul_assoc r s _).symm
  have hsmul_one : forall X : CMat 4 4, smulCM 1 X = X := by
    intro X; funext i j; dsimp only [smulCM, smulC]
    exact qcomplex_ext (qone_mul _) (qone_mul _)
  have hinv_r : mulCM (wilsonCayley1D m t) (wilsonCayley1DInv m t ht hm1) = idCM 4 := by
    unfold wilsonCayley1DInv
    rw [hsmul_pull_r, (wilson_cayley_normal_modulus_and_quadratic_form m t).2.1,
        hsmul_assoc, qinv_qmul_cancel, hsmul_one]
  have hinv_l : mulCM (wilsonCayley1DInv m t ht hm1) (wilsonCayley1D m t) = idCM 4 := by
    unfold wilsonCayley1DInv
    rw [hsmul_pull_l, (wilson_cayley_normal_modulus_and_quadratic_form m t).1,
        hsmul_assoc, qinv_qmul_cancel, hsmul_one]
  refine And.intro hmod_pos (And.intro hm0_pos (And.intro hinv_r (And.intro hinv_l ?_)))
  unfold wilsonCayley1DInv hermPart
  have hadj_smul : forall (r : QRat) (X : CMat 4 4),
      adjCM (smulCM r X) = smulCM r (adjCM X) := by
    intro r X; funext i j; dsimp only [adjCM, smulCM, smulC, conjC]
    exact qcomplex_ext rfl (qmul_neg r _).symm
  have hadj2 : forall X : CMat 4 4, adjCM (adjCM X) = X := by
    intro X; funext i j; exact (qcomplex_conj_and_normSq_identities (X i j) zeroC).1
  rw [hadj_smul, hadj2]
  have hadd_smul : forall (r : QRat) (X Y : CMat 4 4),
      addCM (smulCM r X) (smulCM r Y) = smulCM r (addCM X Y) := by
    intro r X Y; funext i j; dsimp only [addCM, smulCM, smulC, addC]
    exact qcomplex_ext (qmul_add r _ _).symm (qmul_add r _ _).symm
  rw [hadd_smul, hsmul_assoc]
  have hsum_adj : addCM (adjCM (wilsonCayley1D 0 t)) (wilsonCayley1D 0 t)
                = smulCM (2 * (1 - cayleyCos t)) (idCM 4) := by
    unfold wilsonCayley1D
    rw [(wilson_dirac_1d_normal_modulus_identity 0 (cayleyCos t) (cayleySin t)).1]
    unfold wilsonSymbol1D
    have e10 : (1 : QRat) + 0 - cayleyCos t = 1 - cayleyCos t := by rw [qadd_zero]
    rw [e10]
    funext i j
    dsimp only [addCM, subCM, smulCM, smulC, addC, subC]
    have hgen : forall x y : QRat, (x - y) + (x + y) = 2 * x := by
      intro x y; rw [qtwo_mul]; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((x - y) + (x + y)) - (x + x) = (x - x) + (x - x) + (y - y) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    apply qcomplex_ext
    . dsimp only; rw [hgen, <- qmul_assoc]
    . dsimp only; rw [hgen, <- qmul_assoc]
  rw [hsum_adj, hsmul_assoc]
  congr 1
  have hmod0_pos : 0 < wilsonCayleyModulus 0 t :=
    qadd_lt_add_of_le_of_lt (qsq_nonneg 0)
      (qdiv_pos (qmul_pos (qmul_pos (by qnum : (0 : QRat) < 4) h0_1) (qsq_pos_of_ne_zero ht))
                (cayleyDen_pos t))
  have hmod0_eq : wilsonCayleyModulus 0 t = 2 * (1 - cayleyCos t) := by
    unfold wilsonCayleyModulus
    rw [qzero_mul, qzero_add, qadd_zero, qmul_one, (cayley_circle_unit_and_gap_identities t).2.2.1]
    unfold qdiv
    have e4 : (4 : QRat) * (t * t) = 2 * (2 * (t * t)) := by
      have e42 : (4 : QRat) = 2 * 2 := by qnum
      rw [e42, qmul_assoc]
    rw [e4, qmul_assoc]
  apply congrArg (fun r => smulCM r (idCM 4))
  rw [qmul_assoc, <- hmod0_eq, qinv_qmul_cancel, qmul_one]

/-- 4-axis sum on `Fin 4 -> QRat`. -/
def sum4Q (f : Fin 4 -> QRat) : QRat :=
  (f CliffordMajoranaGW.i0 + f CliffordMajoranaGW.i1)
  + (f CliffordMajoranaGW.i2 + f CliffordMajoranaGW.i3)

/-- 4D Euclidean Dirac slash `sum_{mu=0}^3 s_mu gamma_mu` over `CMat 4 4`. -/
def diracSlash4 (s : Fin 4 -> QRat) : CMat 4 4 :=
  addCM (addCM (smulCM (s CliffordMajoranaGW.i0) (gammaC CliffordMajoranaGW.i0))
               (smulCM (s CliffordMajoranaGW.i1) (gammaC CliffordMajoranaGW.i1)))
        (addCM (smulCM (s CliffordMajoranaGW.i2) (gammaC CliffordMajoranaGW.i2))
               (smulCM (s CliffordMajoranaGW.i3) (gammaC CliffordMajoranaGW.i3)))

/-- Full 4D `4 x 4` Wilson-Dirac momentum-space symbol
    `D_{4D}(m, c, s) = (m + sum_{mu=0}^3 (1 - c_mu)) I_4 + i sum_{mu=0}^3 s_mu gamma_mu`. -/
def wilsonSymbol4D (m : QRat) (c s : Fin 4 -> QRat) : CMat 4 4 :=
  addCM (smulCM (m + sum4Q (fun mu => 1 - c mu)) (idCM 4))
        (smulCCM iC (diracSlash4 s))

private theorem anticommuting_pair_sq {n : Nat}
    (r s p_sq q_sq : QRat) (P Q : CMat n n)
    (hP_sq : mulCM P P = smulCM p_sq (idCM n))
    (hQ_sq : mulCM Q Q = smulCM q_sq (idCM n))
    (hanti : addCM (mulCM P Q) (mulCM Q P) = zeroCM n n) :
    mulCM (addCM (smulCM r P) (smulCM s Q)) (addCM (smulCM r P) (smulCM s Q))
    = smulCM (r * r * p_sq + s * s * q_sq) (idCM n) := by
  rw [mulCM_add_right, mulCM_add_left, mulCM_add_left,
      smulCM_mul_smulCM, smulCM_mul_smulCM, smulCM_mul_smulCM, smulCM_mul_smulCM,
      hP_sq, hQ_sq]
  have hrs : r * s = s * r := qmul_comm r s
  rw [hrs]
  have hmid_zero : addCM (smulCM (s * r) (mulCM P Q)) (smulCM (s * r) (mulCM Q P))
                 = zeroCM n n := by
    have hpull : addCM (smulCM (s * r) (mulCM P Q)) (smulCM (s * r) (mulCM Q P))
               = smulCM (s * r) (addCM (mulCM P Q) (mulCM Q P)) := by
      funext i j; dsimp only [addCM, smulCM, smulC, addC]
      exact qcomplex_ext (qmul_add _ _ _).symm (qmul_add _ _ _).symm
    rw [hpull, hanti]
    funext i j; dsimp only [smulCM, zeroCM, smulC, zeroC]
    exact qcomplex_ext (qmul_zero _) (qmul_zero _)
  have hrearr : addCM (addCM (smulCM (r * r) (smulCM p_sq (idCM n)))
                             (smulCM (s * r) (mulCM Q P)))
                      (addCM (smulCM (s * r) (mulCM P Q))
                             (smulCM (s * s) (smulCM q_sq (idCM n))))
              = addCM (addCM (smulCM (r * r) (smulCM p_sq (idCM n)))
                             (smulCM (s * s) (smulCM q_sq (idCM n))))
                      (addCM (smulCM (s * r) (mulCM P Q))
                             (smulCM (s * r) (mulCM Q P))) := by
    funext i j; dsimp only [addCM, addC]
    have h4 : forall a b c d : QRat, (a + b) + (c + d) = (a + d) + (c + b) := by
      intro a b c d; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((a + b) + (c + d)) - ((a + d) + (c + b))
               = (a - a) + (b - b) + (c - c) + (d - d) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact qcomplex_ext (h4 _ _ _ _) (h4 _ _ _ _)
  rw [hrearr, hmid_zero, addCM_zero]
  funext i j
  dsimp only [addCM, smulCM, smulC, addC]
  rw [<- qmul_assoc (r * r) p_sq, <- qmul_assoc (s * s) q_sq,
      <- qmul_assoc (r * r) p_sq, <- qmul_assoc (s * s) q_sq,
      <- qadd_mul, <- qadd_mul]

/-- **Theorem 21:** Exact 4D `4 x 4` Wilson-Dirac normal modulus identity
    `D_{4D}^* D_{4D} = D_{4D} D_{4D}^* = ((m + sum (1 - c_mu))^2 + sum s_mu^2) I_4`
    and spinor real quadratic form. -/
theorem wilson_symbol_4d_normal_modulus_identity
    (m : QRat) (c s : Fin 4 -> QRat) :
    let D4 := wilsonSymbol4D m c s
    let a := m + sum4Q (fun mu => 1 - c mu)
    let s_sq := sum4Q (fun mu => s mu * s mu)
    mulCM (adjCM D4) D4 = smulCM (a * a + s_sq) (idCM 4)
    /\ mulCM D4 (adjCM D4) = smulCM (a * a + s_sq) (idCM 4)
    /\ (forall psi : CVec 4, reQuadForm psi D4 = a * vecNormSq psi) := by
  have hadj_add : forall X Y : CMat 4 4, adjCM (addCM X Y) = addCM (adjCM X) (adjCM Y) := by
    intro X Y; funext i j; exact (qcomplex_conj_and_normSq_identities (X j i) (Y j i)).2.1
  have hslash_adj : adjCM (diracSlash4 s) = diracSlash4 s := by
    unfold diracSlash4
    rw [hadj_add, hadj_add, hadj_add,
        smulCM_adj _ _ (gammaC_hermitian_and_clifford.1 CliffordMajoranaGW.i0),
        smulCM_adj _ _ (gammaC_hermitian_and_clifford.1 CliffordMajoranaGW.i1),
        smulCM_adj _ _ (gammaC_hermitian_and_clifford.1 CliffordMajoranaGW.i2),
        smulCM_adj _ _ (gammaC_hermitian_and_clifford.1 CliffordMajoranaGW.i3)]
  let i0 := CliffordMajoranaGW.i0
  let i1 := CliffordMajoranaGW.i1
  let i2 := CliffordMajoranaGW.i2
  let i3 := CliffordMajoranaGW.i3
  have hg_sq : forall mu : Fin 4, mulCM (gammaC mu) (gammaC mu) = smulCM 1 (idCM 4) := by
    intro mu; rw [gammaC_hermitian_and_clifford.2.1 mu]
    funext i j; dsimp only [smulCM, smulC]; exact qcomplex_ext (qone_mul _).symm (qone_mul _).symm
  have h01 := anticommuting_pair_sq (s i0) (s i1) 1 1 (gammaC i0) (gammaC i1)
    (hg_sq i0) (hg_sq i1) (gammaC_hermitian_and_clifford.2.2 i0 i1 (by decide))
  have h23 := anticommuting_pair_sq (s i2) (s i3) 1 1 (gammaC i2) (gammaC i3)
    (hg_sq i2) (hg_sq i3) (gammaC_hermitian_and_clifford.2.2 i2 i3 (by decide))
  rw [qmul_one, qmul_one] at h01 h23
  let P01 := addCM (smulCM (s i0) (gammaC i0)) (smulCM (s i1) (gammaC i1))
  let P23 := addCM (smulCM (s i2) (gammaC i2)) (smulCM (s i3) (gammaC i3))
  have hanti_pairs : addCM (mulCM P01 P23) (mulCM P23 P01) = zeroCM 4 4 := by
    dsimp only [P01, P23]
    rw [mulCM_add_right P01, mulCM_add_left, mulCM_add_left,
        mulCM_add_left _ _ P01, mulCM_add_right, mulCM_add_right]
    simp only [smulCM_mul_smulCM]
    have ha02 := gammaC_hermitian_and_clifford.2.2 i0 i2 (by decide)
    have ha03 := gammaC_hermitian_and_clifford.2.2 i0 i3 (by decide)
    have ha12 := gammaC_hermitian_and_clifford.2.2 i1 i2 (by decide)
    have ha13 := gammaC_hermitian_and_clifford.2.2 i1 i3 (by decide)
    have hpair0 : forall (u v : QRat) (X Y : CMat 4 4),
        addCM (mulCM X Y) (mulCM Y X) = zeroCM 4 4 ->
        forall i j : Fin 4,
          addC (smulCM (u * v) (mulCM X Y) i j) (smulCM (v * u) (mulCM Y X) i j) = zeroC := by
      intro u v X Y h0 i j
      have hc : v * u = u * v := qmul_comm v u
      rw [hc]
      have hij : addC (mulCM X Y i j) (mulCM Y X i j) = zeroC := congrFun (congrFun h0 i) j
      dsimp only [smulCM, smulC, addC]
      rw [<- qmul_add, <- qmul_add]
      have hr : (mulCM X Y i j).re + (mulCM Y X i j).re = 0 := congrArg QComplex.re hij
      have hi : (mulCM X Y i j).im + (mulCM Y X i j).im = 0 := congrArg QComplex.im hij
      simp only [hr, hi, qmul_zero]; rfl
    funext i j
    have p02 := hpair0 (s i0) (s i2) (gammaC i0) (gammaC i2) ha02 i j
    have p12 := hpair0 (s i1) (s i2) (gammaC i1) (gammaC i2) ha12 i j
    have p03 := hpair0 (s i0) (s i3) (gammaC i0) (gammaC i3) ha03 i j
    have p13 := hpair0 (s i1) (s i3) (gammaC i1) (gammaC i3) ha13 i j
    dsimp only [addCM]
    have hp4 : forall p q r t : QComplex,
        addC (addC p q) (addC r t) = addC (addC p r) (addC q t) := by
      intro p q r t
      rw [addC_assoc p q, <- addC_assoc q r t, addC_comm q r, addC_assoc r q t, <- addC_assoc]
    rw [hp4, hp4 (smulCM _ _ i j), hp4 (smulCM (s i0 * s i3) _ i j),
        p02, p12, p03, p13]
    simp only [addC_zero]; rfl
  have hslash_sq : mulCM (diracSlash4 s) (diracSlash4 s)
                 = smulCM (sum4Q (fun mu => s mu * s mu)) (idCM 4) := by
    have hsm1 : forall X : CMat 4 4, smulCM 1 X = X := by
      intro X; funext i j; dsimp only [smulCM, smulC]; exact qcomplex_ext (qone_mul _) (qone_mul _)
    have hall := anticommuting_pair_sq 1 1
      (s i0 * s i0 + s i1 * s i1) (s i2 * s i2 + s i3 * s i3)
      P01 P23 h01 h23 hanti_pairs
    rw [hsm1 P01, hsm1 P23, qone_mul, qone_mul, qone_mul] at hall
    exact hall
  have hnorm := normal_scalar_plus_i_hermitian
    (m + sum4Q (fun mu => 1 - c mu))
    (sum4Q (fun mu => s mu * s mu))
    (diracSlash4 s) hslash_adj hslash_sq
  dsimp only at hnorm
  refine And.intro ?_ (And.intro ?_ hnorm.2.2.2.2)
  . dsimp only [wilsonSymbol4D]; rw [hnorm.1]; exact hnorm.2.1
  . dsimp only [wilsonSymbol4D]; rw [hnorm.1]; exact hnorm.2.2.1

/-- **Theorem 22:** Physical infrared (`c = 1, s = 0`) vs Brillouin doubler corner separation:
    `D_0(m, 1, 0) = m I_4`, 1D doubler `D_0(m, -1, 0) = (2 + m) I_4` with gap `(2 + m)^2 - m^2 = 4(1 + m)`,
    and 4D `(pi, pi, pi, pi)` corner `D_{4D}(m, -1, 0) = (8 + m) I_4` with strict gap
    `(8 + m)^2 - m^2 = 16(4 + m) > 0` for `m > -4`. -/
theorem wilson_doubler_corner_separation (m : QRat) :
    wilsonSymbol1D m 1 0 = smulCM m (idCM 4)
    /\ wilsonSymbol1D m (-1) 0 = smulCM (2 + m) (idCM 4)
    /\ (2 + m) * (2 + m) - m * m = 4 * (1 + m)
    /\ wilsonSymbol4D m (fun _ => 1) (fun _ => 0) = smulCM m (idCM 4)
    /\ wilsonSymbol4D m (fun _ => -1) (fun _ => 0) = smulCM (8 + m) (idCM 4)
    /\ mulCM (adjCM (wilsonSymbol4D m (fun _ => -1) (fun _ => 0)))
             (wilsonSymbol4D m (fun _ => -1) (fun _ => 0))
       = smulCM ((8 + m) * (8 + m)) (idCM 4)
    /\ (8 + m) * (8 + m) - m * m = 16 * (4 + m)
    /\ (-4 < m -> m * m < (8 + m) * (8 + m)) := by
  have hi0_zero : forall X : CMat 4 4, smulCCM iC (smulCM 0 X) = zeroCM 4 4 := by
    intro X; funext i j; dsimp only [smulCCM, smulCM, smulC, zeroCM]
    rw [qzero_mul, qzero_mul]; exact mulC_zero iC
  have hslash0 : diracSlash4 (fun _ => 0) = zeroCM 4 4 := by
    unfold diracSlash4
    have hs0 : forall X : CMat 4 4, smulCM 0 X = zeroCM 4 4 := by
      intro X; funext i j; dsimp only [smulCM, smulC, zeroCM, zeroC]; rw [qzero_mul, qzero_mul]
    simp only [hs0, addCM_zero]
  have hi_zero4 : smulCCM iC (zeroCM 4 4) = zeroCM 4 4 := by
    funext i j; exact mulC_zero iC
  have hir1 : wilsonSymbol1D m 1 0 = smulCM m (idCM 4) := by
    unfold wilsonSymbol1D
    rw [hi0_zero, addCM_zero]
    apply congrArg (fun r => smulCM r (idCM 4))
    apply (qsub_eq_zero_iff _ _).mp
    have eq0 : (1 + m - 1) - m = (1 - 1) + (m - m) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]
  have hdb1 : wilsonSymbol1D m (-1) 0 = smulCM (2 + m) (idCM 4) := by
    unfold wilsonSymbol1D
    rw [hi0_zero, addCM_zero]
    apply congrArg (fun r => smulCM r (idCM 4))
    have e2 : (2 : QRat) = 1 + 1 := by qnum
    rw [e2, qsub_eq_add_neg, qneg_neg]
    apply (qsub_eq_zero_iff _ _).mp
    have eq0 : ((1 + m) + 1) - ((1 + 1) + m) = (1 - 1) + (1 - 1) + (m - m) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]
  have hgap1 : (2 + m) * (2 + m) - m * m = 4 * (1 + m) := by
    rw [qadd_mul, qmul_add, qmul_add, qmul_add 4 1 m, qmul_one]
    have e22 : (2 : QRat) * 2 = 4 := by qnum
    have e2m : 2 * m + m * 2 = 4 * m := by
      rw [qmul_comm m 2, <- qadd_mul]
      have e2p2 : (2 : QRat) + 2 = 4 := by qnum
      rw [e2p2]
    rw [e22]
    let MM := m * m; let FM := 4 * m
    have eL : (4 + 2 * m) + (m * 2 + MM) = 4 + FM + MM := by
      dsimp only [FM]; rw [<- e2m]
      apply (qsub_eq_zero_iff _ _).mp
      let A := 2 * m; let B := m * 2
      have eq0 : ((4 + A) + (B + MM)) - ((4 + (A + B)) + MM)
               = (4 - 4) + (A - A) + (B - B) + (MM - MM) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [eL]
    apply (qsub_eq_zero_iff _ _).mp
    have eq0 : ((4 + FM + MM) - MM) - (4 + FM) = (4 - 4) + (FM - FM) + (MM - MM) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]
  have hir4 : wilsonSymbol4D m (fun _ => 1) (fun _ => 0) = smulCM m (idCM 4) := by
    unfold wilsonSymbol4D sum4Q
    rw [hslash0, hi_zero4, addCM_zero]
    simp only [qsub_self, qadd_zero]
  have hdb4 : wilsonSymbol4D m (fun _ => -1) (fun _ => 0) = smulCM (8 + m) (idCM 4) := by
    unfold wilsonSymbol4D sum4Q
    rw [hslash0, hi_zero4, addCM_zero]
    apply congrArg (fun r => smulCM r (idCM 4))
    have e8 : ((1 - (-1 : QRat)) + (1 - (-1))) + ((1 - (-1)) + (1 - (-1))) = 8 := by qnum
    rw [e8, qadd_comm]
  have hmod4 : mulCM (adjCM (wilsonSymbol4D m (fun _ => -1) (fun _ => 0)))
                     (wilsonSymbol4D m (fun _ => -1) (fun _ => 0))
             = smulCM ((8 + m) * (8 + m)) (idCM 4) := by
    have h := (wilson_symbol_4d_normal_modulus_identity m (fun _ => -1) (fun _ => 0)).1
    rw [h]
    apply congrArg (fun r => smulCM r (idCM 4))
    unfold sum4Q
    have e8 : ((1 - (-1 : QRat)) + (1 - (-1))) + ((1 - (-1)) + (1 - (-1))) = 8 := by qnum
    have e0 : ((0 : QRat) * 0 + 0 * 0) + (0 * 0 + 0 * 0) = 0 := by qnum
    rw [e8, e0, qadd_zero, qadd_comm m 8]
  have hgap4 : (8 + m) * (8 + m) - m * m = 16 * (4 + m) := by
    rw [qadd_mul, qmul_add, qmul_add, qmul_add 16 4 m]
    have e88 : (8 : QRat) * 8 = 64 := by qnum
    have e164 : (16 : QRat) * 4 = 64 := by qnum
    have e8m : 8 * m + m * 8 = 16 * m := by
      rw [qmul_comm m 8, <- qadd_mul]
      have e8p8 : (8 : QRat) + 8 = 16 := by qnum
      rw [e8p8]
    rw [e88, e164]
    let MM := m * m; let SM := 16 * m
    have eL : (64 + 8 * m) + (m * 8 + MM) = 64 + SM + MM := by
      dsimp only [SM]; rw [<- e8m]
      apply (qsub_eq_zero_iff _ _).mp
      let A := 8 * m; let B := m * 8
      have eq0 : ((64 + A) + (B + MM)) - ((64 + (A + B)) + MM)
               = (64 - 64) + (A - A) + (B - B) + (MM - MM) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [eL]
    apply (qsub_eq_zero_iff _ _).mp
    have eq0 : ((64 + SM + MM) - MM) - (64 + SM) = (64 - 64) + (SM - SM) + (MM - MM) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]
  refine And.intro hir1 (And.intro hdb1 (And.intro hgap1 (And.intro hir4
    (And.intro hdb4 (And.intro hmod4 (And.intro hgap4 ?_))))))
  intro hm4
  rw [<- qsub_pos_iff, hgap4]
  have h4m_pos : 0 < 4 + m := by
    have hp := (qsub_pos_iff m (-4)).mpr hm4
    have es : m - (-4) = 4 + m := by rw [qsub_eq_add_neg, qneg_neg, qadd_comm]
    rw [es] at hp; exact hp
  exact qmul_pos (by qnum : (0 : QRat) < 16) h4m_pos

/-! ## Section 4: Ratio-`L = 3` Multi-Scale RG Calendar, Reference Centering, & Signed-Mass Floor -/

private theorem powQ_pos {x : QRat} (hx : 0 < x) : forall j : Nat, 0 < powQ x j
  | 0 => by dsimp only [powQ]; qnum
  | j + 1 => by dsimp only [powQ]; exact qmul_pos hx (powQ_pos hx j)

private theorem powQ_nonneg {x : QRat} (hx : 0 <= x) : forall j : Nat, 0 <= powQ x j
  | 0 => by dsimp only [powQ]; qnum
  | j + 1 => by dsimp only [powQ]; exact qmul_nonneg hx (powQ_nonneg hx j)

private theorem qmul4_swap_mid (a b c d : QRat) :
    ((a * b) * c) * d = (a * c) * (b * d) := by qring

private theorem qmul3_swap_right (a b c : QRat) :
    (a * b) * c = (a * c) * b := by qring

/-- Ratio-`L = 3` composed Schur contact sequence `c_0 = 0`, `c_{j+1} = (1 + c_j) / 3`
    (`cliff40-01` Eq. (4)/(10), `cliff40-03` Eq. (5)-(6), `cliff40-05` Eq. (1b)/(21)). -/
def contactRatio3 : Nat -> QRat
  | 0 => 0
  | j + 1 => qdiv (1 + contactRatio3 j) 3 (by qnum)

/-- **Theorem 23:** Closed form `contactRatio3 j = (1 - 3^{-j}) / 2`, sharp interval bounds
    `1/3 <= c_j < 1/2` (`j >= 1`), and explicit discrepancy `c_2 = 4/9 != 1/9` against naive
    single-shot ratio-`3^j` contact `3^{-j}`. -/
theorem ratio3_composed_contact_closed_form_and_bounds (j : Nat) :
    let h3j_pos : 0 < powQ 3 j := powQ_pos (by qnum : (0 : QRat) < 3) j
    let inv3j := qinv (powQ 3 j) (qne_of_gt h3j_pos)
    contactRatio3 j = qdiv (1 - inv3j) 2 (by qnum)
    /\ 0 <= contactRatio3 j
    /\ contactRatio3 j < mkQ 1 2 (by decide)
    /\ (1 <= j -> mkQ 1 3 (by decide) <= contactRatio3 j)
    /\ contactRatio3 2 = mkQ 4 9 (by decide)
    /\ Ne (contactRatio3 2) (mkQ 1 9 (by decide)) := by
  have hclosed : forall k : Nat,
      contactRatio3 k
        = qdiv (1 - qinv (powQ 3 k) (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) k)))
               2 (by qnum) := by
    intro k
    induction k with
    | zero =>
      dsimp only [contactRatio3, powQ]
      have hi1 : qinv 1 (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) 0)) = 1 := by
        apply qinv_eq_of_mul_eq_one; qnum
      rw [hi1, qsub_self]
      unfold qdiv; rw [qzero_mul]
    | succ k ihk =>
      dsimp only [contactRatio3]
      rw [ihk]
      rw [eq_qdiv_iff _ _ _ (by qnum : Ne (2 : QRat) 0)]
      let ik := qinv (powQ 3 k) (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) k))
      let ik1 := qinv (powQ 3 (k + 1)) (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) (k + 1)))
      have h3_ik1 : 3 * ik1 = ik := by
        have hm := congrArg (fun z => z * ik)
          (qmul_qinv_cancel (powQ 3 (k + 1)) (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) (k + 1))))
        dsimp only [powQ] at hm
        rw [qmul4_swap_mid 3 (powQ 3 k) _ ik] at hm
        dsimp only [ik] at hm
        rw [qmul_qinv_cancel, qmul_one, qone_mul] at hm
        exact hm
      have hm_3 : qdiv (1 + qdiv (1 - ik) 2 (by qnum)) 3 (by qnum) * 2 = 1 - ik1 := by
        let LHS := qdiv (1 + qdiv (1 - ik) 2 (by qnum)) 3 (by qnum) * 2
        have hmul3 : LHS * 3 = (1 - ik1) * 3 := by
          dsimp only [LHS]
          let q3 := qdiv (1 + qdiv (1 - ik) 2 (by qnum)) 3 (by qnum)
          rw [qmul3_swap_right q3 2 3]
          dsimp only [q3]
          rw [qdiv_mul_cancel, qadd_mul, qone_mul, qdiv_mul_cancel,
              qsub_mul, qone_mul, qmul_comm ik1 3, h3_ik1]
          have hgen : forall x : QRat, 2 + (1 - x) = 3 - x := by
            intro x
            have e3 : (3 : QRat) = 2 + 1 := by qnum
            rw [e3]; apply (qsub_eq_zero_iff _ _).mp
            have eq0 : ((2 + (1 - x)) - ((2 + 1) - x)) = (2 - 2) + (1 - 1) + (x - x) := by qring
            rw [eq0]; simp only [qsub_self, qadd_zero]
          exact hgen ik
        have hm_inv := congrArg (fun z => z * qinv 3 (by qnum)) hmul3
        dsimp only at hm_inv
        rw [qmul_assoc, qmul_qinv_cancel, qmul_one, qmul_assoc, qmul_qinv_cancel, qmul_one] at hm_inv
        exact hm_inv
      exact hm_3
  have hpow_ge1 : forall k : Nat, 1 <= powQ 3 k := by
    intro k
    induction k with
    | zero => dsimp only [powQ]; exact qle_refl 1
    | succ k ihk =>
      dsimp only [powQ]
      have hm := qmul_le_mul_of_nonneg_left ihk (by qnum : (0 : QRat) <= 3)
      rw [qmul_one] at hm
      exact qle_trans (by qnum : (1 : QRat) <= 3) hm
  let h3j_pos : 0 < powQ 3 j := powQ_pos (by qnum : (0 : QRat) < 3) j
  let inv3j := qinv (powQ 3 j) (qne_of_gt h3j_pos)
  have hinv_le1 : inv3j <= 1 := by
    have hm := qmul_le_mul_of_nonneg_right (hpow_ge1 j) (qle_of_lt (qinv_pos h3j_pos))
    rw [qone_mul] at hm
    dsimp only [inv3j]
    rw [qmul_qinv_cancel] at hm
    exact hm
  have hnn : 0 <= contactRatio3 j := by
    rw [hclosed j]
    exact qdiv_nonneg ((qsub_nonneg_iff 1 inv3j).mpr hinv_le1) (by qnum : (0 : QRat) < 2)
  have hlt_half : contactRatio3 j < mkQ 1 2 (by decide) := by
    rw [hclosed j, <- qsub_pos_iff]
    have hd : mkQ 1 2 (by decide) - qdiv (1 - inv3j) 2 (by qnum)
            = qdiv inv3j 2 (by qnum) := by
      rw [eq_qdiv_iff _ _ _ (by qnum : Ne (2 : QRat) 0), qsub_mul, qdiv_mul_cancel]
      have eh2 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
      rw [eh2]
      have hgen : forall x : QRat, 1 - (1 - x) = x := by
        intro x; apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (1 - (1 - x)) - x = (1 - 1) + (x - x) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      exact hgen inv3j
    rw [hd]
    exact qdiv_pos (qinv_pos h3j_pos) (by qnum : (0 : QRat) < 2)
  have hge_third : 1 <= j -> mkQ 1 3 (by decide) <= contactRatio3 j := by
    cases j with
    | zero => intro h10; exact False.elim (Nat.not_succ_le_zero 0 h10)
    | succ j' =>
      intro _
      have hnn' : 0 <= contactRatio3 j' := by
        rw [hclosed j']
        have h3j'_pos : 0 < powQ 3 j' := powQ_pos (by qnum : (0 : QRat) < 3) j'
        have hi' : qinv (powQ 3 j') (qne_of_gt h3j'_pos) <= 1 := by
          have hm := qmul_le_mul_of_nonneg_right (hpow_ge1 j') (qle_of_lt (qinv_pos h3j'_pos))
          rw [qone_mul, qmul_qinv_cancel] at hm; exact hm
        exact qdiv_nonneg ((qsub_nonneg_iff 1 _).mpr hi') (by qnum : (0 : QRat) < 2)
      dsimp only [contactRatio3]
      rw [le_qdiv_iff (by qnum : (0 : QRat) < 3)]
      have e13 : mkQ 1 3 (by decide) * 3 = 1 := by qnum
      rw [e13]
      have hm := qadd_le_add_right hnn' 1
      rw [qzero_add, qadd_comm] at hm
      exact hm
  have hc2 : contactRatio3 2 = mkQ 4 9 (by decide) := by
    dsimp only [contactRatio3]; qnum
  refine And.intro (hclosed j) (And.intro hnn (And.intro hlt_half (And.intro hge_third
    (And.intro hc2 (by rw [hc2]; qnum)))))

/-- Single-step ratio-`3` mass renormalization map `m |-> 3 m / (1 + m)` (`m >= 0`) and its
    `j`-fold iterate (`cliff40-01` Eqs. (4)-(5)). -/
def rgMassStep3 (m : QRat) (hm : 0 <= m) : QRat :=
  qdiv (3 * m) (1 + m)
    (qne_of_gt (qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) hm))

theorem rgMassStep3_nonneg (m : QRat) (hm : 0 <= m) : 0 <= rgMassStep3 m hm :=
  qdiv_nonneg (qmul_nonneg (by qnum : (0 : QRat) <= 3) hm)
    (qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) hm)

def rgMassStep3Sub (x : { m : QRat // 0 <= m }) : { m : QRat // 0 <= m } :=
  Subtype.mk (rgMassStep3 x.1 x.2) (rgMassStep3_nonneg x.1 x.2)

def rgMassIter3Sub : Nat -> { m : QRat // 0 <= m } -> { m : QRat // 0 <= m }
  | 0, x => x
  | j + 1, x => rgMassStep3Sub (rgMassIter3Sub j x)

def rgMassIter3 (j : Nat) (m : QRat) (hm : 0 <= m) : QRat :=
  (rgMassIter3Sub j (Subtype.mk m hm)).1

/-- **Theorem 24:** Exact `j`-step semigroup law `rgMassIter3 j m = 3^j m / (1 + c_j 3^j m)`
    and two-step discrepancy `9 m / (1 + 4 m) != 9 m / (1 + m)` for `m > 0`. -/
theorem ratio3_effective_mass_rg_map_composition
    (j : Nat) (m : QRat) (hm : 0 <= m) :
    let P_j := powQ 3 j * m
    let hc_nn : 0 <= contactRatio3 j := (ratio3_composed_contact_closed_form_and_bounds j).2.1
    let hden_pos : 0 < 1 + contactRatio3 j * P_j :=
      qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1)
        (qmul_nonneg hc_nn (qmul_nonneg (powQ_nonneg (by qnum : (0 : QRat) <= 3) j) hm))
    rgMassIter3 j m hm = qdiv P_j (1 + contactRatio3 j * P_j) (qne_of_gt hden_pos)
    /\ (0 < m ->
          let h1_4m : 0 < 1 + 4 * m :=
            qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1)
              (qmul_nonneg (by qnum : (0 : QRat) <= 4) hm)
          let h1_m : 0 < 1 + m :=
            qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) hm
          rgMassIter3 2 m hm = qdiv (9 * m) (1 + 4 * m) (qne_of_gt h1_4m)
          /\ Ne (rgMassIter3 2 m hm) (qdiv (9 * m) (1 + m) (qne_of_gt h1_m))) := by
  have hsemi : forall k : Nat,
      let P_k := powQ 3 k * m
      let hc_nn : 0 <= contactRatio3 k := (ratio3_composed_contact_closed_form_and_bounds k).2.1
      let hden : 0 < 1 + contactRatio3 k * P_k :=
        qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1)
          (qmul_nonneg hc_nn (qmul_nonneg (powQ_nonneg (by qnum : (0 : QRat) <= 3) k) hm))
      rgMassIter3 k m hm = qdiv P_k (1 + contactRatio3 k * P_k) (qne_of_gt hden) := by
    intro k
    induction k with
    | zero =>
      dsimp only [rgMassIter3, rgMassIter3Sub, contactRatio3, powQ]
      rw [eq_qdiv_iff]
      rw [qzero_mul, qadd_zero, qmul_one, qone_mul]
    | succ k ihk =>
      dsimp only at ihk
      dsimp only [rgMassIter3, rgMassIter3Sub, rgMassStep3Sub, rgMassStep3]
      let P_k := powQ 3 k * m
      let c_k := contactRatio3 k
      let P_k1 := powQ 3 (k + 1) * m
      let c_k1 := contactRatio3 (k + 1)
      have hc_nn : 0 <= c_k := (ratio3_composed_contact_closed_form_and_bounds k).2.1
      have hDk_pos : 0 < 1 + c_k * P_k :=
        qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1)
          (qmul_nonneg hc_nn (qmul_nonneg (powQ_nonneg (by qnum : (0 : QRat) <= 3) k) hm))
      have hc1_nn : 0 <= c_k1 := (ratio3_composed_contact_closed_form_and_bounds (k + 1)).2.1
      have hDk1_pos : 0 < 1 + c_k1 * P_k1 :=
        qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1)
          (qmul_nonneg hc1_nn (qmul_nonneg (powQ_nonneg (by qnum : (0 : QRat) <= 3) (k + 1)) hm))
      let m_k := (rgMassIter3Sub k (Subtype.mk m hm)).1
      have hmk_nn : 0 <= m_k := (rgMassIter3Sub k (Subtype.mk m hm)).2
      have h1mk_pos : 0 < 1 + m_k := qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) hmk_nn
      change qdiv (3 * m_k) (1 + m_k) (qne_of_gt h1mk_pos)
           = qdiv P_k1 (1 + c_k1 * P_k1) (qne_of_gt hDk1_pos)
      rw [qdiv_eq_qdiv_iff]
      have hmk_eq : m_k = qdiv P_k (1 + c_k * P_k) (qne_of_gt hDk_pos) := ihk
      have hden_id : 1 + c_k1 * P_k1 = (1 + m_k) * (1 + c_k * P_k) := by
        rw [qadd_mul, qone_mul, hmk_eq, qdiv_mul_cancel]
        dsimp only [c_k1, contactRatio3, P_k1, powQ]
        have heq_cp : qdiv (1 + c_k) 3 (by qnum) * ((3 * powQ 3 k) * m)
                    = (1 + c_k) * P_k := by
          let qc := qdiv (1 + c_k) 3 (by qnum)
          have h4 : forall q a b c : QRat, q * ((a * b) * c) = (q * a) * (b * c) := by
            intro q a b c; qring
          rw [h4 qc 3 (powQ 3 k) m]
          dsimp only [qc]; rw [qdiv_mul_cancel]
        rw [heq_cp, qadd_mul, qone_mul]
        have hgen : forall a b : QRat, 1 + (a + b) = (1 + b) + a := by
          intro a b; apply (qsub_eq_zero_iff _ _).mp
          have eq0 : (1 + (a + b)) - ((1 + b) + a) = (1 - 1) + (a - a) + (b - b) := by qring
          rw [eq0]; simp only [qsub_self, qadd_zero]
        exact hgen P_k (c_k * P_k)
      have hnum_id : P_k1 = (3 * m_k) * (1 + c_k * P_k) := by
        rw [qmul_assoc, hmk_eq, qdiv_mul_cancel]
        dsimp only [P_k1, P_k, powQ]
        exact qmul_assoc 3 (powQ 3 k) m
      rw [hden_id, hnum_id]
      have hswap : forall a b c : QRat, a * (b * c) = (a * c) * b := by
        intro a b c; qring
      exact hswap (3 * m_k) (1 + m_k) (1 + c_k * P_k)
  refine And.intro (hsemi j) ?_
  intro hm_pos
  dsimp only
  have h1_4m : 0 < 1 + 4 * m :=
    qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1)
      (qmul_nonneg (by qnum : (0 : QRat) <= 4) hm)
  have h1_m : 0 < 1 + m := qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) hm
  have hm2 : rgMassIter3 2 m hm = qdiv (9 * m) (1 + 4 * m) (qne_of_gt h1_4m) := by
    have hs2 := hsemi 2
    dsimp only at hs2
    rw [hs2]
    rw [qdiv_eq_qdiv_iff]
    have hp2 : powQ 3 2 = 9 := by dsimp only [powQ]; qnum
    have hc2 := (ratio3_composed_contact_closed_form_and_bounds 2).2.2.2.2.1
    have h49 : mkQ 4 9 (by decide) * (9 * m) = 4 * m := by
      rw [<- qmul_assoc]
      have e : mkQ 4 9 (by decide) * 9 = 4 := by qnum
      rw [e]
    simp only [hp2, hc2, h49]
  refine And.intro hm2 ?_
  rw [hm2]
  intro heq
  have hcross := (qdiv_eq_qdiv_iff _ _ _ _ _ _).mp heq
  simp only [qmul_add, qmul_one] at hcross
  have hdiff : ((9 * m) + (9 * m) * m) - ((9 * m) + (9 * m) * (4 * m)) = 0 :=
    (qsub_eq_zero_iff _ _).mpr hcross
  have hexp : ((9 * m) + (9 * m) * m) - ((9 * m) + (9 * m) * (4 * m)) = -(27 * (m * m)) := by
    have e36 : (9 * m) * (4 * m) = 36 * (m * m) := by
      have n36 : (9 : QRat) * 4 = 36 := by qnum
      have ea : (9 * m) * (4 * m) = (9 * 4) * (m * m) := by qring
      rw [ea, n36]
    have e9 : (9 * m) * m = 9 * (m * m) := qmul_assoc 9 m m
    rw [e36, e9]
    have e36_split : (36 : QRat) * (m * m) = 9 * (m * m) + 27 * (m * m) := by
      have n : (36 : QRat) = 9 + 27 := by qnum
      rw [n, qadd_mul]
    rw [e36_split]
    let A := 9 * m; let B := 9 * (m * m); let C := 27 * (m * m)
    apply (qsub_eq_zero_iff _ _).mp
    have eq0 : ((A + B) - (A + (B + C))) - (-C) = (A - A) + (B - B) + (C - C) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]
  rw [hexp] at hdiff
  have hpos27 : 0 < 27 * (m * m) :=
    qmul_pos (by qnum : (0 : QRat) < 27) (qsq_pos_of_ne_zero (qne_of_gt hm_pos))
  have hm_neg := congrArg Neg.neg hdiff
  rw [qneg_neg, qneg_zero] at hm_neg
  exact (qne_of_gt hpos27) hm_neg

def sumRangeQ (f : Nat -> QRat) : Nat -> QRat
  | 0 => 0
  | n + 1 => sumRangeQ f n + f n

/-- **Theorem 25:** Multi-scale ratio-`L = 3` RG calendar geometric step-budget sum
    `sum_{j < N_RG} 3^{-j} = 3(1 - 3^{-N_RG})/2 < 3/2` and weighted scale-step budget. -/
theorem ratio3_calendar_geometric_budget_sum (N_RG : Nat) :
    let inv3 := fun j : Nat =>
      qinv (powQ 3 j) (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) j))
    sumRangeQ inv3 N_RG = qdiv (3 * (1 - inv3 N_RG)) 2 (by qnum)
    /\ sumRangeQ inv3 N_RG < mkQ 3 2 (by decide)
    /\ (forall (b : Nat -> QRat) (B0 : QRat),
          0 <= B0 ->
          (forall s : Nat, s < N_RG -> 0 <= b s /\ b s <= B0 * inv3 (N_RG - 1 - s)) ->
          sumRangeQ b N_RG <= mkQ 3 2 (by decide) * B0) := by
  let inv3 := fun j : Nat =>
    qinv (powQ 3 j) (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) j))
  have hsum : forall K : Nat,
      sumRangeQ inv3 K = qdiv (3 * (1 - inv3 K)) 2 (by qnum) := by
    intro K
    induction K with
    | zero =>
      dsimp only [sumRangeQ, inv3, powQ]
      have hi1 : qinv 1 (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) 0)) = 1 := by
        apply qinv_eq_of_mul_eq_one; qnum
      rw [hi1, qsub_self, qmul_zero]
      unfold qdiv; rw [qzero_mul]
    | succ K ihK =>
      dsimp only [sumRangeQ]
      rw [ihK, eq_qdiv_iff _ _ _ (by qnum : Ne (2 : QRat) 0), qadd_mul, qdiv_mul_cancel]
      have h3_ik1 : 3 * inv3 (K + 1) = inv3 K := by
        dsimp only [inv3]
        have hm := congrArg (fun z => z * qinv (powQ 3 K) (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) K)))
          (qmul_qinv_cancel (powQ 3 (K + 1)) (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) (K + 1))))
        dsimp only [powQ] at hm
        let iK := qinv (powQ 3 K) (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) K))
        let iK1 := qinv (3 * powQ 3 K) (qne_of_gt (powQ_pos (by qnum : (0 : QRat) < 3) (K + 1)))
        rw [qmul4_swap_mid 3 (powQ 3 K) iK1 iK] at hm
        dsimp only [iK] at hm
        rw [qmul_qinv_cancel, qmul_one, qone_mul] at hm
        exact hm
      simp only [qmul_sub, qmul_one, h3_ik1]
      have hgen : forall x : QRat, (3 - 3 * x) + x * 2 = 3 - x := by
        intro x
        rw [qmul_two]
        have e3_split : (3 : QRat) * x = (x + x) + x := by
          have n3 : (3 : QRat) = (1 + 1) + 1 := by qnum
          rw [n3, qadd_mul, qadd_mul, qone_mul]
        rw [e3_split]
        apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (((3 - ((x + x) + x)) + (x + x)) - (3 - x))
                 = (3 - 3) + (x - x) + (x - x) + (x - x) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      exact hgen (inv3 K)
  have hlt : sumRangeQ inv3 N_RG < mkQ 3 2 (by decide) := by
    rw [hsum N_RG, <- qsub_pos_iff]
    have hd : mkQ 3 2 (by decide) - qdiv (3 * (1 - inv3 N_RG)) 2 (by qnum)
            = qdiv (3 * inv3 N_RG) 2 (by qnum) := by
      rw [eq_qdiv_iff _ _ _ (by qnum : Ne (2 : QRat) 0), qsub_mul, qdiv_mul_cancel, qmul_sub, qmul_one]
      have e32 : mkQ 3 2 (by decide) * 2 = 3 := by qnum
      rw [e32]
      have hgen : forall x : QRat, 3 - (3 - x) = x := by
        intro x; apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (3 - (3 - x)) - x = (3 - 3) + (x - x) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      exact hgen (3 * inv3 N_RG)
    rw [hd]
    exact qdiv_pos (qmul_pos (by qnum : (0 : QRat) < 3)
      (qinv_pos (powQ_pos (by qnum : (0 : QRat) < 3) N_RG))) (by qnum : (0 : QRat) < 2)
  refine And.intro (hsum N_RG) (And.intro hlt ?_)
  intro b B0 hB0 hb_bd
  have hshift_sum : forall (g : Nat -> QRat) (K : Nat),
      sumRangeQ (fun s => g (s + 1)) K + g 0 = sumRangeQ g (K + 1) := by
    intro g K
    induction K with
    | zero => rfl
    | succ K ihK =>
      dsimp only [sumRangeQ]
      have hassoc : (sumRangeQ (fun s => g (s + 1)) K + g (K + 1)) + g 0
                  = (sumRangeQ (fun s => g (s + 1)) K + g 0) + g (K + 1) := by
        rw [qadd_assoc, qadd_comm (g (K + 1)) (g 0), <- qadd_assoc]
      rw [hassoc, ihK]; rfl
  have hrev_sum : forall (K : Nat) (g : Nat -> QRat),
      sumRangeQ (fun s => g (K - 1 - s)) K = sumRangeQ g K := by
    intro K
    induction K with
    | zero => intro _; rfl
    | succ K ihK =>
      intro g
      dsimp only [sumRangeQ]
      have hK_self : K + 1 - 1 - K = 0 := by omega
      rw [hK_self]
      have hcong : forall M : Nat, M <= K ->
          sumRangeQ (fun s => g (K + 1 - 1 - s)) M
          = sumRangeQ (fun s => g (K - 1 - s + 1)) M := by
        intro M hMK
        induction M with
        | zero => rfl
        | succ M ihM =>
          dsimp only [sumRangeQ]
          rw [ihM (Nat.le_of_succ_le hMK)]
          have hidx : K + 1 - 1 - M = K - 1 - M + 1 := by omega
          rw [hidx]
      rw [hcong K (Nat.le_refl K), ihK (fun j => g (j + 1)), hshift_sum g K]; rfl
  have hmono_sum : forall K : Nat, K <= N_RG ->
      sumRangeQ b K <= B0 * sumRangeQ (fun s => inv3 (N_RG - 1 - s)) K := by
    intro K hK
    induction K with
    | zero => dsimp only [sumRangeQ]; rw [qmul_zero]; exact qle_refl 0
    | succ K ihK =>
      dsimp only [sumRangeQ]
      rw [qmul_add]
      exact qadd_le_add (ihK (Nat.le_of_succ_le hK)) (hb_bd K hK).2
  have h1 := hmono_sum N_RG (Nat.le_refl N_RG)
  rw [hrev_sum N_RG inv3] at h1
  have h2 := qmul_le_mul_of_nonneg_left (qle_of_lt hlt) hB0
  rw [qmul_comm B0 (mkQ 3 2 (by decide))] at h2
  exact qle_trans h1 h2

/-- **Theorem 26:** Exact reference-operator centering decomposition across arbitrary depth
    `N_RG` (`PR #279` / `cliff40-17` `aaa5fba9:n1/research/cliff40_20261126/17/all_depth_calendar_induction.md:104-109`,
    `cliff40-05`):
    `D_s - D^{(0)}_{N_RG - s} = R_blk_s (D_{s+1} - D^{(0)}_{N_RG - (s+1)}) + Delta_curv_s`,
    with identically zero UV mismatch `D_{N_RG} - D^{(0)}_0 = 0` on the massless UV slice
    `D_act N_RG = D_ref 0` (`mu_{N_RG} = 0`, where `D^{(0)}_0(V) = D_W(0; V)` is massless). -/
theorem reference_operator_centering_step_and_uv_zero {n : Nat}
    (N_RG : Nat)
    (R_blk : Nat -> CMat n n -> CMat n n)
    (D_ref D_act Delta_curv : Nat -> CMat n n)
    (hR_sub : forall (s : Nat) (X Y : CMat n n),
      R_blk s (subCM X Y) = subCM (R_blk s X) (R_blk s Y))
    (hRef_step : forall j : Nat, j < N_RG ->
      D_ref (j + 1) = R_blk (N_RG - 1 - j) (D_ref j))
    (hUV_match : D_act N_RG = D_ref 0)
    (hAct_step : forall s : Nat, s < N_RG ->
      D_act s = addCM (R_blk s (D_act (s + 1))) (Delta_curv s)) :
    subCM (D_act N_RG) (D_ref (N_RG - N_RG)) = zeroCM n n
    /\ (forall s : Nat, s < N_RG ->
          subCM (D_act s) (D_ref (N_RG - s))
            = addCM (R_blk s (subCM (D_act (s + 1)) (D_ref (N_RG - (s + 1)))))
                    (Delta_curv s)) := by
  refine And.intro ?_ ?_
  . simp only [Nat.sub_self]
    rw [hUV_match, subCM_self]
  . intro s hs
    let j := N_RG - (s + 1)
    have hj_lt : j < N_RG := by dsimp only [j]; omega
    have hidx_j1 : N_RG - s = j + 1 := by dsimp only [j]; omega
    have hidx_s : N_RG - 1 - j = s := by dsimp only [j]; omega
    have href := hRef_step j hj_lt
    rw [<- hidx_j1, hidx_s] at href
    rw [hAct_step s hs, href, hR_sub]
    funext p q
    dsimp only [subCM, addCM]
    have hgen : forall x d y : QRat, (x + d) - y = (x - y) + d := by
      intro x d y; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((x + d) - y) - ((x - y) + d) = (x - x) + (y - y) + (d - d) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact qcomplex_ext (hgen _ _ _) (hgen _ _ _)

/-- **Theorem 27:** Contracted multiscale envelope for centered reference-operator errors
    along general massive/critical `B08` trajectories (`PR #279` / `cliff40-17`
    `aaa5fba9:n1/research/cliff40_20261126/17/all_depth_calendar_induction.md:104-109, 165-186`):
    from `err_s <= rho * err_{s+1} + curv_s + c_mu * mu_max` (`0 <= rho < 1`, UV offset
    `err_{N_RG} >= 0` representing `|mu_{N_RG}|`, and relevant-mass forcing `c_mu * mu_max >= 0`),
    proves `err_s <= rho^{N_RG - s} * err_{N_RG} + (curv_max + c_mu * mu_max) * (1 - rho^{N_RG - s}) / (1 - rho)`
    and recovers exact vanishing `err_s = 0` on the massless flat slice
    `err_{N_RG} = 0 /\ curv_max = 0 /\ mu_max = 0`. -/
theorem reference_operator_centering_multiscale_envelope
    (N_RG : Nat) (rho curv_max c_mu mu_max : QRat) (err curv : Nat -> QRat)
    (hrho_nn : 0 <= rho) (hrho_lt1 : rho < 1)
    (hcurv_max : 0 <= curv_max)
    (hc_mu : 0 <= c_mu) (hmu_max : 0 <= mu_max)
    (herr_nn : forall s : Nat, s <= N_RG -> 0 <= err s)
    (hcurv_bd : forall s : Nat, s < N_RG -> curv s <= curv_max)
    (hstep : forall s : Nat, s < N_RG -> err s <= rho * err (s + 1) + curv s + c_mu * mu_max) :
    let h1r_pos : 0 < 1 - rho := (qsub_pos_iff 1 rho).mpr hrho_lt1
    let F_tot := curv_max + c_mu * mu_max
    (forall s : Nat, s <= N_RG ->
      err s <= powQ rho (N_RG - s) * err N_RG
               + qdiv (F_tot * (1 - powQ rho (N_RG - s))) (1 - rho) (qne_of_gt h1r_pos))
    /\ (forall s : Nat, s <= N_RG ->
          err s <= err N_RG + qdiv F_tot (1 - rho) (qne_of_gt h1r_pos))
    /\ (err N_RG = 0 -> mu_max = 0 ->
          forall s : Nat, s <= N_RG ->
            err s <= qdiv (curv_max * (1 - powQ rho (N_RG - s))) (1 - rho) (qne_of_gt h1r_pos))
    /\ (err N_RG = 0 -> curv_max = 0 -> mu_max = 0 ->
          forall s : Nat, s <= N_RG -> err s = 0) := by
  dsimp only
  have h1r_pos : 0 < 1 - rho := (qsub_pos_iff 1 rho).mpr hrho_lt1
  let F_tot := curv_max + c_mu * mu_max
  have hcm_nn : 0 <= c_mu * mu_max := qmul_nonneg hc_mu hmu_max
  have hF_nn : 0 <= F_tot := qadd_le_add hcurv_max hcm_nn
  have herrN_nn : 0 <= err N_RG := herr_nn N_RG (Nat.le_refl N_RG)
  have hdown : forall j : Nat, j <= N_RG ->
      err (N_RG - j)
        <= powQ rho j * err N_RG
           + qdiv (F_tot * (1 - powQ rho j)) (1 - rho) (qne_of_gt h1r_pos) := by
    intro j hj
    induction j with
    | zero =>
      simp only [Nat.sub_zero, powQ]
      rw [qone_mul, qsub_self, qmul_zero]
      unfold qdiv; rw [qzero_mul, qadd_zero]; exact qle_refl _
    | succ j ihj =>
      have hj_lt : j < N_RG := Nat.lt_of_succ_le hj
      let s := N_RG - (j + 1)
      have hs_lt : s < N_RG := by dsimp only [s]; omega
      have hs1_eq : s + 1 = N_RG - j := by dsimp only [s]; omega
      have hst := hstep s hs_lt
      rw [hs1_eq] at hst
      let Q_j := qdiv (F_tot * (1 - powQ rho j)) (1 - rho) (qne_of_gt h1r_pos)
      have hm1 : rho * err (N_RG - j) <= rho * (powQ rho j * err N_RG + Q_j) :=
        qmul_le_mul_of_nonneg_left (ihj (Nat.le_of_lt hj_lt)) hrho_nn
      have hm2 := qadd_le_add hm1 (hcurv_bd s hs_lt)
      have hm3 := qadd_le_add hm2 (qle_refl (c_mu * mu_max))
      have htr := qle_trans hst hm3
      have hrearr : forall r p e q cm mm : QRat,
          (r * (p * e + q) + cm) + mm = (r * p) * e + (r * q + (cm + mm)) := by
        intro r p e q cm mm
        rw [qmul_add r (p * e) q, <- qmul_assoc r p e]
        let A := (r * p) * e
        let B := r * q
        apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (((A + B) + cm) + mm) - (A + (B + (cm + mm)))
                 = (A - A) + (B - B) + (cm - cm) + (mm - mm) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      rw [hrearr rho (powQ rho j) (err N_RG) Q_j curv_max (c_mu * mu_max)] at htr
      have hclosed_id :
          rho * Q_j + F_tot
          = qdiv (F_tot * (1 - powQ rho (j + 1))) (1 - rho) (qne_of_gt h1r_pos) := by
        dsimp only [Q_j]
        rw [eq_qdiv_iff _ _ _ (qne_of_gt h1r_pos), qadd_mul,
            qmul_assoc rho _ (1 - rho), qdiv_mul_cancel]
        dsimp only [powQ]
        have hgen : forall r c p : QRat,
            r * (c * (1 - p)) + c * (1 - r) = c * (1 - r * p) := by
          intro r c p
          simp only [qmul_sub, qmul_one]
          have ea : r * (c * p) = c * (r * p) := by qring
          have eb : r * c = c * r := qmul_comm r c
          rw [ea, eb]
          let C1 := c * r; let C2 := c * (r * p)
          apply (qsub_eq_zero_iff _ _).mp
          have eq0 : (((C1 - C2) + (c - C1)) - (c - C2))
                   = (c - c) + (C1 - C1) + (C2 - C2) := by qring
          rw [eq0]; simp only [qsub_self, qadd_zero]
        exact hgen rho F_tot (powQ rho j)
      have htot_id :
          (rho * powQ rho j) * err N_RG + (rho * Q_j + (curv_max + c_mu * mu_max))
          = powQ rho (j + 1) * err N_RG
            + qdiv (F_tot * (1 - powQ rho (j + 1))) (1 - rho) (qne_of_gt h1r_pos) := by
        change (rho * powQ rho j) * err N_RG + (rho * Q_j + F_tot)
             = powQ rho (j + 1) * err N_RG
               + qdiv (F_tot * (1 - powQ rho (j + 1))) (1 - rho) (qne_of_gt h1r_pos)
        rw [hclosed_id]; rfl
      rw [htot_id] at htr
      exact htr
  have hmain : forall s : Nat, s <= N_RG ->
      err s <= powQ rho (N_RG - s) * err N_RG
               + qdiv (F_tot * (1 - powQ rho (N_RG - s))) (1 - rho) (qne_of_gt h1r_pos) := by
    intro s hs
    have hh := hdown (N_RG - s) (Nat.sub_le N_RG s)
    have heq : N_RG - (N_RG - s) = s := by omega
    rw [heq] at hh
    exact hh
  have hpow_le1 : forall k : Nat, powQ rho k <= 1 := by
    intro k
    induction k with
    | zero => dsimp only [powQ]; exact qle_refl 1
    | succ k ihk =>
      dsimp only [powQ]
      have hm := qmul_le_mul_of_nonneg_left ihk hrho_nn
      rw [qmul_one] at hm
      exact qle_trans hm (qle_of_lt hrho_lt1)
  have hunif : forall s : Nat, s <= N_RG ->
      err s <= err N_RG + qdiv F_tot (1 - rho) (qne_of_gt h1r_pos) := by
    intro s hs
    apply qle_trans (hmain s hs)
    have hterm1 : powQ rho (N_RG - s) * err N_RG <= err N_RG := by
      have hm := qmul_le_mul_of_nonneg_right (hpow_le1 (N_RG - s)) herrN_nn
      rw [qone_mul] at hm
      exact hm
    have hterm2 :
        qdiv (F_tot * (1 - powQ rho (N_RG - s))) (1 - rho) (qne_of_gt h1r_pos)
        <= qdiv F_tot (1 - rho) (qne_of_gt h1r_pos) := by
      unfold qdiv
      apply qmul_le_mul_of_nonneg_right _ (qle_of_lt (qinv_pos h1r_pos))
      have hle1 : 1 - powQ rho (N_RG - s) <= 1 := by
        rw [<- qsub_nonneg_iff]
        have e : 1 - (1 - powQ rho (N_RG - s)) = powQ rho (N_RG - s) := by
          apply (qsub_eq_zero_iff _ _).mp
          let P := powQ rho (N_RG - s)
          have eq0 : (1 - (1 - P)) - P = (1 - 1) + (P - P) := by qring
          rw [eq0]; simp only [qsub_self, qadd_zero]
        rw [e]; exact powQ_nonneg hrho_nn (N_RG - s)
      have hm := qmul_le_mul_of_nonneg_left hle1 hF_nn
      rw [qmul_one] at hm
      exact hm
    exact qadd_le_add hterm1 hterm2
  refine And.intro hmain (And.intro hunif (And.intro ?_ ?_))
  . intro he0 hmu0 s hs
    have hm := hmain s hs
    dsimp only [F_tot] at hm
    rw [he0, hmu0, qmul_zero, qzero_add, qmul_zero, qadd_zero] at hm
    exact hm
  . intro he0 hc0 hmu0 s hs
    have hu := hunif s hs
    dsimp only [F_tot] at hu
    rw [he0, hc0, hmu0, qmul_zero, qadd_zero, qzero_add] at hu
    unfold qdiv at hu
    rw [qzero_mul] at hu
    exact qle_antisymm hu (herr_nn s hs)

/-- Negative-mass radius `r_1(h, g, L) = h / (4 L + 2 h / g)` (`cliff40-17` / `B08`). -/
def signedMassRadius (h g L : QRat) (hg : 0 < g) (hL : 0 < L) (hh : 0 < h) : QRat :=
  have hden : 0 < 4 * L + qdiv (2 * h) g (qne_of_gt hg) :=
    qadd_lt_add_of_lt_of_le (qmul_pos (by qnum : (0 : QRat) < 4) hL)
      (qdiv_nonneg (qmul_nonneg (by qnum : (0 : QRat) <= 2) (qle_of_lt hh)) hg)
  qdiv h (4 * L + qdiv (2 * h) g (qne_of_gt hg)) (qne_of_gt hden)

/-- **Theorem 28:** Signed-mass single-step accretive floor (`cliff40-17` / `B08`):
    for `r_1 = h / (4 L + 2 h / g)`, `0 < r_1 < g / 2`, exact linear identity
    `(1 - x/g) h - 2 L x = h/2 + (r_1 - x)(2 L + h/g)`, and uniform half-gap accretivity
    `Re <psi, D_out psi> >= (h/2) ||psi||^2` across `0 <= x <= r_1`. -/
theorem signed_mass_single_step_accretive_floor {n : Nat}
    (h g L x : QRat) (hg : 0 < g) (hL : 0 < L) (hh : 0 < h) :
    let r1 := signedMassRadius h g L hg hL hh
    let slope := 2 * L + qdiv h g (qne_of_gt hg)
    let floor_x := (1 - qdiv x g (qne_of_gt hg)) * h - 2 * L * x
    0 < r1
    /\ r1 < qdiv g 2 (by qnum)
    /\ floor_x = qdiv h 2 (by qnum) + (r1 - x) * slope
    /\ ((1 - qdiv r1 g (qne_of_gt hg)) * h - 2 * L * r1 = qdiv h 2 (by qnum))
    /\ (0 <= x -> x <= r1 ->
          qdiv h 2 (by qnum) <= floor_x /\ floor_x <= h)
    /\ (0 <= x -> x <= r1 ->
          forall (D_out : CMat n n),
            (forall psi : CVec n, floor_x * vecNormSq psi <= reQuadForm psi D_out) ->
            forall psi : CVec n,
              qdiv h 2 (by qnum) * vecNormSq psi <= reQuadForm psi D_out) := by
  let den := 4 * L + qdiv (2 * h) g (qne_of_gt hg)
  have hden_pos : 0 < den :=
    qadd_lt_add_of_lt_of_le (qmul_pos (by qnum : (0 : QRat) < 4) hL)
      (qdiv_nonneg (qmul_nonneg (by qnum : (0 : QRat) <= 2) (qle_of_lt hh)) hg)
  let r1 := signedMassRadius h g L hg hL hh
  let slope := 2 * L + qdiv h g (qne_of_gt hg)
  have hslope_pos : 0 < slope :=
    qadd_lt_add_of_lt_of_le (qmul_pos (by qnum : (0 : QRat) < 2) hL)
      (qdiv_nonneg (qle_of_lt hh) hg)
  have hr1_pos : 0 < r1 := qdiv_pos hh hden_pos
  have hden_eq : den = 2 * slope := by
    dsimp only [den, slope]
    rw [qmul_add]
    congr 1
    . have e4 : (4 : QRat) = 2 * 2 := by qnum
      rw [e4, qmul_assoc]
    . unfold qdiv
      exact qmul_assoc 2 h (qinv g (qne_of_gt hg))
  have hr1_slope : r1 * slope = qdiv h 2 (by qnum) := by
    rw [eq_qdiv_iff _ _ _ (by qnum : Ne (2 : QRat) 0), qmul_assoc, qmul_comm slope 2, <- hden_eq]
    exact qdiv_mul_cancel h den (qne_of_gt hden_pos)
  have hr1_lt_g2 : r1 < qdiv g 2 (by qnum) := by
    have h4L_pos : 0 < 4 * L := qmul_pos (by qnum : (0 : QRat) < 4) hL
    have hlt_den : qdiv (2 * h) g (qne_of_gt hg) < den := by
      dsimp only [den]
      have hm := qadd_lt_add_of_lt_of_le h4L_pos (qle_refl (qdiv (2 * h) g (qne_of_gt hg)))
      rw [qzero_add] at hm
      exact hm
    have hg2_pos : 0 < qdiv g 2 (by qnum) := qdiv_pos hg (by qnum : (0 : QRat) < 2)
    have hm := qmul_pos ((qsub_pos_iff den _).mpr hlt_den) hg2_pos
    rw [qsub_mul] at hm
    have hcancel : qdiv (2 * h) g (qne_of_gt hg) * qdiv g 2 (by qnum) = h := by
      unfold qdiv
      have h6 : forall a b c d e : QRat, ((a * b) * c) * (d * e) = (a * e) * (c * d) * b := by
        intro a b c d e; qring
      rw [h6 2 h (qinv g (qne_of_gt hg)) g (qinv 2 (by qnum)),
          qmul_qinv_cancel, qinv_qmul_cancel, qmul_one, qone_mul]
    rw [hcancel] at hm
    have hh_lt : h < den * qdiv g 2 (by qnum) := (qsub_pos_iff _ _).mp hm
    have hm_inv := qmul_pos ((qsub_pos_iff _ _).mpr hh_lt) (qinv_pos hden_pos)
    rw [qsub_mul] at hm_inv
    have eR : (den * qdiv g 2 (by qnum)) * qinv den (qne_of_gt hden_pos)
            = qdiv g 2 (by qnum) := by
      rw [qmul3_swap_right den (qdiv g 2 (by qnum)) (qinv den (qne_of_gt hden_pos)),
          qmul_qinv_cancel, qone_mul]
    rw [eR] at hm_inv
    exact (qsub_pos_iff _ _).mp hm_inv
  have hL1_gen : forall z : QRat,
      (1 - qdiv z g (qne_of_gt hg)) * h - 2 * L * z = h - z * slope := by
    intro z
    dsimp only [slope]
    rw [qsub_mul, qone_mul, qmul_add]
    have exg : qdiv z g (qne_of_gt hg) * h = z * qdiv h g (qne_of_gt hg) := by
      unfold qdiv
      rw [qmul3_swap_right z (qinv g (qne_of_gt hg)) h, qmul_assoc]
    have e2Lz : (2 * L) * z = z * (2 * L) := qmul_comm (2 * L) z
    rw [exg, e2Lz]
    have hsub3 : forall a b c : QRat, (a - b) - c = a - (c + b) := by
      intro a b c; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((a - b) - c) - (a - (c + b)) = (a - a) + (b - b) + (c - c) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact hsub3 h (z * qdiv h g (qne_of_gt hg)) (z * (2 * L))
  have hh_split : h = qdiv h 2 (by qnum) + qdiv h 2 (by qnum) := by
    rw [<- qtwo_mul, qmul_qdiv_cancel]
  have hlin_id : forall z : QRat,
      (1 - qdiv z g (qne_of_gt hg)) * h - 2 * L * z
      = qdiv h 2 (by qnum) + (r1 - z) * slope := by
    intro z
    rw [hL1_gen z, qsub_mul, hr1_slope]
    have hsplit_sub : h - z * slope
                    = (qdiv h 2 (by qnum) + qdiv h 2 (by qnum)) - z * slope :=
      congrArg (fun u => u - z * slope) hh_split
    rw [hsplit_sub]
    have hgen : forall a b : QRat, (a + a) - b = a + (a - b) := by
      intro a b; apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((a + a) - b) - (a + (a - b)) = (a - a) + (a - a) + (b - b) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    exact hgen (qdiv h 2 (by qnum)) (z * slope)
  have hsat : (1 - qdiv r1 g (qne_of_gt hg)) * h - 2 * L * r1 = qdiv h 2 (by qnum) := by
    rw [hlin_id r1, qsub_self, qzero_mul, qadd_zero]
  have hbounds : 0 <= x -> x <= r1 ->
      qdiv h 2 (by qnum) <= (1 - qdiv x g (qne_of_gt hg)) * h - 2 * L * x
      /\ (1 - qdiv x g (qne_of_gt hg)) * h - 2 * L * x <= h := by
    intro hx0 hxr1
    constructor
    . rw [hlin_id x]
      have hterm_nn : 0 <= (r1 - x) * slope :=
        qmul_nonneg ((qsub_nonneg_iff r1 x).mpr hxr1) (qle_of_lt hslope_pos)
      have hm := qadd_le_add_right hterm_nn (qdiv h 2 (by qnum))
      rw [qzero_add, qadd_comm] at hm
      exact hm
    . rw [hL1_gen x, <- qsub_nonneg_iff]
      have hgen : forall a b : QRat, a - (a - b) = b := by
        intro a b; apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (a - (a - b)) - b = (a - a) + (b - b) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      rw [hgen h (x * slope)]
      exact qmul_nonneg hx0 (qle_of_lt hslope_pos)
  refine And.intro hr1_pos (And.intro hr1_lt_g2 (And.intro (hlin_id x)
    (And.intro hsat (And.intro hbounds ?_))))
  intro hx0 hxr1 D_out hD_out psi
  have hlo := (hbounds hx0 hxr1).1
  have hv_nn := (innerC_adjoint_and_vecNormSq_pos (idCM n) (zeroCV n) psi).2.2.2.2.1
  exact qle_trans (qmul_le_mul_of_nonneg_right hlo hv_nn) (hD_out psi)

/-! ## Strict Public-Theorem Axiom Audit (`#print axioms`) -/

#print axioms qcomplex_conj_and_normSq_identities
#print axioms qcomplex_normSq_pos_and_multiplicative
#print axioms qcomplex_inv_two_sided_and_normSq
#print axioms innerC_adjoint_and_vecNormSq_pos
#print axioms hermitian_skewHermitian_matrix_decomposition
#print axioms reQuadForm_hermitian_projection_and_skew_vanishing
#print axioms cauchy_young_complex_inner_bound
#print axioms accretive_inverse_coercivity_and_norm_floor
#print axioms schur_ldu_complex_block_factorization
#print axioms schur_skew_coupling_accretive_gain
#print axioms schur_full_block_accretive_preservation
#print axioms schur_curved_perturbation_accretive_margin
#print axioms schur_general_offdiag_budget_margin
#print axioms woodbury_block_inverse_two_sided
#print axioms woodbury_coarse_resolvent_and_averaging_defect
#print axioms cayleyDen_pos
#print axioms cayley_circle_unit_and_gap_identities
#print axioms gammaC_hermitian_and_clifford
#print axioms wilson_dirac_1d_normal_modulus_identity
#print axioms wilson_cayley_normal_modulus_and_quadratic_form
#print axioms antiperiodic_thermal_mode_positivity_and_inverse
#print axioms wilson_symbol_4d_normal_modulus_identity
#print axioms wilson_doubler_corner_separation
#print axioms ratio3_composed_contact_closed_form_and_bounds
#print axioms rgMassStep3_nonneg
#print axioms ratio3_effective_mass_rg_map_composition
#print axioms ratio3_calendar_geometric_budget_sum
#print axioms reference_operator_centering_step_and_uv_zero
#print axioms reference_operator_centering_multiscale_envelope
#print axioms signed_mass_single_step_accretive_floor

end AccretiveSchurStep


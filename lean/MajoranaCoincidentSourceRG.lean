import Lean
import NovemberMassShooting

/-!
# Undivided Majorana Schur Blocking, Source Collisions, and Coincident Stress Contacts

Kernel-checked exact rational (`QRat`, with proof-gated division `qdiv a b hb`) matrix,
three-sector (`Block3 p m n`) source-collision, and dual-number jet foundations for
undivided Berezin / skew-Majorana RG blocking with simultaneous commuting
stress/composite-bilinear source `h` and odd Majorana/supercurrent sources
`eta = (eta_x, eta_y)` across arbitrary finite dimensions `p, m, n : Nat`:
- Companion open-PR research notes (`PR #268`, pinned at commit `fe2a0293`, not yet
  merged into `main`):
  `n1/research/openai_november_reproduction_20261201/finite_interfaces/NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md`
  (lines 13-168) and
  `n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_native_majorana_collision.py`
  (lines 43-119);
- Merged `main` (`2bc49aaf`) open-word and composed-kernel Gaussian source identities:
  `n1/research/october_route_20261125/w5_soul_step/conditional_measure/operator/open_covariance_supplier.md`
  Section 4 Eq. (11) (lines 188-206) and
  `n1/research/cliff40_20261126/01/composed_kernel_and_gap.md` Section 3 Eqs. (12)-(14)
  (lines 131-170);
- Upstream marked-operator and multi-family source context in `OpenAI-QCD-20261104`
  `53f81ca` (`proof/YM/Massive/Aperture/Mass.lean:44-82`,
  `proof/YM/Massive/Kindred/Studio.lean:59-100`, `proof/YM/VStages/FullRun.lean:80-120`,
  `proof/YM/QCD/Estimate/DetLog.lean`,
  `proof/YM/AnalyticNext/CONNECTED_ACTIVITY_JETS_E6/Intake.lean:23`)
  and `OpenAI-chiral-20261115` `986dd35e`
  (`GaugeFieldConstruction/ContinuumIngredients.lean:93-152`,
  `YM/SU5/Reconstruction/AllGrades/Crown.lean:61-120`);
- Companion open-PR multiscale source-radius transport, conditional-gauge variance
  generation, and two-regime volume-free Majorana Pfaffian logarithm notes (not yet
  merged into `main`):
  `PR #275` (`cliff40-07` / `#141`, branch `work/141-november-regular-majorana-log`,
  commit `e1e26e63`: `n1/research/cliff40_20261126/07/README.md`),
  `PR #280` (`cliff40-11` / `#145`, branch `work/145-november-source-radius-saturation`,
  commit `085e02ba`: `n1/research/cliff40_20261126/11/README.md`), and
  `PR #278` (`cliff40-19` / `#153`, branch `work/153-november-normalized-source-integrability`,
  commit `a0447cc4`: `n1/research/cliff40_20261126/19/README.md`).

## Summary of Kernel-Checked Theorems (16 Public Theorems)

1. Skew-Majorana inverse (`R^T = -R` from `D^T = -D` and one-sided `D R = I_n`) and
   block-`2 x 2` triangular Schur congruence integrating out fast bottom-right `D` into
   slow top-left `S = A + B R B^T` (`L_shift^T K L_shift = diag(S, D)`,
   `skew_inverse_is_skew`, `schur_block_congruence`).
2. Three-sector `(p + m + n)` skew-matrix congruence on `Block3 p m n`, `S^{-1}`-free
   two-slot polarized `QRat` bilinear square completion, and `-C_f * L_op` convention
   bridge (`exterior_source_transport`, `polarized_source_square`).
3. Simultaneous first-order stress/composite-bilinear jets, negative-control `delta D`
   omission theorem, two-stage two-sided sequential Fubini, and undivided singular-chart
   continuation (`stress_jet_contacts`, `missing_deltaD_breaks_rg`,
   `sequential_block_fubini`, `undivided_singular_fixture`).
4. Coupled source-radius RG contraction, Pade-(1,1) / reciprocal-linear exponential
   sandwich, extensive scalar cancellation, and inhomogeneous 1-step conditional-gauge
   variance generation with an explicit `W_k = 0` (`1/128 > 0`) counterexample witness
   (`rational_exp_contraction_sandwich`, `coupled_source_radius_rg_contraction`,
   `extensive_scalar_ratio_invariance`, `conditional_variance_pairwise_nonneg`,
   `inhomogeneous_variance_and_zero_W_witness`).
5. Two-regime near-box + far-collar Majorana Pfaffian logarithm decomposition over `QRat`,
   quadratic curvature subtraction + even-parity quartic remainder, and `Rep/Intake`
   `g^{11/5}` coupled-source allowance with `NC1` (`V_c = 17` global Mercator failure)
   and `NC2` (unsubtracted `O(g^2)` failure) controls
   (`two_regime_pfaffian_log_split_and_far_bound`,
   `near_box_quadratic_subtraction_and_even_parity`,
   `rep_intake_coupled_source_allowance_and_controls`).
-/

namespace MajoranaCoincidentSourceRG

open NovemberMassShooting

/-! ## Section 1: Rectangular `QRat` Matrices of Arbitrary Finite Dimensions -/

def sumFin : {n : Nat} -> (Fin n -> QRat) -> QRat
  | 0, _ => 0
  | n + 1, f =>
      f (Fin.mk 0 (Nat.zero_lt_succ n))
      + sumFin (fun i : Fin n => f (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2)))

private theorem sumFin_congr {n : Nat} {f g : Fin n -> QRat}
    (h : forall i : Fin n, f i = g i) : sumFin f = sumFin g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumFin]
    rw [h (Fin.mk 0 (Nat.zero_lt_succ n)),
        ih (fun i => h (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2)))]

private theorem sumFin_zero (n : Nat) : sumFin (fun _ : Fin n => (0 : QRat)) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumFin]
    rw [ih, qadd_zero]

private theorem sumFin_add {n : Nat} (f g : Fin n -> QRat) :
    sumFin (fun i => f i + g i) = sumFin f + sumFin g := by
  induction n with
  | zero =>
    simp only [sumFin]
    exact (qadd_zero 0).symm
  | succ n ih =>
    simp only [sumFin]
    rw [ih]
    qring

private theorem sumFin_neg {n : Nat} (f : Fin n -> QRat) :
    sumFin (fun i => -(f i)) = -(sumFin f) := by
  induction n with
  | zero =>
    simp only [sumFin, qneg_zero]
  | succ n ih =>
    simp only [sumFin]
    rw [ih, qneg_add]

private theorem sumFin_sub {n : Nat} (f g : Fin n -> QRat) :
    sumFin (fun i => f i - g i) = sumFin f - sumFin g := by
  have h : (fun i => f i - g i) = (fun i => f i + (-(g i))) := rfl
  rw [h, sumFin_add, sumFin_neg, <- qsub_eq_add_neg]

private theorem sumFin_smul_left {n : Nat} (c : QRat) (f : Fin n -> QRat) :
    sumFin (fun i => c * f i) = c * sumFin f := by
  induction n with
  | zero =>
    simp only [sumFin, qmul_zero]
  | succ n ih =>
    simp only [sumFin]
    rw [ih, qmul_add]

private theorem sumFin_smul_right {n : Nat} (f : Fin n -> QRat) (c : QRat) :
    sumFin (fun i => f i * c) = sumFin f * c := by
  induction n with
  | zero =>
    simp only [sumFin, qzero_mul]
  | succ n ih =>
    simp only [sumFin]
    rw [ih, qadd_mul]

private theorem sumFin_comm {m n : Nat} (g : Fin m -> Fin n -> QRat) :
    sumFin (fun i => sumFin (fun j => g i j))
      = sumFin (fun j => sumFin (fun i => g i j)) := by
  induction m with
  | zero =>
    simp only [sumFin]
    exact (sumFin_zero n).symm
  | succ m ih =>
    simp only [sumFin]
    rw [ih, <- sumFin_add]

private theorem sumFin_delta_left {n : Nat} (i : Fin n) (f : Fin n -> QRat) :
    sumFin (fun k : Fin n => (if i = k then (1 : QRat) else 0) * f k) = f i := by
  induction n with
  | zero => exact Fin.elim0 i
  | succ n ih =>
    cases i with
    | mk iv hip =>
      cases iv with
      | zero =>
        dsimp only [sumFin]
        have hhead : (Fin.mk 0 hip : Fin (n + 1)) = Fin.mk 0 (Nat.zero_lt_succ n) := rfl
        rw [if_pos hhead, qone_mul]
        have htail :
            (fun k : Fin n =>
              (if (Fin.mk 0 hip : Fin (n + 1)) = Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2) then (1 : QRat) else 0)
              * f (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2)))
            = (fun _ : Fin n => (0 : QRat)) := by
          funext k
          have hne : Ne (Fin.mk 0 hip : Fin (n + 1)) (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2)) := by
            intro heq
            have hv := congrArg Fin.val heq
            dsimp only at hv
            omega
          rw [if_neg hne, qzero_mul]
        rw [htail, sumFin_zero, qadd_zero]
      | succ iv' =>
        dsimp only [sumFin]
        have hne0 : Ne (Fin.mk (iv' + 1) hip : Fin (n + 1)) (Fin.mk 0 (Nat.zero_lt_succ n)) := by
          intro heq
          have hv := congrArg Fin.val heq
          dsimp only at hv
          omega
        rw [if_neg hne0, qzero_mul, qzero_add]
        let i' : Fin n := Fin.mk iv' (Nat.lt_of_succ_lt_succ hip)
        have hshift :
            (fun k : Fin n =>
              (if (Fin.mk (iv' + 1) hip : Fin (n + 1)) = Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2) then (1 : QRat) else 0)
              * f (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2)))
            = (fun k : Fin n =>
                (if i' = k then (1 : QRat) else 0) * f (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2))) := by
          funext k
          by_cases hik : i' = k
          . have heq : (Fin.mk (iv' + 1) hip : Fin (n + 1)) = Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2) := by
              apply Fin.ext; dsimp only; exact congrArg (fun z : Fin n => z.1 + 1) hik
            rw [if_pos heq, if_pos hik]
          . have hne : Ne (Fin.mk (iv' + 1) hip : Fin (n + 1)) (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2)) := by
              intro heq
              apply hik
              apply Fin.ext
              have hv := congrArg Fin.val heq
              dsimp only [i'] at hv
              dsimp only [i']
              omega
            rw [if_neg hne, if_neg hik]
        rw [hshift, ih i' (fun k => f (Fin.mk (k.1 + 1) (Nat.succ_lt_succ k.2)))]

private theorem sumFin_delta_right {n : Nat} (j : Fin n) (f : Fin n -> QRat) :
    sumFin (fun k : Fin n => f k * (if k = j then (1 : QRat) else 0)) = f j := by
  have h : (fun k : Fin n => f k * (if k = j then (1 : QRat) else 0))
         = (fun k : Fin n => (if j = k then (1 : QRat) else 0) * f k) := by
    funext k
    by_cases hkj : k = j
    . subst hkj; simp only [ite_true]; exact qmul_comm _ _
    . have hjk : Ne j k := fun h => hkj h.symm
      rw [if_neg hkj, if_neg hjk, qmul_zero, qzero_mul]
  rw [h, sumFin_delta_left]

/-- Rectangular `m x n` matrices over exact proof-gated rationals `QRat`. -/
abbrev QMat (m n : Nat) := Fin m -> Fin n -> QRat

/-- Column vectors of length `n` represented as `n x 1` matrices. -/
abbrev QVec (n : Nat) := QMat n 1

def idx0 : Fin 1 := Fin.mk 0 (by decide)

def scalarOf1 (M : QMat 1 1) : QRat := M idx0 idx0

def zeroM (m n : Nat) : QMat m n := fun _ _ => 0

def idM (n : Nat) : QMat n n := fun i j => if i = j then 1 else 0

def addM {m n : Nat} (A B : QMat m n) : QMat m n := fun i j => A i j + B i j

def subM {m n : Nat} (A B : QMat m n) : QMat m n := fun i j => A i j - B i j

def negM {m n : Nat} (A : QMat m n) : QMat m n := fun i j => -(A i j)

def smulM {m n : Nat} (c : QRat) (A : QMat m n) : QMat m n := fun i j => c * A i j

def trM {m n : Nat} (A : QMat m n) : QMat n m := fun i j => A j i

def mulM {m n p : Nat} (A : QMat m n) (B : QMat n p) : QMat m p :=
  fun i k => sumFin (fun j => A i j * B j k)

def traceM {n : Nat} (A : QMat n n) : QRat :=
  sumFin (fun i => A i i)

def bilinForm {m n : Nat} (u : QVec m) (M : QMat m n) (v : QVec n) : QRat :=
  scalarOf1 (mulM (trM u) (mulM M v))

def dotVec {n : Nat} (u v : QVec n) : QRat :=
  scalarOf1 (mulM (trM u) v)

private theorem addM_comm {m n : Nat} (A B : QMat m n) : addM A B = addM B A := by
  funext i j; exact qadd_comm _ _

private theorem addM_assoc {m n : Nat} (A B C : QMat m n) :
    addM (addM A B) C = addM A (addM B C) := by
  funext i j; exact qadd_assoc _ _ _

private theorem addM_zero {m n : Nat} (A : QMat m n) : addM A (zeroM m n) = A := by
  funext i j; exact qadd_zero _

private theorem zero_addM {m n : Nat} (A : QMat m n) : addM (zeroM m n) A = A := by
  funext i j; exact qzero_add _

private theorem addM_neg {m n : Nat} (A : QMat m n) : addM A (negM A) = zeroM m n := by
  funext i j; exact qadd_neg_cancel _

private theorem neg_addM {m n : Nat} (A : QMat m n) : addM (negM A) A = zeroM m n := by
  funext i j; exact qneg_add_cancel _

private theorem subM_eq_add_neg {m n : Nat} (A B : QMat m n) :
    subM A B = addM A (negM B) := rfl

private theorem subM_self {m n : Nat} (A : QMat m n) : subM A A = zeroM m n := by
  funext i j; exact qsub_self _

private theorem negM_neg {m n : Nat} (A : QMat m n) : negM (negM A) = A := by
  funext i j; exact qneg_neg _

private theorem negM_zero (m n : Nat) : negM (zeroM m n) = zeroM m n := by
  funext _ _; exact qneg_zero

private theorem negM_add {m n : Nat} (A B : QMat m n) :
    negM (addM A B) = addM (negM A) (negM B) := by
  funext i j; exact qneg_add _ _

private theorem trM_trM {m n : Nat} (A : QMat m n) : trM (trM A) = A := rfl

private theorem trM_zero (m n : Nat) : trM (zeroM m n) = zeroM n m := rfl

private theorem trM_id (n : Nat) : trM (idM n) = idM n := by
  funext i j
  dsimp only [trM, idM]
  by_cases h : i = j
  . subst h; rfl
  . have h2 : Ne j i := fun e => h e.symm
    rw [if_neg h2, if_neg h]

private theorem trM_add {m n : Nat} (A B : QMat m n) :
    trM (addM A B) = addM (trM A) (trM B) := rfl

private theorem trM_sub {m n : Nat} (A B : QMat m n) :
    trM (subM A B) = subM (trM A) (trM B) := rfl

private theorem trM_neg {m n : Nat} (A : QMat m n) :
    trM (negM A) = negM (trM A) := rfl

private theorem trM_smul {m n : Nat} (c : QRat) (A : QMat m n) :
    trM (smulM c A) = smulM c (trM A) := rfl

private theorem trM_mul {m n p : Nat} (A : QMat m n) (B : QMat n p) :
    trM (mulM A B) = mulM (trM B) (trM A) := by
  funext k i
  dsimp only [trM, mulM]
  apply sumFin_congr
  intro j
  exact qmul_comm (A i j) (B j k)

private theorem mulM_assoc {m n p q : Nat} (A : QMat m n) (B : QMat n p) (C : QMat p q) :
    mulM (mulM A B) C = mulM A (mulM B C) := by
  funext i l
  dsimp only [mulM]
  have hL :
      (fun k : Fin p => sumFin (fun j : Fin n => A i j * B j k) * C k l)
      = (fun k : Fin p => sumFin (fun j : Fin n => A i j * (B j k * C k l))) := by
    funext k
    rw [<- sumFin_smul_right]
    apply sumFin_congr
    intro j
    exact qmul_assoc _ _ _
  have hR :
      (fun j : Fin n => A i j * sumFin (fun k : Fin p => B j k * C k l))
      = (fun j : Fin n => sumFin (fun k : Fin p => A i j * (B j k * C k l))) := by
    funext j
    rw [<- sumFin_smul_left]
  rw [hL, hR, sumFin_comm]

private theorem mulM_id_left {m n : Nat} (A : QMat m n) : mulM (idM m) A = A := by
  funext i j; exact sumFin_delta_left i (fun k => A k j)

private theorem mulM_id_right {m n : Nat} (A : QMat m n) : mulM A (idM n) = A := by
  funext i j; exact sumFin_delta_right j (fun k => A i k)

private theorem mulM_zero_left {m n p : Nat} (B : QMat n p) :
    mulM (zeroM m n) B = zeroM m p := by
  funext i k
  dsimp only [mulM, zeroM]
  have h : (fun j : Fin n => (0 : QRat) * B j k) = (fun _ => 0) := by
    funext j; exact qzero_mul _
  rw [h, sumFin_zero]

private theorem mulM_zero_right {m n p : Nat} (A : QMat m n) :
    mulM A (zeroM n p) = zeroM m p := by
  funext i k
  dsimp only [mulM, zeroM]
  have h : (fun j : Fin n => A i j * (0 : QRat)) = (fun _ => 0) := by
    funext j; exact qmul_zero _
  rw [h, sumFin_zero]

private theorem mulM_add_right {m n p : Nat} (A : QMat m n) (B C : QMat n p) :
    mulM A (addM B C) = addM (mulM A B) (mulM A C) := by
  funext i k
  dsimp only [mulM, addM]
  have h : (fun j : Fin n => A i j * (B j k + C j k))
         = (fun j : Fin n => A i j * B j k + A i j * C j k) := by
    funext j; exact qmul_add _ _ _
  rw [h, sumFin_add]

private theorem mulM_add_left {m n p : Nat} (A B : QMat m n) (C : QMat n p) :
    mulM (addM A B) C = addM (mulM A C) (mulM B C) := by
  funext i k
  dsimp only [mulM, addM]
  have h : (fun j : Fin n => (A i j + B i j) * C j k)
         = (fun j : Fin n => A i j * C j k + B i j * C j k) := by
    funext j; exact qadd_mul _ _ _
  rw [h, sumFin_add]

private theorem mulM_neg_right {m n p : Nat} (A : QMat m n) (B : QMat n p) :
    mulM A (negM B) = negM (mulM A B) := by
  funext i k
  dsimp only [mulM, negM]
  have h : (fun j : Fin n => A i j * (-(B j k))) = (fun j : Fin n => -(A i j * B j k)) := by
    funext j; exact qmul_neg _ _
  rw [h, sumFin_neg]

private theorem mulM_neg_left {m n p : Nat} (A : QMat m n) (B : QMat n p) :
    mulM (negM A) B = negM (mulM A B) := by
  funext i k
  dsimp only [mulM, negM]
  have h : (fun j : Fin n => (-(A i j)) * B j k) = (fun j : Fin n => -(A i j * B j k)) := by
    funext j; exact qneg_mul _ _
  rw [h, sumFin_neg]

private theorem mulM_sub_right {m n p : Nat} (A : QMat m n) (B C : QMat n p) :
    mulM A (subM B C) = subM (mulM A B) (mulM A C) := by
  rw [subM_eq_add_neg, mulM_add_right, mulM_neg_right, <- subM_eq_add_neg]

private theorem mulM_sub_left {m n p : Nat} (A B : QMat m n) (C : QMat n p) :
    mulM (subM A B) C = subM (mulM A C) (mulM B C) := by
  rw [subM_eq_add_neg, mulM_add_left, mulM_neg_left, <- subM_eq_add_neg]

private theorem mulM_smul_left {m n p : Nat} (c : QRat) (A : QMat m n) (B : QMat n p) :
    mulM (smulM c A) B = smulM c (mulM A B) := by
  funext i k
  dsimp only [mulM, smulM]
  rw [<- sumFin_smul_left]
  apply sumFin_congr
  intro j
  exact qmul_assoc _ _ _

private theorem mulM_smul_right {m n p : Nat} (A : QMat m n) (c : QRat) (B : QMat n p) :
    mulM A (smulM c B) = smulM c (mulM A B) := by
  funext i k
  dsimp only [mulM, smulM]
  rw [<- sumFin_smul_left]
  apply sumFin_congr
  intro j
  rw [<- qmul_assoc, qmul_comm (A i j) c, qmul_assoc]

private theorem scalarOf1_trM (M : QMat 1 1) : scalarOf1 (trM M) = scalarOf1 M := rfl

private theorem scalarOf1_add (A B : QMat 1 1) :
    scalarOf1 (addM A B) = scalarOf1 A + scalarOf1 B := rfl

private theorem scalarOf1_sub (A B : QMat 1 1) :
    scalarOf1 (subM A B) = scalarOf1 A - scalarOf1 B := rfl

private theorem scalarOf1_neg (A : QMat 1 1) :
    scalarOf1 (negM A) = -(scalarOf1 A) := rfl

/-! ## Section 2: Skew-Majorana Inverse & Block-`2 x 2` Schur Congruence -/

/-- Inverse of any skew-symmetric matrix `D^T = -D` is strictly skew-symmetric `R^T = -R`
    (`NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md` line 52). -/
theorem skew_inverse_is_skew {n : Nat} (D R : QMat n n)
    (hD_skew : trM D = negM D)
    (hDR : mulM D R = idM n) :
    trM R = negM R := by
  have htr : trM (mulM D R) = trM (idM n) := congrArg trM hDR
  rw [trM_mul, hD_skew, trM_id, mulM_neg_right] at htr
  have hmul := congrArg (fun X => mulM X R) htr
  dsimp only at hmul
  rw [mulM_neg_left, mulM_assoc, hDR, mulM_id_right, mulM_id_left] at hmul
  have hneg := congrArg negM hmul
  rw [negM_neg] at hneg
  exact hneg

/-- Block-`2 x 2` matrix over `(m, n)` sector split. -/
structure Block2 (m n : Nat) where
  tl : QMat m m
  tr : QMat m n
  bl : QMat n m
  br : QMat n n

def trB2 {m n : Nat} (X : Block2 m n) : Block2 m n where
  tl := trM X.tl
  tr := trM X.bl
  bl := trM X.tr
  br := trM X.br

def negB2 {m n : Nat} (X : Block2 m n) : Block2 m n where
  tl := negM X.tl
  tr := negM X.tr
  bl := negM X.bl
  br := negM X.br

def mulBlock2 {m n : Nat} (X Y : Block2 m n) : Block2 m n where
  tl := addM (mulM X.tl Y.tl) (mulM X.tr Y.bl)
  tr := addM (mulM X.tl Y.tr) (mulM X.tr Y.br)
  bl := addM (mulM X.bl Y.tl) (mulM X.br Y.bl)
  br := addM (mulM X.bl Y.tr) (mulM X.br Y.br)

def diagBlock2 {m n : Nat} (A : QMat m m) (D : QMat n n) : Block2 m n where
  tl := A
  tr := zeroM m n
  bl := zeroM n m
  br := D

/-- Flat `Sum (Fin m) (Fin n)` representation of `Block2 m n` with genuine single-index
    matrix multiplication and transpose. -/
abbrev FlatSum2 (m n : Nat) := Sum (Fin m) (Fin n) -> Sum (Fin m) (Fin n) -> QRat

def toFlat2 {m n : Nat} (X : Block2 m n) : FlatSum2 m n
  | Sum.inl i, Sum.inl j => X.tl i j
  | Sum.inl i, Sum.inr j => X.tr i j
  | Sum.inr i, Sum.inl j => X.bl i j
  | Sum.inr i, Sum.inr j => X.br i j

def trFlat2 {m n : Nat} (F : FlatSum2 m n) : FlatSum2 m n :=
  fun u v => F v u

def negFlat2 {m n : Nat} (F : FlatSum2 m n) : FlatSum2 m n :=
  fun u v => -(F u v)

def mulFlat2 {m n : Nat} (F G : FlatSum2 m n) : FlatSum2 m n :=
  fun u w =>
    sumFin (fun k : Fin m => F u (Sum.inl k) * G (Sum.inl k) w)
    + sumFin (fun l : Fin n => F u (Sum.inr l) * G (Sum.inr l) w)

private theorem toFlat2_mul {m n : Nat} (X Y : Block2 m n) :
    toFlat2 (mulBlock2 X Y) = mulFlat2 (toFlat2 X) (toFlat2 Y) := by
  funext u w
  cases u <;> cases w <;> rfl

private theorem toFlat2_tr {m n : Nat} (X : Block2 m n) :
    toFlat2 (trB2 X) = trFlat2 (toFlat2 X) := by
  funext u w
  cases u <;> cases w <;> rfl

private theorem toFlat2_neg {m n : Nat} (X : Block2 m n) :
    toFlat2 (negB2 X) = negFlat2 (toFlat2 X) := by
  funext u w
  cases u <;> cases w <;> rfl

/-- Coarse skew-Majorana Schur operator `S = A + B * R * B^T`
    (`NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md` line 47). -/
def schurSlow {m n : Nat} (A : QMat m m) (B : QMat m n) (R : QMat n n) : QMat m m :=
  addM A (mulM B (mulM R (trM B)))

/-- Exact block-`2 x 2` skew-Majorana congruence factorization (`NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md`
    lines 45-61):
    for `A^T = -A`, `D^T = -D`, and `D * R = I_n = R * D`, `K = [[A, B], [-B^T, D]]`
    satisfies `K^T = -K`, `S = A + B * R * B^T` satisfies `S^T = -S`, unit lower-triangular
    `L_shift = [[I_m, 0], [R * B^T, I_n]]` gives `L_shift^T * K * L_shift = diag(S, D)`
    (verified both as `Block2` and as flat `Sum (Fin m) (Fin n)` matrices), and fast-first
    unit lower-triangular `L_yx = [[I_n, 0], [-B * R, I_m]]` gives
    `L_yx * K_yx * L_yx^T = diag(D, S)`. -/
theorem schur_block_congruence {m n : Nat}
    (A : QMat m m) (B : QMat m n) (D R : QMat n n)
    (hA_skew : trM A = negM A)
    (hD_skew : trM D = negM D)
    (hDR : mulM D R = idM n)
    (hRD : mulM R D = idM n) :
    let K : Block2 m n := Block2.mk A B (negM (trM B)) D
    let S := schurSlow A B R
    let L_shift : Block2 m n := Block2.mk (idM m) (zeroM m n) (mulM R (trM B)) (idM n)
    let U_cong : Block2 m n := trB2 L_shift
    let K_yx : Block2 n m := Block2.mk D (negM (trM B)) B A
    let L_yx : Block2 n m := Block2.mk (idM n) (zeroM n m) (negM (mulM B R)) (idM m)
    trB2 K = negB2 K
    /\ trM S = negM S
    /\ mulBlock2 (trB2 L_shift) (mulBlock2 K L_shift) = diagBlock2 S D
    /\ mulBlock2 U_cong (mulBlock2 K (trB2 U_cong)) = diagBlock2 S D
    /\ mulFlat2 (trFlat2 (toFlat2 L_shift)) (mulFlat2 (toFlat2 K) (toFlat2 L_shift))
       = toFlat2 (diagBlock2 S D)
    /\ mulBlock2 (mulBlock2 L_yx K_yx) (trB2 L_yx) = diagBlock2 D S := by
  dsimp only
  have hR_skew : trM R = negM R := skew_inverse_is_skew D R hD_skew hDR
  have hK_skew : trB2 (Block2.mk A B (negM (trM B)) D)
               = negB2 (Block2.mk A B (negM (trM B)) D) := by
    dsimp only [trB2, negB2]
    rw [hA_skew, hD_skew, trM_neg, trM_trM, negM_neg]
  have hS_skew : trM (schurSlow A B R) = negM (schurSlow A B R) := by
    unfold schurSlow
    rw [trM_add, hA_skew, trM_mul, trM_mul, trM_trM, hR_skew,
        mulM_neg_right, mulM_neg_left, mulM_assoc, <- negM_add]
  have hKL : mulBlock2 (Block2.mk A B (negM (trM B)) D)
                       (Block2.mk (idM m) (zeroM m n) (mulM R (trM B)) (idM n))
           = Block2.mk (schurSlow A B R) B (zeroM n m) D := by
    dsimp only [mulBlock2]
    simp only [mulM_id_right, mulM_zero_right, zero_addM,
               <- mulM_assoc D R (trM B), hDR, mulM_id_left, neg_addM]
    rfl
  have hCong :
      mulBlock2 (trB2 (Block2.mk (idM m) (zeroM m n) (mulM R (trM B)) (idM n)))
        (mulBlock2 (Block2.mk A B (negM (trM B)) D)
                   (Block2.mk (idM m) (zeroM m n) (mulM R (trM B)) (idM n)))
      = diagBlock2 (schurSlow A B R) D := by
    rw [hKL]
    dsimp only [trB2, mulBlock2, diagBlock2]
    rw [trM_id, trM_zero, trM_id, trM_mul, trM_trM, hR_skew, mulM_neg_right,
        mulM_id_left, mulM_zero_right, addM_zero,
        mulM_id_left, mulM_neg_left, mulM_assoc B R D, hRD, mulM_id_right, addM_neg,
        mulM_zero_left, mulM_zero_right, addM_zero,
        mulM_zero_left, mulM_id_left, zero_addM]
  have hFlat :
      mulFlat2 (trFlat2 (toFlat2 (Block2.mk (idM m) (zeroM m n) (mulM R (trM B)) (idM n))))
        (mulFlat2 (toFlat2 (Block2.mk A B (negM (trM B)) D))
                  (toFlat2 (Block2.mk (idM m) (zeroM m n) (mulM R (trM B)) (idM n))))
      = toFlat2 (diagBlock2 (schurSlow A B R) D) := by
    rw [<- toFlat2_mul, <- toFlat2_tr, <- toFlat2_mul, hCong]
  have hLK_yx :
      mulBlock2 (Block2.mk (idM n) (zeroM n m) (negM (mulM B R)) (idM m))
                (Block2.mk D (negM (trM B)) B A)
      = Block2.mk D (negM (trM B)) (zeroM m n) (schurSlow A B R) := by
    dsimp only [mulBlock2, schurSlow]
    rw [mulM_id_left, mulM_zero_left, addM_zero,
        mulM_id_left, mulM_zero_left, addM_zero,
        mulM_neg_left, mulM_assoc B R D, hRD, mulM_id_right, mulM_id_left, neg_addM,
        mulM_neg_left, mulM_neg_right, negM_neg, mulM_id_left,
        mulM_assoc B R (trM B), addM_comm _ A]
  have hYX :
      mulBlock2 (mulBlock2 (Block2.mk (idM n) (zeroM n m) (negM (mulM B R)) (idM m))
                           (Block2.mk D (negM (trM B)) B A))
        (trB2 (Block2.mk (idM n) (zeroM n m) (negM (mulM B R)) (idM m)))
      = diagBlock2 D (schurSlow A B R) := by
    rw [hLK_yx]
    dsimp only [trB2, mulBlock2, diagBlock2]
    simp only [trM_id, trM_zero, trM_neg, trM_mul, hR_skew, mulM_neg_left, negM_neg,
               mulM_id_right, mulM_zero_left, mulM_zero_right, negM_zero, addM_zero, zero_addM,
               <- mulM_assoc D R (trM B), hDR, mulM_id_left, addM_neg]
  refine And.intro hK_skew (And.intro hS_skew (And.intro hCong (And.intro ?_ (And.intro hFlat hYX))))
  exact hCong

/-! ## Section 3: Grassmann Exterior `(p + m + n)` Source Transport & Polarized Square -/

/-- Block-`3 x 3` matrix over `(external odd source p, slow m, fast n)`. -/
structure Block3 (p m n : Nat) where
  b11 : QMat p p
  b12 : QMat p m
  b13 : QMat p n
  b21 : QMat m p
  b22 : QMat m m
  b23 : QMat m n
  b31 : QMat n p
  b32 : QMat n m
  b33 : QMat n n

def trB3 {p m n : Nat} (X : Block3 p m n) : Block3 p m n where
  b11 := trM X.b11
  b12 := trM X.b21
  b13 := trM X.b31
  b21 := trM X.b12
  b22 := trM X.b22
  b23 := trM X.b32
  b31 := trM X.b13
  b32 := trM X.b23
  b33 := trM X.b33

def negB3 {p m n : Nat} (X : Block3 p m n) : Block3 p m n where
  b11 := negM X.b11
  b12 := negM X.b12
  b13 := negM X.b13
  b21 := negM X.b21
  b22 := negM X.b22
  b23 := negM X.b23
  b31 := negM X.b31
  b32 := negM X.b32
  b33 := negM X.b33

def mulBlock3 {p m n : Nat} (X Y : Block3 p m n) : Block3 p m n where
  b11 := addM (addM (mulM X.b11 Y.b11) (mulM X.b12 Y.b21)) (mulM X.b13 Y.b31)
  b12 := addM (addM (mulM X.b11 Y.b12) (mulM X.b12 Y.b22)) (mulM X.b13 Y.b32)
  b13 := addM (addM (mulM X.b11 Y.b13) (mulM X.b12 Y.b23)) (mulM X.b13 Y.b33)
  b21 := addM (addM (mulM X.b21 Y.b11) (mulM X.b22 Y.b21)) (mulM X.b23 Y.b31)
  b22 := addM (addM (mulM X.b21 Y.b12) (mulM X.b22 Y.b22)) (mulM X.b23 Y.b32)
  b23 := addM (addM (mulM X.b21 Y.b13) (mulM X.b22 Y.b23)) (mulM X.b23 Y.b33)
  b31 := addM (addM (mulM X.b31 Y.b11) (mulM X.b32 Y.b21)) (mulM X.b33 Y.b31)
  b32 := addM (addM (mulM X.b31 Y.b12) (mulM X.b32 Y.b22)) (mulM X.b33 Y.b32)
  b33 := addM (addM (mulM X.b31 Y.b13) (mulM X.b32 Y.b23)) (mulM X.b33 Y.b33)

/-- Input `(p + m + n)` skew-symmetric exterior matrix encoding
    `(1/2) z^T K z + zeta^T J_x x + zeta^T J_y y` (`NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md`
    lines 31-50). -/
def exteriorIn {p m n : Nat}
    (A : QMat m m) (B : QMat m n) (D : QMat n n)
    (J_x : QMat p m) (J_y : QMat p n) : Block3 p m n where
  b11 := zeroM p p
  b12 := J_x
  b13 := J_y
  b21 := negM (trM J_x)
  b22 := A
  b23 := B
  b31 := negM (trM J_y)
  b32 := negM (trM B)
  b33 := D

/-- Unit lower-triangular `(p + m + n)` shift matrix `y = y_tilde + R * B^T * x + R * J_y^T * zeta`. -/
def exteriorShift {p m n : Nat}
    (B : QMat m n) (R : QMat n n) (J_y : QMat p n) : Block3 p m n where
  b11 := idM p
  b12 := zeroM p m
  b13 := zeroM p n
  b21 := zeroM m p
  b22 := idM m
  b23 := zeroM m n
  b31 := mulM R (trM J_y)
  b32 := mulM R (trM B)
  b33 := idM n

/-- Propagated coarse source rows `J_slow_out = J_x + J_y * R * B^T`. -/
def propagatedSourceRows {p m n : Nat}
    (J_x : QMat p m) (J_y : QMat p n) (R : QMat n n) (B : QMat m n) : QMat p m :=
  addM J_x (mulM J_y (mulM R (trM B)))

/-- Propagated coarse source vector `theta = eta_x + B * R^T * eta_y`
    (`NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md` line 48). -/
def propagatedSourceVec {m n : Nat}
    (B : QMat m n) (R : QMat n n) (eta_x : QVec m) (eta_y : QVec n) : QVec m :=
  addM eta_x (mulM B (mulM (trM R) eta_y))

/-- Pure-fluctuation repeated-insertion collision contact matrix `F_coll = J_y * R * J_y^T`
    (`NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md` lines 49, 90). -/
def collisionMatrix {p n : Nat} (J_y : QMat p n) (R : QMat n n) : QMat p p :=
  mulM J_y (mulM R (trM J_y))

/-- Blocked `(p + m + n)` exterior matrix decoupling the fast sector `D` while retaining
    both `J_slow_out` and `F_coll`. -/
def exteriorOut {p m n : Nat}
    (S : QMat m m) (D : QMat n n) (J_out : QMat p m) (F_coll : QMat p p) : Block3 p m n where
  b11 := F_coll
  b12 := J_out
  b13 := zeroM p n
  b21 := negM (trM J_out)
  b22 := S
  b23 := zeroM m n
  b31 := zeroM n p
  b32 := zeroM n m
  b33 := D

/-- Full `(p + m + n)` Grassmann exterior source transport (`NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md`
    lines 31-59):
    with zero disjoint-support hypothesis on `J_x, J_y`, unit lower-triangular `L_ext`
    decouples the fast block `D` and produces both the propagated coarse source
    `J_slow_out = J_x + J_y * R * B^T` (`theta = eta_x + B * R^T * eta_y = eta_x - B * R * eta_y`,
    `theta^T * x = eta_x^T * x + eta_y^T * R * B^T * x`) and the skew-symmetric pure-fast
    collision contact `F_coll = J_y * R * J_y^T`. -/
theorem exterior_source_transport {p m n : Nat}
    (A : QMat m m) (B : QMat m n) (D R : QMat n n)
    (J_x : QMat p m) (J_y : QMat p n)
    (zeta : QVec p) (x : QVec m)
    (hA_skew : trM A = negM A)
    (hD_skew : trM D = negM D)
    (hDR : mulM D R = idM n)
    (hRD : mulM R D = idM n) :
    let M_in := exteriorIn A B D J_x J_y
    let L_ext := exteriorShift B R J_y
    let S := schurSlow A B R
    let J_out := propagatedSourceRows J_x J_y R B
    let F_coll := collisionMatrix J_y R
    let eta_x := mulM (trM J_x) zeta
    let eta_y := mulM (trM J_y) zeta
    let theta := propagatedSourceVec B R eta_x eta_y
    trB3 M_in = negB3 M_in
    /\ trM F_coll = negM F_coll
    /\ mulBlock3 (trB3 L_ext) (mulBlock3 M_in L_ext) = exteriorOut S D J_out F_coll
    /\ theta = mulM (trM J_out) zeta
    /\ theta = subM eta_x (mulM B (mulM R eta_y))
    /\ dotVec theta x = dotVec eta_x x + bilinForm eta_y (mulM R (trM B)) x := by
  dsimp only
  have hR_skew : trM R = negM R := skew_inverse_is_skew D R hD_skew hDR
  have hMin_skew : trB3 (exteriorIn A B D J_x J_y) = negB3 (exteriorIn A B D J_x J_y) := by
    dsimp only [trB3, negB3, exteriorIn]
    rw [negM_zero, trM_zero, hA_skew, hD_skew,
        trM_neg, trM_trM, trM_neg, trM_trM, trM_neg, trM_trM,
        negM_neg, negM_neg, negM_neg]
  have hF_skew : trM (collisionMatrix J_y R) = negM (collisionMatrix J_y R) := by
    unfold collisionMatrix
    rw [trM_mul, trM_mul, trM_trM, hR_skew, mulM_neg_right, mulM_neg_left, mulM_assoc]
  have hML :
      mulBlock3 (exteriorIn A B D J_x J_y) (exteriorShift B R J_y)
      = Block3.mk
          (collisionMatrix J_y R)
          (propagatedSourceRows J_x J_y R B)
          J_y
          (addM (negM (trM J_x)) (mulM B (mulM R (trM J_y))))
          (schurSlow A B R)
          B
          (zeroM n p)
          (zeroM n m)
          D := by
    dsimp only [mulBlock3, exteriorIn, exteriorShift, collisionMatrix, propagatedSourceRows, schurSlow]
    rw [mulM_zero_left, mulM_zero_right, addM_zero, zero_addM,
        mulM_zero_left, mulM_id_right, zero_addM,
        mulM_zero_left, mulM_zero_right, addM_zero, zero_addM, mulM_id_right,
        mulM_id_right, mulM_zero_right, addM_zero,
        mulM_zero_right, mulM_id_right, zero_addM,
        mulM_zero_right, mulM_zero_right, addM_zero, zero_addM, mulM_id_right,
        mulM_id_right, mulM_zero_right, addM_zero, <- mulM_assoc D R (trM J_y), hDR, mulM_id_left, neg_addM,
        mulM_zero_right, mulM_id_right, zero_addM, <- mulM_assoc D R (trM B), hDR, mulM_id_left, neg_addM,
        mulM_zero_right, mulM_zero_right, addM_zero, zero_addM, mulM_id_right]
  have hCong :
      mulBlock3 (trB3 (exteriorShift B R J_y))
        (mulBlock3 (exteriorIn A B D J_x J_y) (exteriorShift B R J_y))
      = exteriorOut (schurSlow A B R) D (propagatedSourceRows J_x J_y R B) (collisionMatrix J_y R) := by
    rw [hML]
    dsimp only [trB3, exteriorShift, mulBlock3, exteriorOut]
    rw [trM_id, trM_zero, trM_zero, trM_zero, trM_id, trM_zero, trM_id,
        trM_mul, trM_trM, trM_mul, trM_trM, hR_skew, mulM_neg_right, mulM_neg_right]
    rw [mulM_id_left, mulM_zero_left, addM_zero, mulM_zero_right, addM_zero,
        mulM_id_left, mulM_zero_left, addM_zero, mulM_zero_right, addM_zero,
        mulM_id_left, mulM_zero_left, addM_zero, mulM_neg_left, mulM_assoc J_y R D, hRD, mulM_id_right, addM_neg,
        mulM_zero_left, mulM_id_left, zero_addM, mulM_zero_right, addM_zero,
        mulM_zero_left, mulM_id_left, zero_addM, mulM_zero_right, addM_zero,
        mulM_zero_left, mulM_id_left, zero_addM, mulM_neg_left, mulM_assoc B R D, hRD, mulM_id_right, addM_neg,
        mulM_zero_left, mulM_zero_left, addM_zero, mulM_zero_right, addM_zero,
        mulM_zero_left, mulM_zero_left, addM_zero, mulM_zero_right, addM_zero,
        mulM_zero_left, mulM_zero_left, addM_zero, mulM_id_left, zero_addM]
    have h21 : addM (negM (trM J_x)) (mulM B (mulM R (trM J_y)))
             = negM (trM (propagatedSourceRows J_x J_y R B)) := by
      unfold propagatedSourceRows
      rw [trM_add, trM_mul, trM_mul, trM_trM, hR_skew,
          mulM_neg_right, mulM_neg_left, mulM_assoc, negM_add, negM_neg]
    rw [h21]
  have hTheta1 :
      propagatedSourceVec B R (mulM (trM J_x) zeta) (mulM (trM J_y) zeta)
      = mulM (trM (propagatedSourceRows J_x J_y R B)) zeta := by
    unfold propagatedSourceVec propagatedSourceRows
    rw [trM_add, mulM_add_left, trM_mul, trM_mul, trM_trM, mulM_assoc, mulM_assoc]
  have hTheta2 :
      propagatedSourceVec B R (mulM (trM J_x) zeta) (mulM (trM J_y) zeta)
      = subM (mulM (trM J_x) zeta) (mulM B (mulM R (mulM (trM J_y) zeta))) := by
    unfold propagatedSourceVec
    rw [hR_skew, mulM_neg_left, mulM_neg_right, <- subM_eq_add_neg]
  have hDot :
      dotVec (propagatedSourceVec B R (mulM (trM J_x) zeta) (mulM (trM J_y) zeta)) x
      = dotVec (mulM (trM J_x) zeta) x
        + bilinForm (mulM (trM J_y) zeta) (mulM R (trM B)) x := by
    let ey := mulM (trM J_y) zeta
    change dotVec (propagatedSourceVec B R (mulM (trM J_x) zeta) ey) x
         = dotVec (mulM (trM J_x) zeta) x + bilinForm ey (mulM R (trM B)) x
    unfold dotVec bilinForm propagatedSourceVec
    rw [trM_add, mulM_add_left, scalarOf1_add,
        trM_mul B (mulM (trM R) ey), trM_mul (trM R) ey, trM_trM R,
        mulM_assoc (mulM (trM ey) R) (trM B) x,
        mulM_assoc (trM ey) R (mulM (trM B) x),
        <- mulM_assoc R (trM B) x]
  exact And.intro hMin_skew
    (And.intro hF_skew
      (And.intro hCong (And.intro hTheta1 (And.intro hTheta2 hDot))))

/-- Polarized two-slot completion of the square and minus-action `-C_f * L_op` sign bridge
    (companion `PR #268` at `fe2a0293`, `NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md`
    lines 48-60; `open_covariance_supplier.md` Eq. (11) line 198;
    `composed_kernel_and_gap.md` Eq. (13) line 150). -/
theorem polarized_source_square {p m n : Nat}
    (A : QMat m m) (B : QMat m n) (D R C_f C_f_inv L_op L_op_inv : QMat n n)
    (J_y : QMat p n)
    (x1 x2 eta_x1 eta_x2 : QVec m)
    (y1 y2 eta_y1 eta_y2 : QVec n)
    (hD_skew : trM D = negM D)
    (hDR : mulM D R = idM n)
    (hRD : mulM R D = idM n) :
    let S := schurSlow A B R
    let theta1 := propagatedSourceVec B R eta_x1 eta_y1
    let theta2 := propagatedSourceVec B R eta_x2 eta_y2
    let y_tilde1 := subM (subM y1 (mulM R (mulM (trM B) x1))) (mulM R eta_y1)
    let y_tilde2 := subM (subM y2 (mulM R (mulM (trM B) x2))) (mulM R eta_y2)
    let quadIn :=
      bilinForm x1 A x2 + bilinForm x1 B y2
      - bilinForm y1 (trM B) x2 + bilinForm y1 D y2
    let linIn :=
      dotVec eta_x1 x2 + dotVec eta_y1 y2 - dotVec x1 eta_x2 - dotVec y1 eta_y2
    (quadIn + linIn
      = bilinForm x1 S x2 + bilinForm y_tilde1 D y_tilde2
        + (dotVec theta1 x2 - dotVec x1 theta2)
        + bilinForm eta_y1 R eta_y2)
    /\ (mulM C_f C_f_inv = idM n ->
        mulM C_f_inv C_f = idM n ->
        mulM L_op L_op_inv = idM n ->
        mulM L_op_inv L_op = idM n ->
        let D_minus := negM (mulM C_f L_op)
        let R_minus := negM (mulM L_op_inv C_f_inv)
        mulM D_minus R_minus = idM n
        /\ mulM R_minus D_minus = idM n
        /\ collisionMatrix J_y R_minus = negM (mulM J_y (mulM L_op_inv (mulM C_f_inv (trM J_y))))) := by
  dsimp only
  have hR_skew : trM R = negM R := skew_inverse_is_skew D R hD_skew hDR
  refine And.intro ?_ ?_
  . have hDy2 :
        mulM D (subM (subM y2 (mulM R (mulM (trM B) x2))) (mulM R eta_y2))
        = subM (subM (mulM D y2) (mulM (trM B) x2)) eta_y2 := by
      rw [mulM_sub_right, mulM_sub_right,
          <- mulM_assoc D R (mulM (trM B) x2), hDR, mulM_id_left,
          <- mulM_assoc D R eta_y2, hDR, mulM_id_left]
    have hyt1 :
        trM (subM (subM y1 (mulM R (mulM (trM B) x1))) (mulM R eta_y1))
        = addM (addM (trM y1) (mulM (trM x1) (mulM B R))) (mulM (trM eta_y1) R) := by
      rw [trM_sub, trM_sub, trM_mul, trM_mul, trM_trM, trM_mul, hR_skew,
          mulM_neg_right, mulM_neg_right, mulM_assoc (trM x1) B R,
          subM_eq_add_neg (trM y1), negM_neg,
          subM_eq_add_neg _ (negM (mulM (trM eta_y1) R)), negM_neg]
    have hDterm :
        bilinForm (subM (subM y1 (mulM R (mulM (trM B) x1))) (mulM R eta_y1)) D
                  (subM (subM y2 (mulM R (mulM (trM B) x2))) (mulM R eta_y2))
        = (bilinForm y1 D y2 - bilinForm y1 (trM B) x2 - dotVec y1 eta_y2)
          + (bilinForm x1 B y2 - bilinForm x1 (mulM B (mulM R (trM B))) x2
             - bilinForm x1 (mulM B R) eta_y2)
          + (dotVec eta_y1 y2 - bilinForm eta_y1 (mulM R (trM B)) x2
             - bilinForm eta_y1 R eta_y2) := by
      unfold bilinForm dotVec
      rw [hDy2, hyt1, mulM_add_left, mulM_add_left, scalarOf1_add, scalarOf1_add]
      rw [mulM_sub_right, mulM_sub_right, scalarOf1_sub, scalarOf1_sub]
      rw [mulM_sub_right, mulM_sub_right, scalarOf1_sub, scalarOf1_sub]
      rw [mulM_sub_right, mulM_sub_right, scalarOf1_sub, scalarOf1_sub]
      have c1 : mulM (mulM (trM x1) (mulM B R)) (mulM D y2) = mulM (trM x1) (mulM B y2) := by
        rw [mulM_assoc (trM x1) (mulM B R), mulM_assoc B R (mulM D y2),
            <- mulM_assoc R D y2, hRD, mulM_id_left]
      have c2 : mulM (mulM (trM x1) (mulM B R)) (mulM (trM B) x2)
              = mulM (trM x1) (mulM (mulM B (mulM R (trM B))) x2) := by
        rw [mulM_assoc (trM x1), mulM_assoc B R (mulM (trM B) x2),
            <- mulM_assoc R (trM B) x2, <- mulM_assoc B (mulM R (trM B)) x2]
      have c3 : mulM (mulM (trM x1) (mulM B R)) eta_y2 = mulM (trM x1) (mulM (mulM B R) eta_y2) := by
        rw [mulM_assoc]
      have c4 : mulM (mulM (trM eta_y1) R) (mulM D y2) = mulM (trM eta_y1) y2 := by
        rw [mulM_assoc, <- mulM_assoc R D y2, hRD, mulM_id_left]
      have c5 : mulM (mulM (trM eta_y1) R) (mulM (trM B) x2)
              = mulM (trM eta_y1) (mulM (mulM R (trM B)) x2) := by
        rw [mulM_assoc, <- mulM_assoc R (trM B) x2]
      have c6 : mulM (mulM (trM eta_y1) R) eta_y2 = mulM (trM eta_y1) (mulM R eta_y2) := by
        rw [mulM_assoc]
      rw [c1, c2, c3, c4, c5, c6]
    have hSterm :
        bilinForm x1 (schurSlow A B R) x2
        = bilinForm x1 A x2 + bilinForm x1 (mulM B (mulM R (trM B))) x2 := by
      unfold bilinForm schurSlow
      rw [mulM_add_left, mulM_add_right, scalarOf1_add]
    have hTh1 :
        dotVec (propagatedSourceVec B R eta_x1 eta_y1) x2
        = dotVec eta_x1 x2 + bilinForm eta_y1 (mulM R (trM B)) x2 := by
      unfold dotVec bilinForm propagatedSourceVec
      rw [trM_add, mulM_add_left, scalarOf1_add,
          trM_mul, trM_mul, trM_trM,
          mulM_assoc (mulM (trM eta_y1) R) (trM B) x2,
          mulM_assoc (trM eta_y1) R (mulM (trM B) x2),
          <- mulM_assoc R (trM B) x2]
    have hTh2 :
        dotVec x1 (propagatedSourceVec B R eta_x2 eta_y2)
        = dotVec x1 eta_x2 - bilinForm x1 (mulM B R) eta_y2 := by
      unfold dotVec bilinForm propagatedSourceVec
      rw [hR_skew, mulM_neg_left, mulM_neg_right,
          mulM_add_right, mulM_neg_right, scalarOf1_add, scalarOf1_neg,
          <- mulM_assoc B R eta_y2, <- qsub_eq_add_neg]
    rw [hDterm, hSterm, hTh1, hTh2]
    have halg : forall xAx xBy yBx yDy ex1 ey1 ex2 ey2 u v w c : QRat,
        (xAx + xBy - yBx + yDy) + (ex1 + ey1 - ex2 - ey2)
        = (xAx + u)
          + ((yDy - yBx - ey2) + (xBy - u - v) + (ey1 - w - c))
          + ((ex1 + w) - (ex2 - v))
          + c := by
      intro xAx xBy yBx yDy ex1 ey1 ex2 ey2 u v w c
      let Q := xAx + xBy - yBx + yDy
      have p1 : (xAx + u) + ((yDy - yBx - ey2) + (xBy - u - v))
              = (Q - ey2) - v := by
        dsimp only [Q]
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((xAx + u) + ((yDy - yBx - ey2) + (xBy - u - v)))
                 - ((xAx + xBy - yBx + yDy - ey2) - v)
               = (xAx - xAx) + (xBy - xBy) + (yBx - yBx) + (yDy - yDy)
                 + (ey2 - ey2) + (u - u) + (v - v) := by qring
        rw [e]
        simp only [qsub_self, qadd_zero]
      have p2 : ((Q - ey2 - v) + (ey1 - w - c)) + ((ex1 + w) - (ex2 - v)) + c
              = Q + (ex1 + ey1 - ex2 - ey2) := by
        apply (qsub_eq_zero_iff _ _).mp
        have e : (((Q - ey2 - v) + (ey1 - w - c)) + ((ex1 + w) - (ex2 - v)) + c)
                 - (Q + (ex1 + ey1 - ex2 - ey2))
               = (Q - Q) + (ex1 - ex1) + (ey1 - ey1) + (ex2 - ex2) + (ey2 - ey2)
                 + (v - v) + (w - w) + (c - c) := by qring
        rw [e]
        simp only [qsub_self, qadd_zero]
      rw [<- qadd_assoc (xAx + u) _ (ey1 - w - c), p1, p2]
    exact halg _ _ _ _ _ _ _ _ _ _ _ _
  . intro hCfR hCfL hLopR hLopL
    refine And.intro ?_ (And.intro ?_ ?_)
    . rw [mulM_neg_left, mulM_neg_right, negM_neg,
          mulM_assoc C_f L_op (mulM L_op_inv C_f_inv),
          <- mulM_assoc L_op L_op_inv C_f_inv, hLopR, mulM_id_left, hCfR]
    . rw [mulM_neg_left, mulM_neg_right, negM_neg,
          mulM_assoc L_op_inv C_f_inv (mulM C_f L_op),
          <- mulM_assoc C_f_inv C_f L_op, hCfL, mulM_id_left, hLopL]
    . unfold collisionMatrix
      rw [mulM_neg_left, mulM_neg_right, mulM_assoc L_op_inv C_f_inv (trM J_y)]

/-! ## Section 4: Coincident Stress Jets, `delta D` Negative Control, Sequential Fubini, & Singular Fixture -/

/-- First-order matrix jet `X_0 + h * dX (mod h^2)` over `QMat m n`. -/
abbrev JetMat (m n : Nat) := Prod (QMat m n) (QMat m n)

def jetId (n : Nat) : JetMat n n := (idM n, zeroM n n)

def jetAdd {m n : Nat} (X Y : JetMat m n) : JetMat m n :=
  (addM X.1 Y.1, addM X.2 Y.2)

def jetTr {m n : Nat} (X : JetMat m n) : JetMat n m :=
  (trM X.1, trM X.2)

def jetMul {m n p : Nat} (X : JetMat m n) (Y : JetMat n p) : JetMat m p :=
  (mulM X.1 Y.1, addM (mulM X.1 Y.2) (mulM X.2 Y.1))

def jetSchur {m n : Nat} (A : JetMat m m) (B : JetMat m n) (R : JetMat n n) : JetMat m m :=
  jetAdd A (jetMul B (jetMul R (jetTr B)))

def jetPropSource {p m n : Nat}
    (J_x : JetMat p m) (J_y : JetMat p n) (R : JetMat n n) (B : JetMat m n) : JetMat p m :=
  jetAdd J_x (jetMul J_y (jetMul R (jetTr B)))

def jetCollision {p n : Nat} (J_y : JetMat p n) (R : JetMat n n) : JetMat p p :=
  jetMul J_y (jetMul R (jetTr J_y))

/-- Simultaneous first-order stress/composite-bilinear jet derivatives and finite-`h`
    resolvent remainder (companion `PR #268` at `fe2a0293`,
    `NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md` lines 71-94):
    1. `R(h) = R_0 + h * dR` inverts `D_0 + h * dD (mod h^2)` iff `dR = -R_0 * dD * R_0`;
    2. For finite `h : QRat`, `R_h - R_0 = -h * R_0 * dD * R_h = -h * R_0 * dD * R_0 + h^2 * R_0 * dD * R_0 * dD * R_h`;
    3. Exact first-order derivatives `dS`, `dJ_slow_out` (`d_theta^T * x`), and `dF_coll`. -/
theorem stress_jet_contacts {p m n : Nat}
    (A_0 dA : QMat m m) (B_0 dB : QMat m n)
    (D_0 dD R_0 dR R_h : QMat n n)
    (J_x0 dJ_x : QMat p m) (J_y0 dJ_y : QMat p n)
    (_eta_x0 d_eta_x x : QVec m) (eta_y0 d_eta_y : QVec n)
    (h : QRat)
    (hD0_skew : trM D_0 = negM D_0)
    (hdD_skew : trM dD = negM dD)
    (hDR0 : mulM D_0 R_0 = idM n)
    (hRD0 : mulM R_0 D_0 = idM n) :
    let dR_true := negM (mulM R_0 (mulM dD R_0))
    let R_jet : JetMat n n := (R_0, dR_true)
    let S_jet := jetSchur (A_0, dA) (B_0, dB) R_jet
    let J_jet := jetPropSource (J_x0, dJ_x) (J_y0, dJ_y) R_jet (B_0, dB)
    let F_jet := jetCollision (J_y0, dJ_y) R_jet
    let d_theta :=
      addM (addM d_eta_x (mulM dB (mulM (trM R_0) eta_y0)))
           (addM (mulM B_0 (mulM (trM dR_true) eta_y0))
                 (mulM B_0 (mulM (trM R_0) d_eta_y)))
    (jetMul (D_0, dD) (R_0, dR) = jetId n <-> dR = dR_true)
    /\ jetMul R_jet (D_0, dD) = jetId n
    /\ (mulM (addM D_0 (smulM h dD)) R_h = idM n ->
        subM R_h R_0 = negM (smulM h (mulM R_0 (mulM dD R_h)))
        /\ subM R_h R_0
           = addM (negM (smulM h (mulM R_0 (mulM dD R_0))))
                  (smulM (h * h) (mulM R_0 (mulM dD (mulM R_0 (mulM dD R_h))))))
    /\ S_jet.2 = subM (addM (addM dA (mulM dB (mulM R_0 (trM B_0))))
                            (mulM B_0 (mulM R_0 (trM dB))))
                      (mulM B_0 (mulM R_0 (mulM dD (mulM R_0 (trM B_0)))))
    /\ J_jet.2 = addM (subM (addM dJ_x (mulM dJ_y (mulM R_0 (trM B_0))))
                            (mulM J_y0 (mulM R_0 (mulM dD (mulM R_0 (trM B_0))))))
                      (mulM J_y0 (mulM R_0 (trM dB)))
    /\ dotVec d_theta x
       = dotVec d_eta_x x + bilinForm d_eta_y (mulM R_0 (trM B_0)) x
         + bilinForm eta_y0
             (addM (negM (mulM R_0 (mulM dD (mulM R_0 (trM B_0)))))
                   (mulM R_0 (trM dB))) x
    /\ F_jet.2 = subM (addM (mulM dJ_y (mulM R_0 (trM J_y0)))
                            (mulM J_y0 (mulM R_0 (trM dJ_y))))
                      (mulM J_y0 (mulM R_0 (mulM dD (mulM R_0 (trM J_y0))))) := by
  dsimp only
  have hR0_skew : trM R_0 = negM R_0 := skew_inverse_is_skew D_0 R_0 hD0_skew hDR0
  have hdR_iff :
      jetMul (D_0, dD) (R_0, dR) = jetId n <-> dR = negM (mulM R_0 (mulM dD R_0)) := by
    unfold jetMul jetId
    rw [Prod.mk.injEq, hDR0]
    constructor
    . intro hp
      have hm := congrArg (fun X => mulM R_0 X) hp.2
      dsimp only at hm
      rw [mulM_add_right, <- mulM_assoc R_0 D_0 dR, hRD0, mulM_id_left, mulM_zero_right] at hm
      have hsub := congrArg (fun X => addM X (negM (mulM R_0 (mulM dD R_0)))) hm
      dsimp only at hsub
      rw [addM_assoc, addM_neg, addM_zero, zero_addM] at hsub
      exact hsub
    . intro hdR
      refine And.intro rfl ?_
      rw [hdR, mulM_neg_right, <- mulM_assoc D_0 R_0 (mulM dD R_0), hDR0, mulM_id_left, neg_addM]
  have hRD_jet : jetMul (R_0, negM (mulM R_0 (mulM dD R_0))) (D_0, dD) = jetId n := by
    unfold jetMul jetId
    rw [Prod.mk.injEq]
    refine And.intro hRD0 ?_
    rw [mulM_neg_left, mulM_assoc R_0 (mulM dD R_0) D_0,
        mulM_assoc dD R_0 D_0, hRD0, mulM_id_right, addM_neg]
  have hFinRes :
      mulM (addM D_0 (smulM h dD)) R_h = idM n ->
      subM R_h R_0 = negM (smulM h (mulM R_0 (mulM dD R_h)))
      /\ subM R_h R_0
         = addM (negM (smulM h (mulM R_0 (mulM dD R_0))))
                (smulM (h * h) (mulM R_0 (mulM dD (mulM R_0 (mulM dD R_h))))) := by
    intro hDh
    have hm := congrArg (fun X => mulM R_0 X) hDh
    dsimp only at hm
    rw [mulM_add_left, mulM_add_right, <- mulM_assoc R_0 D_0 R_h, hRD0, mulM_id_left,
        mulM_smul_left, mulM_smul_right, <- mulM_assoc R_0 dD R_h,
        mulM_assoc R_0 dD R_h, mulM_id_right] at hm
    have hdiff1 : subM R_h R_0 = negM (smulM h (mulM R_0 (mulM dD R_h))) := by
      have hs := congrArg (fun X => addM X (negM (smulM h (mulM R_0 (mulM dD R_h))))) hm
      dsimp only at hs
      rw [addM_assoc, addM_neg, addM_zero] at hs
      have hs2 := congrArg (fun X => subM X R_0) hs
      dsimp only at hs2
      rw [subM_eq_add_neg (addM R_0 _), addM_comm R_0 _,
          addM_assoc, addM_neg, addM_zero] at hs2
      exact hs2
    refine And.intro hdiff1 ?_
    have hsplit : R_h = addM R_0 (subM R_h R_0) := by
      funext i j
      dsimp only [addM, subM]
      rw [qadd_comm (R_0 i j), qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
    have hstep :
        negM (smulM h (mulM R_0 (mulM dD R_h)))
        = addM (negM (smulM h (mulM R_0 (mulM dD R_0))))
               (smulM (h * h) (mulM R_0 (mulM dD (mulM R_0 (mulM dD R_h))))) := by
      conv => lhs; rw [hsplit]
      rw [mulM_add_right, mulM_add_right, hdiff1,
          mulM_neg_right, mulM_neg_right, mulM_smul_right, mulM_smul_right]
      funext i j
      dsimp only [negM, smulM, addM]
      rw [qmul_add, qneg_add, qmul_neg, qneg_neg, <- qmul_assoc h h]
    rw [hdiff1, hstep]
  have hdS :
      (jetSchur (A_0, dA) (B_0, dB) (R_0, negM (mulM R_0 (mulM dD R_0)))).2
      = subM (addM (addM dA (mulM dB (mulM R_0 (trM B_0))))
                   (mulM B_0 (mulM R_0 (trM dB))))
             (mulM B_0 (mulM R_0 (mulM dD (mulM R_0 (trM B_0))))) := by
    dsimp only [jetSchur, jetAdd, jetMul, jetTr]
    rw [mulM_add_right, mulM_neg_left, mulM_neg_right,
        mulM_assoc R_0 (mulM dD R_0) (trM B_0), mulM_assoc dD R_0 (trM B_0)]
    funext i j
    dsimp only [addM, subM, negM]
    rw [qsub_eq_add_neg]
    qring
  have hdJ :
      (jetPropSource (J_x0, dJ_x) (J_y0, dJ_y) (R_0, negM (mulM R_0 (mulM dD R_0))) (B_0, dB)).2
      = addM (subM (addM dJ_x (mulM dJ_y (mulM R_0 (trM B_0))))
                   (mulM J_y0 (mulM R_0 (mulM dD (mulM R_0 (trM B_0))))))
             (mulM J_y0 (mulM R_0 (trM dB))) := by
    dsimp only [jetPropSource, jetAdd, jetMul, jetTr]
    rw [mulM_add_right, mulM_neg_left, mulM_neg_right,
        mulM_assoc R_0 (mulM dD R_0) (trM B_0), mulM_assoc dD R_0 (trM B_0)]
    funext i j
    dsimp only [addM, subM, negM]
    rw [qsub_eq_add_neg]
    qring
  have hdTheta :
      dotVec
        (addM (addM d_eta_x (mulM dB (mulM (trM R_0) eta_y0)))
              (addM (mulM B_0 (mulM (trM (negM (mulM R_0 (mulM dD R_0)))) eta_y0))
                    (mulM B_0 (mulM (trM R_0) d_eta_y)))) x
      = dotVec d_eta_x x + bilinForm d_eta_y (mulM R_0 (trM B_0)) x
        + bilinForm eta_y0
            (addM (negM (mulM R_0 (mulM dD (mulM R_0 (trM B_0)))))
                  (mulM R_0 (trM dB))) x := by
    have htr_prod :
        trM (mulM R_0 (mulM dD R_0)) = negM (mulM R_0 (mulM dD R_0)) := by
      rw [trM_mul, trM_mul, hR0_skew, hdD_skew,
          mulM_neg_left, mulM_neg_right, mulM_neg_right, negM_neg, mulM_assoc]
    have htr_dR :
        trM (negM (mulM R_0 (mulM dD R_0))) = mulM R_0 (mulM dD R_0) := by
      rw [trM_neg, htr_prod, negM_neg]
    rw [htr_dR]
    unfold dotVec bilinForm
    rw [trM_add, trM_add, trM_add,
        mulM_add_left, mulM_add_left, mulM_add_left,
        scalarOf1_add, scalarOf1_add, scalarOf1_add]
    have t1 : mulM (trM (mulM dB (mulM (trM R_0) eta_y0))) x
            = mulM (trM eta_y0) (mulM (mulM R_0 (trM dB)) x) := by
      rw [trM_mul, trM_mul, trM_trM, mulM_assoc, mulM_assoc, <- mulM_assoc R_0 (trM dB) x]
    have t2 : mulM (trM (mulM B_0 (mulM (mulM R_0 (mulM dD R_0)) eta_y0))) x
            = mulM (trM eta_y0) (mulM (negM (mulM R_0 (mulM dD (mulM R_0 (trM B_0))))) x) := by
      rw [trM_mul B_0 _, trM_mul (mulM R_0 (mulM dD R_0)) eta_y0, htr_prod,
          mulM_neg_right, mulM_neg_left, mulM_neg_left, mulM_neg_left, mulM_neg_right]
      apply congrArg negM
      simp only [mulM_assoc]
    have t3 : mulM (trM (mulM B_0 (mulM (trM R_0) d_eta_y))) x
            = mulM (trM d_eta_y) (mulM (mulM R_0 (trM B_0)) x) := by
      rw [trM_mul, trM_mul, trM_trM, mulM_assoc, mulM_assoc, <- mulM_assoc R_0 (trM B_0) x]
    rw [t1, t2, t3, mulM_add_left, mulM_add_right, scalarOf1_add]
    qring
  have hdF :
      (jetCollision (J_y0, dJ_y) (R_0, negM (mulM R_0 (mulM dD R_0)))).2
      = subM (addM (mulM dJ_y (mulM R_0 (trM J_y0)))
                   (mulM J_y0 (mulM R_0 (trM dJ_y))))
             (mulM J_y0 (mulM R_0 (mulM dD (mulM R_0 (trM J_y0))))) := by
    dsimp only [jetCollision, jetMul, jetTr]
    rw [mulM_add_right, mulM_neg_left, mulM_neg_right,
        mulM_assoc R_0 (mulM dD R_0) (trM J_y0), mulM_assoc dD R_0 (trM J_y0)]
    funext i j
    dsimp only [addM, subM, negM]
    rw [qsub_eq_add_neg]
    qring
  exact And.intro hdR_iff
    (And.intro hRD_jet
      (And.intro hFinRes (And.intro hdS (And.intro hdJ (And.intro hdTheta hdF)))))

/-- Explicit negative-control theorem (companion `PR #268` at `fe2a0293`,
    `NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md` lines 82-97):
    omitting the `delta D` (`dD`) fluctuation-propagator response (`dR = 0` instead of
    `-R_0 * dD * R_0`) shifts `(dS, dJ_slow_out, dF_coll)` by
    `(-B_0 * R_0 * dD * R_0 * B_0^T, -J_y0 * R_0 * dD * R_0 * B_0^T, -J_y0 * R_0 * dD * R_0 * J_y0^T)`,
    which are all strictly nonzero even for stress-independent source rows `dJ_x = 0, dJ_y = 0`. -/
theorem missing_deltaD_breaks_rg {p m n : Nat}
    (A_0 dA : QMat m m) (B_0 dB : QMat m n)
    (D_0 dD R_0 : QMat n n)
    (J_x0 dJ_x : QMat p m) (J_y0 dJ_y : QMat p n)
    (hD0_skew : trM D_0 = negM D_0)
    (hdD_skew : trM dD = negM dD)
    (hDR0 : mulM D_0 R_0 = idM n)
    (hRD0 : mulM R_0 D_0 = idM n) :
    let R_true : JetMat n n := (R_0, negM (mulM R_0 (mulM dD R_0)))
    let R_omit : JetMat n n := (R_0, zeroM n n)
    let dS_true := (jetSchur (A_0, dA) (B_0, dB) R_true).2
    let dS_omit := (jetSchur (A_0, dA) (B_0, dB) R_omit).2
    let dJ_true := (jetPropSource (J_x0, dJ_x) (J_y0, dJ_y) R_true (B_0, dB)).2
    let dJ_omit := (jetPropSource (J_x0, dJ_x) (J_y0, dJ_y) R_omit (B_0, dB)).2
    let dF_true := (jetCollision (J_y0, dJ_y) R_true).2
    let dF_omit := (jetCollision (J_y0, dJ_y) R_omit).2
    subM dS_true dS_omit = negM (mulM B_0 (mulM R_0 (mulM dD (mulM R_0 (trM B_0)))))
    /\ subM dJ_true dJ_omit = negM (mulM J_y0 (mulM R_0 (mulM dD (mulM R_0 (trM B_0)))))
    /\ subM dF_true dF_omit = negM (mulM J_y0 (mulM R_0 (mulM dD (mulM R_0 (trM J_y0)))))
    /\ (let f0 : Fin 2 := Fin.mk 0 (by decide)
        let f1 : Fin 2 := Fin.mk 1 (by decide)
        let J2 : QMat 2 2 := fun i j =>
          if i = f0 /\ j = f1 then 1 else if i = f1 /\ j = f0 then -1 else 0
        let D_fix := smulM 2 J2
        let R_fix := smulM (mkQ (-1) 2 (by decide)) J2
        let dD_fix := J2
        let dS_err := negM (mulM (idM 2) (mulM R_fix (mulM dD_fix (mulM R_fix (trM (idM 2))))))
        trM D_fix = negM D_fix
        /\ mulM D_fix R_fix = idM 2
        /\ Ne ((jetMul (D_fix, dD_fix) (R_fix, zeroM 2 2)).2 f0 f0) 0
        /\ Ne (dS_err f0 f1) 0) := by
  dsimp only
  have hmain := stress_jet_contacts A_0 dA B_0 dB D_0 dD R_0 (zeroM n n) R_0
                  J_x0 dJ_x J_y0 dJ_y (zeroM m 1) (zeroM m 1) (zeroM m 1)
                  (zeroM n 1) (zeroM n 1) 0 hD0_skew hdD_skew hDR0 hRD0
  dsimp only at hmain
  have hS_omit :
      (jetSchur (A_0, dA) (B_0, dB) (R_0, zeroM n n)).2
      = addM (addM dA (mulM dB (mulM R_0 (trM B_0))))
             (mulM B_0 (mulM R_0 (trM dB))) := by
    dsimp only [jetSchur, jetAdd, jetMul, jetTr]
    rw [mulM_zero_left, addM_zero, addM_comm (mulM B_0 _) _, <- addM_assoc]
  have hJ_omit :
      (jetPropSource (J_x0, dJ_x) (J_y0, dJ_y) (R_0, zeroM n n) (B_0, dB)).2
      = addM (addM dJ_x (mulM dJ_y (mulM R_0 (trM B_0))))
             (mulM J_y0 (mulM R_0 (trM dB))) := by
    dsimp only [jetPropSource, jetAdd, jetMul, jetTr]
    rw [mulM_zero_left, addM_zero, addM_comm (mulM J_y0 _) _, <- addM_assoc]
  have hF_omit :
      (jetCollision (J_y0, dJ_y) (R_0, zeroM n n)).2
      = addM (mulM dJ_y (mulM R_0 (trM J_y0)))
             (mulM J_y0 (mulM R_0 (trM dJ_y))) := by
    dsimp only [jetCollision, jetMul, jetTr]
    rw [mulM_zero_left, addM_zero, addM_comm]
  refine And.intro ?_ (And.intro ?_ (And.intro ?_ ?_))
  . rw [hmain.2.2.2.1, hS_omit]
    funext i j; dsimp only [subM, addM, negM]
    let X := dA i j + mulM dB (mulM R_0 (trM B_0)) i j + mulM B_0 (mulM R_0 (trM dB)) i j
    let Y := mulM B_0 (mulM R_0 (mulM dD (mulM R_0 (trM B_0)))) i j
    change (X - Y) - X = -Y
    apply (qsub_eq_zero_iff _ _).mp
    have e : ((X - Y) - X) - (-Y) = (X - X) + (Y - Y) := by qring
    rw [e, qsub_self, qsub_self, qadd_zero]
  . rw [hmain.2.2.2.2.1, hJ_omit]
    funext i j; dsimp only [subM, addM, negM]
    let X := dJ_x i j + mulM dJ_y (mulM R_0 (trM B_0)) i j
    let Y := mulM J_y0 (mulM R_0 (mulM dD (mulM R_0 (trM B_0)))) i j
    let Z := mulM J_y0 (mulM R_0 (trM dB)) i j
    change (X - Y + Z) - (X + Z) = -Y
    apply (qsub_eq_zero_iff _ _).mp
    have e : ((X - Y + Z) - (X + Z)) - (-Y) = (X - X) + (Y - Y) + (Z - Z) := by qring
    rw [e, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero]
  . rw [hmain.2.2.2.2.2.2, hF_omit]
    funext i j; dsimp only [subM, addM, negM]
    let X := mulM dJ_y (mulM R_0 (trM J_y0)) i j + mulM J_y0 (mulM R_0 (trM dJ_y)) i j
    let Y := mulM J_y0 (mulM R_0 (mulM dD (mulM R_0 (trM J_y0)))) i j
    change (X - Y) - X = -Y
    apply (qsub_eq_zero_iff _ _).mp
    have e : ((X - Y) - X) - (-Y) = (X - X) + (Y - Y) := by qring
    rw [e, qsub_self, qsub_self, qadd_zero]
  . let f0 : Fin 2 := Fin.mk 0 (by decide)
    let f1 : Fin 2 := Fin.mk 1 (by decide)
    let J2 : QMat 2 2 := fun i j =>
      if i = f0 /\ j = f1 then 1 else if i = f1 /\ j = f0 then -1 else 0
    have fin2_cases : forall (P : Fin 2 -> Prop), P f0 -> P f1 -> forall k : Fin 2, P k := by
      intro P h0 h1 k
      cases k with
      | mk kv hk =>
        match kv with
        | 0 => exact h0
        | 1 => exact h1
        | kv + 2 => exact False.elim (Nat.not_lt_zero kv (Nat.lt_of_add_lt_add_right hk))
    refine And.intro ?_ (And.intro ?_ (And.intro ?_ ?_))
    . funext i j
      refine fin2_cases (fun i' => trM (smulM 2 J2) i' j = negM (smulM 2 J2) i' j) ?_ ?_ i <;>
        refine fin2_cases (fun j' => trM (smulM 2 J2) _ j' = negM (smulM 2 J2) _ j') ?_ ?_ j <;>
        (dsimp only [trM, negM, smulM, J2, f0, f1]; qnum)
    . funext i j
      refine fin2_cases (fun i' => mulM (smulM 2 J2) (smulM (mkQ (-1) 2 (by decide)) J2) i' j = idM 2 i' j) ?_ ?_ i <;>
        refine fin2_cases (fun j' => mulM (smulM 2 J2) (smulM (mkQ (-1) 2 (by decide)) J2) _ j' = idM 2 _ j') ?_ ?_ j <;>
        (dsimp only [mulM, sumFin, smulM, idM, J2, f0, f1]; qnum)
    . dsimp only [jetMul, addM, mulM, sumFin, smulM, zeroM, J2, f0, f1]
      qnum
    . dsimp only [negM, mulM, sumFin, smulM, idM, trM, J2, f0, f1]
      qnum

private theorem quad_split_joint {a b n1 n2 : Nat}
    (U1 : QMat a n1) (U2 : QMat a n2)
    (V1 : QMat b n1) (V2 : QMat b n2)
    (C12 : QMat n1 n2) (R2 : QMat n2 n2) (R1' : QMat n1 n1)
    (hR2_skew : trM R2 = negM R2) :
    addM (mulM U2 (mulM R2 (trM V2)))
         (mulM (addM U1 (mulM U2 (mulM R2 (trM C12))))
               (mulM R1' (trM (addM V1 (mulM V2 (mulM R2 (trM C12)))))))
    = addM
        (addM (mulM U1 (mulM R1' (trM V1)))
              (mulM U1 (mulM (negM (mulM R1' (mulM C12 R2))) (trM V2))))
        (addM (mulM U2 (mulM (mulM R2 (mulM (trM C12) R1')) (trM V1)))
              (mulM U2 (mulM (subM R2 (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2)))))
                             (trM V2)))) := by
  have htrV :
      trM (addM V1 (mulM V2 (mulM R2 (trM C12))))
      = subM (trM V1) (mulM C12 (mulM R2 (trM V2))) := by
    rw [trM_add, trM_mul, trM_mul, trM_trM, hR2_skew,
        mulM_neg_right, mulM_neg_left, mulM_assoc, <- subM_eq_add_neg]
  rw [htrV, mulM_sub_right, mulM_add_left, mulM_sub_right, mulM_sub_right]
  rw [mulM_neg_left, mulM_neg_right, mulM_sub_left, mulM_sub_right]
  have e1 : mulM U1 (mulM R1' (mulM C12 (mulM R2 (trM V2))))
          = mulM U1 (mulM (mulM R1' (mulM C12 R2)) (trM V2)) := by
    rw [<- mulM_assoc C12 R2 (trM V2), <- mulM_assoc R1' (mulM C12 R2) (trM V2)]
  have e2 : mulM (mulM U2 (mulM R2 (trM C12))) (mulM R1' (trM V1))
          = mulM U2 (mulM (mulM R2 (mulM (trM C12) R1')) (trM V1)) := by
    rw [mulM_assoc U2 (mulM R2 (trM C12)) _,
        mulM_assoc R2 (trM C12) _,
        <- mulM_assoc (trM C12) R1' (trM V1),
        <- mulM_assoc R2 (mulM (trM C12) R1') (trM V1)]
  have e3 : mulM (mulM U2 (mulM R2 (trM C12))) (mulM R1' (mulM C12 (mulM R2 (trM V2))))
          = mulM U2 (mulM (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2)))) (trM V2)) := by
    rw [mulM_assoc U2 (mulM R2 (trM C12)) _,
        mulM_assoc R2 (trM C12) _,
        <- mulM_assoc C12 R2 (trM V2),
        <- mulM_assoc R1' (mulM C12 R2) (trM V2),
        <- mulM_assoc (trM C12) (mulM R1' (mulM C12 R2)) (trM V2),
        <- mulM_assoc R2 (mulM (trM C12) (mulM R1' (mulM C12 R2))) (trM V2)]
  rw [e1, e2, e3]
  funext i j
  dsimp only [addM, subM, negM]
  rw [qsub_eq_add_neg, qsub_eq_add_neg, qsub_eq_add_neg]
  qring

/-- Two-stage sequential fast blocking Fubini and intermediate collision-contact necessity
    (companion `PR #268` at `fe2a0293`, `NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md`
    lines 147-166):
    eliminating inner fast block `y_2` (`D_2`) followed by outer fast block `y_1`
    (`D_1' = D_1 + C_12 * R_2 * C_12^T`) reproduces the exact single-step `(n_1 + n_2)`
    joint Schur operator, propagated slow source, and summed collision contact
    `F_coll_2 + F_coll_1 = F_coll_joint`. -/
theorem sequential_block_fubini {p m n1 n2 : Nat}
    (A : QMat m m) (B1 : QMat m n1) (B2 : QMat m n2)
    (D1 R1' : QMat n1 n1) (C12 : QMat n1 n2) (D2 R2 : QMat n2 n2)
    (Jx : QMat p m) (J1 : QMat p n1) (J2 : QMat p n2)
    (hD2_skew : trM D2 = negM D2)
    (hDR2 : mulM D2 R2 = idM n2)
    (hRD2 : mulM R2 D2 = idM n2)
    (hDR1' : mulM (schurSlow D1 C12 R2) R1' = idM n1)
    (hRD1' : mulM R1' (schurSlow D1 C12 R2) = idM n1) :
    let D_joint : Block2 n1 n2 := Block2.mk D1 C12 (negM (trM C12)) D2
    let R_joint : Block2 n1 n2 :=
      Block2.mk R1'
       (negM (mulM R1' (mulM C12 R2)))
       (mulM R2 (mulM (trM C12) R1'))
       (subM R2 (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2)))))
    let A_mid := schurSlow A B2 R2
    let B_mid := propagatedSourceRows B1 B2 R2 C12
    let Jx_mid := propagatedSourceRows Jx J2 R2 B2
    let J1_mid := propagatedSourceRows J1 J2 R2 C12
    let F_coll2 := collisionMatrix J2 R2
    let S_seq := schurSlow A_mid B_mid R1'
    let J_seq := propagatedSourceRows Jx_mid J1_mid R1' B_mid
    let F_coll1 := collisionMatrix J1_mid R1'
    let S_joint :=
      addM A
        (addM
          (addM (mulM B1 (mulM R_joint.tl (trM B1)))
                (mulM B1 (mulM R_joint.tr (trM B2))))
          (addM (mulM B2 (mulM R_joint.bl (trM B1)))
                (mulM B2 (mulM R_joint.br (trM B2)))))
    let J_joint :=
      addM Jx
        (addM
          (addM (mulM J1 (mulM R_joint.tl (trM B1)))
                (mulM J1 (mulM R_joint.tr (trM B2))))
          (addM (mulM J2 (mulM R_joint.bl (trM B1)))
                (mulM J2 (mulM R_joint.br (trM B2)))))
    let F_joint :=
      addM
        (addM (mulM J1 (mulM R_joint.tl (trM J1)))
              (mulM J1 (mulM R_joint.tr (trM J2))))
        (addM (mulM J2 (mulM R_joint.bl (trM J1)))
              (mulM J2 (mulM R_joint.br (trM J2))))
    mulBlock2 D_joint R_joint = diagBlock2 (idM n1) (idM n2)
    /\ mulBlock2 R_joint D_joint = diagBlock2 (idM n1) (idM n2)
    /\ S_seq = S_joint
    /\ J_seq = J_joint
    /\ addM F_coll2 F_coll1 = F_joint
    /\ (Ne F_coll2 (zeroM p p) -> Ne F_coll1 F_joint) := by
  dsimp only
  have hR2_skew : trM R2 = negM R2 := skew_inverse_is_skew D2 R2 hD2_skew hDR2
  refine And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_ ?_))))
  . dsimp only [mulBlock2, diagBlock2]
    have b11 :
        addM (mulM D1 R1') (mulM C12 (mulM R2 (mulM (trM C12) R1'))) = idM n1 := by
      have e : mulM C12 (mulM R2 (mulM (trM C12) R1'))
             = mulM (mulM C12 (mulM R2 (trM C12))) R1' := by
        rw [mulM_assoc, mulM_assoc]
      rw [e, <- mulM_add_left]
      exact hDR1'
    have b12 :
        addM (mulM D1 (negM (mulM R1' (mulM C12 R2))))
             (mulM C12 (subM R2 (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2))))))
        = zeroM n1 n2 := by
      rw [mulM_neg_right, mulM_sub_right]
      have e1 : mulM D1 (mulM R1' (mulM C12 R2)) = mulM (mulM D1 R1') (mulM C12 R2) := by
        rw [mulM_assoc]
      have e2 : mulM C12 (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2))))
              = mulM (mulM (mulM C12 (mulM R2 (trM C12))) R1') (mulM C12 R2) := by
        rw [mulM_assoc, mulM_assoc, mulM_assoc]
      rw [e1, e2]
      have hsum :
          addM (negM (mulM (mulM D1 R1') (mulM C12 R2)))
               (subM (mulM C12 R2)
                     (mulM (mulM (mulM C12 (mulM R2 (trM C12))) R1') (mulM C12 R2)))
          = subM (mulM C12 R2)
                 (mulM (addM (mulM D1 R1') (mulM (mulM C12 (mulM R2 (trM C12))) R1'))
                       (mulM C12 R2)) := by
        rw [mulM_add_left]
        funext i j; dsimp only [addM, subM, negM]
        rw [qsub_eq_add_neg, qsub_eq_add_neg, qneg_add]; qring
      rw [hsum, <- mulM_add_left D1 _ R1']
      change subM (mulM C12 R2) (mulM (mulM (schurSlow D1 C12 R2) R1') (mulM C12 R2)) = _
      rw [hDR1', mulM_id_left, subM_self]
    have b21 :
        addM (mulM (negM (trM C12)) R1')
             (mulM D2 (mulM R2 (mulM (trM C12) R1'))) = zeroM n2 n1 := by
      rw [<- mulM_assoc D2 R2 _, hDR2, mulM_id_left, mulM_neg_left, neg_addM]
    have b22 :
        addM (mulM (negM (trM C12)) (negM (mulM R1' (mulM C12 R2))))
             (mulM D2 (subM R2 (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2))))))
        = idM n2 := by
      rw [mulM_neg_left, mulM_neg_right, negM_neg, mulM_sub_right, hDR2,
          <- mulM_assoc D2 R2 _, hDR2, mulM_id_left]
      funext i j; dsimp only [addM, subM]
      rw [qadd_comm, qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
    rw [b11, b12, b21, b22]
  . dsimp only [mulBlock2, diagBlock2]
    have l11 :
        addM (mulM R1' D1) (mulM (negM (mulM R1' (mulM C12 R2))) (negM (trM C12))) = idM n1 := by
      rw [mulM_neg_left, mulM_neg_right, negM_neg,
          mulM_assoc R1' (mulM C12 R2) (trM C12),
          mulM_assoc C12 R2 (trM C12), <- mulM_add_right]
      exact hRD1'
    have l12 :
        addM (mulM R1' C12) (mulM (negM (mulM R1' (mulM C12 R2))) D2) = zeroM n1 n2 := by
      rw [mulM_neg_left, mulM_assoc R1' (mulM C12 R2) D2,
          mulM_assoc C12 R2 D2, hRD2, mulM_id_right, addM_neg]
    have l21 :
        addM (mulM (mulM R2 (mulM (trM C12) R1')) D1)
             (mulM (subM R2 (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2))))) (negM (trM C12)))
        = zeroM n2 n1 := by
      rw [mulM_neg_right, mulM_sub_left]
      have e1 : mulM (mulM R2 (mulM (trM C12) R1')) D1
              = mulM (mulM R2 (trM C12)) (mulM R1' D1) := by
        simp only [mulM_assoc]
      have e2 : mulM (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2)))) (trM C12)
              = mulM (mulM R2 (trM C12)) (mulM R1' (mulM C12 (mulM R2 (trM C12)))) := by
        simp only [mulM_assoc]
      rw [e1, e2]
      have hsum :
          addM (mulM (mulM R2 (trM C12)) (mulM R1' D1))
               (negM (subM (mulM R2 (trM C12))
                           (mulM (mulM R2 (trM C12)) (mulM R1' (mulM C12 (mulM R2 (trM C12)))))))
          = subM (mulM (mulM R2 (trM C12))
                       (addM (mulM R1' D1) (mulM R1' (mulM C12 (mulM R2 (trM C12))))))
                 (mulM R2 (trM C12)) := by
        rw [mulM_add_right]
        funext i j; dsimp only [addM, subM, negM]
        apply (qsub_eq_zero_iff _ _).mp
        let U := mulM (mulM R2 (trM C12)) (mulM R1' D1) i j
        let V := mulM R2 (trM C12) i j
        let W := mulM (mulM R2 (trM C12)) (mulM R1' (mulM C12 (mulM R2 (trM C12)))) i j
        change (U + -(V - W)) - ((U + W) - V) = 0
        have eq0 : (U + -(V - W)) - ((U + W) - V) = (U - U) + (V - V) + (W - W) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      rw [hsum, <- mulM_add_right R1' D1 _]
      change subM (mulM (mulM R2 (trM C12)) (mulM R1' (schurSlow D1 C12 R2))) (mulM R2 (trM C12)) = _
      rw [hRD1', mulM_id_right, subM_self]
    have l22 :
        addM (mulM (mulM R2 (mulM (trM C12) R1')) C12)
             (mulM (subM R2 (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2))))) D2)
        = idM n2 := by
      rw [mulM_sub_left, hRD2]
      have eqc : mulM (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2)))) D2
               = mulM (mulM R2 (mulM (trM C12) R1')) C12 := by
        have ea : mulM (mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 R2)))) D2
                = mulM R2 (mulM (trM C12) (mulM R1' (mulM C12 (mulM R2 D2)))) := by
          simp only [mulM_assoc]
        rw [ea, hRD2, mulM_id_right]
        simp only [mulM_assoc]
      rw [eqc]
      funext i j; dsimp only [addM, subM, idM]
      let U := mulM (mulM R2 (mulM (trM C12) R1')) C12 i j
      let Iij : QRat := if i = j then 1 else 0
      change U + (Iij - U) = Iij
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : (U + (Iij - U)) - Iij = (U - U) + (Iij - Iij) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [l11, l12, l21, l22]
  . unfold schurSlow propagatedSourceRows
    rw [addM_assoc A, quad_split_joint B1 B2 B1 B2 C12 R2 R1' hR2_skew]
  . unfold propagatedSourceRows
    rw [addM_assoc Jx, quad_split_joint J1 J2 B1 B2 C12 R2 R1' hR2_skew]
  . unfold collisionMatrix propagatedSourceRows
    exact quad_split_joint J1 J2 J1 J2 C12 R2 R1' hR2_skew
  . intro hF2_ne hF1_eq
    have hcomb : addM (collisionMatrix J2 R2) (collisionMatrix (propagatedSourceRows J1 J2 R2 C12) R1')
               = addM (zeroM p p) (collisionMatrix (propagatedSourceRows J1 J2 R2 C12) R1') := by
      rw [zero_addM]
      refine Eq.trans ?_ hF1_eq.symm
      unfold collisionMatrix propagatedSourceRows
      exact quad_split_joint J1 J2 J1 J2 C12 R2 R1' hR2_skew
    apply hF2_ne
    funext i j
    have hij := congrArg (fun M => M i j) hcomb
    dsimp only [addM, zeroM] at hij
    have hc := congrArg (fun t => t + (-(collisionMatrix (propagatedSourceRows J1 J2 R2 C12) R1' i j))) hij
    dsimp only at hc
    rw [qadd_assoc, qadd_neg_cancel, qadd_zero, qzero_add, qadd_neg_cancel] at hc
    exact hc

/-- Exact `2 x 2` two-stress seagull, Pfaffian ring term, moving-source contact slope, and
    undivided singular-chart polynomial continuation fixture
    (companion `PR #268` at `fe2a0293`, `verify_native_majorana_collision.py` lines 101-119
    and `NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md` lines 66-69, 99-108):
    for `d(h, k) = 7 + 2*h + 3*k + 5*h*k` and `D(h, k) = d(h, k) * [[0, 1], [-1, 0]]`,
    `(1/2) tr(R_0 * D_hk - R_0 * D_k * R_0 * D_h) = 29/49`, `J_f(h) = [1 + 4*h, 0]`,
    `K_f = [0, 1]` give `f'(0) = -26/49` (shifted to `-4/7` if `dD` is omitted), while the
    undivided product `Pf(D(h, 0)) * f(h) = -1 - 4*h` extends smoothly across `h = -7/2`. -/
theorem undivided_singular_fixture :
    let f0 : Fin 2 := Fin.mk 0 (by decide)
    let f1 : Fin 2 := Fin.mk 1 (by decide)
    let J2 : QMat 2 2 := fun i j =>
      if i = f0 /\ j = f1 then 1 else if i = f1 /\ j = f0 then -1 else 0
    let R0 := smulM (mkQ (-1) 7 (by decide)) J2
    let Dh := smulM 2 J2
    let Dk := smulM 3 J2
    let Dhk := smulM 5 J2
    let logPfMixed :=
      mkQ 1 2 (by decide)
        * traceM (subM (mulM R0 Dhk) (mulM R0 (mulM Dk (mulM R0 Dh))))
    let Jf0 : QMat 1 2 := fun _ j => if j = f0 then 1 else 0
    let dJf : QMat 1 2 := fun _ j => if j = f0 then 4 else 0
    let Kf : QMat 1 2 := fun _ j => if j = f1 then 1 else 0
    let df_true :=
      scalarOf1
        (subM (mulM dJf (mulM R0 (trM Kf)))
              (mulM Jf0 (mulM R0 (mulM Dh (mulM R0 (trM Kf))))))
    let df_omit := scalarOf1 (mulM dJf (mulM R0 (trM Kf)))
    let polyUndivided := fun h : QRat => -(1 : QRat) - 4 * h
    logPfMixed = mkQ 29 49 (by decide)
    /\ df_true = mkQ (-26) 49 (by decide)
    /\ df_omit = mkQ (-4) 7 (by decide)
    /\ Ne df_true df_omit
    /\ (forall h : QRat, forall hne : Ne ((7 : QRat) + 2 * h) 0,
        let pfDh := (7 : QRat) + 2 * h
        let Rh := smulM (-(qinv pfDh hne)) J2
        let Jfh : QMat 1 2 := fun _ j => if j = f0 then 1 + 4 * h else 0
        let fh := scalarOf1 (mulM Jfh (mulM Rh (trM Kf)))
        fh = qdiv (-(1 + 4 * h)) pfDh hne
        /\ pfDh * fh = polyUndivided h)
    /\ ((7 : QRat) + 2 * mkQ (-7) 2 (by decide) = 0
        /\ polyUndivided (mkQ (-7) 2 (by decide)) = 13) := by
  dsimp only
  let f0 : Fin 2 := Fin.mk 0 (by decide)
  let f1 : Fin 2 := Fin.mk 1 (by decide)
  let J2 : QMat 2 2 := fun i j =>
    if i = f0 /\ j = f1 then 1 else if i = f1 /\ j = f0 then -1 else 0
  refine And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_ ?_))))
  . dsimp only [traceM, sumFin, subM, mulM, smulM, J2, f0, f1]
    qnum
  . dsimp only [scalarOf1, subM, mulM, sumFin, smulM, trM, J2, f0, f1, idx0]
    qnum
  . dsimp only [scalarOf1, mulM, sumFin, smulM, trM, J2, f0, f1, idx0]
    qnum
  . dsimp only [scalarOf1, subM, mulM, sumFin, smulM, trM, J2, f0, f1, idx0]
    qnum
  . intro h hne
    let pfDh := (7 : QRat) + 2 * h
    have hfh :
        scalarOf1
          (mulM (fun _ j => if j = f0 then 1 + 4 * h else 0)
            (mulM (smulM (-(qinv pfDh hne)) J2)
              (trM (fun _ j => if j = f1 then 1 else 0))))
        = qdiv (-(1 + 4 * h)) pfDh hne := by
      dsimp only [scalarOf1, mulM, sumFin, smulM, trM, J2, f0, f1, idx0]
      simp only [Fin.mk.injEq, Nat.reduceAdd]
      have hn01 : Ne (0 : Nat) 1 := by decide
      have hn10 : Ne (1 : Nat) 0 := by decide
      simp only [hn01, hn10, and_self, and_false, false_and, ite_true, ite_false]
      unfold qdiv
      qring
      simp only [qneg_zero, qzero_add]
    refine And.intro hfh ?_
    rw [hfh, qmul_qdiv_cancel]
    rw [qneg_add, <- qsub_eq_add_neg]
  . exact And.intro (by qnum) (by qnum)

/-! ## Section 5: Coupled Source-Radius RG Contraction, Extensive Cancellation, & Inhomogeneous Conditional-Gauge Variance -/

def sumRangeQ (f : Nat -> QRat) : Nat -> QRat
  | 0 => 0
  | k + 1 => sumRangeQ f k + f k

def prodRangeQ (f : Nat -> QRat) : Nat -> QRat
  | 0 => 1
  | k + 1 => prodRangeQ f k * f k

def sumFromLenQ (f : Nat -> QRat) (start : Nat) : Nat -> QRat
  | 0 => 0
  | l + 1 => sumFromLenQ f start l + f (start + l)

def natToQ : Nat -> QRat
  | 0 => 0
  | n + 1 => natToQ n + 1

private theorem natToQ_nonneg : forall n : Nat, 0 <= natToQ n
  | 0 => qle_refl 0
  | n + 1 => qadd_le_add (natToQ_nonneg n) (by qnum : (0 : QRat) <= 1)

private theorem natToQ_succ_pos (n : Nat) : 0 < natToQ (n + 1) :=
  qadd_lt_add_of_le_of_lt (natToQ_nonneg n) (by qnum : (0 : QRat) < 1)

private theorem natToQ_mono_add (a : Nat) : forall b : Nat, natToQ a <= natToQ (a + b)
  | 0 => by simp only [Nat.add_zero]; exact qle_refl _
  | b + 1 => by
    have he : a + (b + 1) = (a + b) + 1 := Nat.add_assoc a b 1
    rw [he]
    dsimp only [natToQ]
    have h1 : natToQ (a + b) + 0 <= natToQ (a + b) + 1 :=
      qadd_le_add (qle_refl _) (by qnum : (0 : QRat) <= 1)
    rw [qadd_zero] at h1
    exact qle_trans (natToQ_mono_add a b) h1

private theorem powQ_pos {x : QRat} (hx : 0 < x) : forall k : Nat, 0 < powQ x k
  | 0 => by dsimp only [powQ]; qnum
  | k + 1 => by dsimp only [powQ]; exact qmul_pos hx (powQ_pos hx k)

private theorem powQ_nonneg {x : QRat} (hx : 0 <= x) : forall k : Nat, 0 <= powQ x k
  | 0 => by dsimp only [powQ]; qnum
  | k + 1 => by dsimp only [powQ]; exact qmul_nonneg hx (powQ_nonneg hx k)

private theorem qinv_eq_of_mul_eq_one {a b : QRat} (ha : Ne a 0) (h : a * b = 1) :
    qinv a ha = b := by
  have hm := congrArg (fun z => qinv a ha * z) h
  dsimp only at hm
  rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul, qmul_one] at hm
  exact hm.symm

private theorem qtwo_mul (x : QRat) : 2 * x = x + x := by
  have e : (2 : QRat) = 1 + 1 := by qnum
  rw [e, qadd_mul, qone_mul]

private theorem qsq_sub (a b : QRat) :
    (a - b) * (a - b) = (a * a - 2 * (a * b)) + b * b := by
  rw [qsub_mul, qmul_sub, qmul_sub, qtwo_mul, qmul_comm b a]
  apply (qsub_eq_zero_iff _ _).mp
  let AA := a * a
  let AB := a * b
  let BB := b * b
  change ((AA - AB) - (AB - BB)) - ((AA - (AB + AB)) + BB) = 0
  have e : ((AA - AB) - (AB - BB)) - ((AA - (AB + AB)) + BB)
         = (AA - AA) + (AB - AB) + (AB - AB) + (BB - BB) := by qring
  rw [e]; simp only [qsub_self, qadd_zero]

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
    have h2 : 2 * (x - y) <= 0 := by
      rw [qtwo_mul]; exact hsum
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

private theorem absQ_nonneg_local (x : QRat) : 0 <= absQ x := by
  unfold absQ
  by_cases hx : 0 <= x
  . rw [if_pos hx]; exact hx
  . rw [if_neg hx]
    rcases qle_total_local x 0 with hx0 | h0x
    . exact qneg_nonneg_of_nonpos hx0
    . exact False.elim (hx h0x)

private theorem absQ_of_nonneg_local {x : QRat} (hx : 0 <= x) : absQ x = x := by
  unfold absQ; rw [if_pos hx]

private theorem absQ_triangle_local (x y : QRat) : absQ (x + y) <= absQ x + absQ y := by
  rw [absQ_le_iff]
  have hx := absQ_le_iff.mp (qle_refl (absQ x))
  have hy := absQ_le_iff.mp (qle_refl (absQ y))
  refine And.intro ?_ (qadd_le_add hx.2 hy.2)
  rw [qneg_add]
  exact qadd_le_add hx.1 hy.1

private theorem absQ_mul_local (x y : QRat) : absQ (x * y) = absQ x * absQ y := by
  apply qle_antisymm
  . rw [absQ_le_iff]
    have hx := absQ_le_iff.mp (qle_refl (absQ x))
    have hy := absQ_le_iff.mp (qle_refl (absQ y))
    have hay : 0 <= absQ y := absQ_nonneg_local y
    by_cases hxp : 0 <= x
    . refine And.intro ?_ ?_
      . have m1 := qmul_le_mul_of_nonneg_left hy.1 hxp
        have m2 := qmul_le_mul_of_nonneg_right hx.2 hay
        rw [qmul_neg] at m1
        have nm2 : -(absQ x * absQ y) <= -(x * absQ y) := by
          rw [<- qsub_nonneg_iff]
          have e : -(x * absQ y) - -(absQ x * absQ y) = absQ x * absQ y - x * absQ y := by qring
          rw [e, qsub_nonneg_iff]
          exact m2
        exact qle_trans nm2 m1
      . exact qle_trans (qmul_le_mul_of_nonneg_left hy.2 hxp)
                        (qmul_le_mul_of_nonneg_right hx.2 hay)
    . rcases qle_total_local x 0 with hxn | hxp'
      . have hnxp : 0 <= -x := qneg_nonneg_of_nonpos hxn
        have hnx_le : -x <= absQ x := by
          rw [<- qsub_nonneg_iff]
          have e : absQ x - (-x) = x - (-(absQ x)) := by qring
          rw [e, qsub_nonneg_iff]; exact hx.1
        refine And.intro ?_ ?_
        . have m1 := qmul_le_mul_of_nonneg_left hy.2 hnxp
          have m2 := qmul_le_mul_of_nonneg_right hnx_le hay
          have m3 := qle_trans m1 m2
          rw [qneg_mul] at m3
          rw [<- qsub_nonneg_iff]
          have e : x * y - -(absQ x * absQ y) = absQ x * absQ y - -(x * y) := by qring
          rw [e, qsub_nonneg_iff]; exact m3
        . have hny_le : -y <= absQ y := by
            rw [<- qsub_nonneg_iff]
            have e : absQ y - (-y) = y - (-(absQ y)) := by qring
            rw [e, qsub_nonneg_iff]; exact hy.1
          have m1' := qmul_le_mul_of_nonneg_left hny_le hnxp
          have m2 := qmul_le_mul_of_nonneg_right hnx_le hay
          rw [qneg_mul, qmul_neg, qneg_neg] at m1'
          exact qle_trans m1' m2
      . exact False.elim (hxp hxp')
  . by_cases hxy : 0 <= x * y
    . rw [absQ_of_nonneg_local hxy]
      by_cases hx : 0 <= x
      . by_cases hy : 0 <= y
        . rw [absQ_of_nonneg_local hx, absQ_of_nonneg_local hy]; exact qle_refl _
        . rcases qle_total_local y 0 with hyn | hyp
          . by_cases hx0 : x = 0
            . subst hx0; rw [absQ_of_nonneg_local (qle_refl 0), qzero_mul, qzero_mul]; exact qle_refl 0
            . have hxp : 0 < x := And.intro hx (fun h => hx0 h.symm)
              have hm := qmul_nonneg (qle_of_lt hxp) (qneg_nonneg_of_nonpos hyn)
              rw [qmul_neg] at hm
              have hxy_np : x * y <= 0 := by
                have hm2 := qadd_le_add_right hm (x * y)
                rw [qzero_add, qneg_add_cancel] at hm2
                exact hm2
              have hxy0 : x * y = 0 := qle_antisymm hxy_np hxy
              by_cases hyz : y = 0
              . subst hyz; exact False.elim (hy (qle_refl 0))
              . exact False.elim ((qmul_ne_zero hx0 hyz) hxy0)
          . exact False.elim (hy hyp)
      . rcases qle_total_local x 0 with hxn | hxp
        . by_cases hy : 0 <= y
          . by_cases hy0 : y = 0
            . subst hy0; rw [absQ_of_nonneg_local (qle_refl 0), qmul_zero, qmul_zero]; exact qle_refl 0
            . have hm := qmul_nonneg (qneg_nonneg_of_nonpos hxn) hy
              rw [qneg_mul] at hm
              have hxy_np : x * y <= 0 := by
                have hm2 := qadd_le_add_right hm (x * y)
                rw [qzero_add, qneg_add_cancel] at hm2
                exact hm2
              have hxy0 : x * y = 0 := qle_antisymm hxy_np hxy
              by_cases hxz : x = 0
              . subst hxz; exact False.elim (hx (qle_refl 0))
              . exact False.elim ((qmul_ne_zero hxz hy0) hxy0)
          . have h1 : absQ x = -x := by unfold absQ; rw [if_neg hx]
            have h2 : absQ y = -y := by unfold absQ; rw [if_neg hy]
            rw [h1, h2, qneg_mul, qmul_neg, qneg_neg]; exact qle_refl _
        . exact False.elim (hx hxp)
    . have habs : absQ (x * y) = -(x * y) := by unfold absQ; rw [if_neg hxy]
      rw [habs]
      by_cases hx : 0 <= x
      . by_cases hy : 0 <= y
        . exact False.elim (hxy (qmul_nonneg hx hy))
        . have h1 : absQ x = x := absQ_of_nonneg_local hx
          have h2 : absQ y = -y := by unfold absQ; rw [if_neg hy]
          rw [h1, h2, qmul_neg]; exact qle_refl _
      . by_cases hy : 0 <= y
        . have h1 : absQ x = -x := by unfold absQ; rw [if_neg hx]
          have h2 : absQ y = y := absQ_of_nonneg_local hy
          rw [h1, h2, qneg_mul]; exact qle_refl _
        . rcases qle_total_local x 0 with hxn | hxp
          . rcases qle_total_local y 0 with hyn | hyp
            . have hp := qmul_nonneg (qneg_nonneg_of_nonpos hxn) (qneg_nonneg_of_nonpos hyn)
              rw [qneg_mul, qmul_neg, qneg_neg] at hp
              exact False.elim (hxy hp)
            . exact False.elim (hy hyp)
          . exact False.elim (hx hxp)

/-- Exact rational contraction sandwich for step log-loss `0 < delta < 2`
    (`cliff40-11` / `#145`, `cliff40-19` / `#153` Proposition 3):
    comparing linear `(1 - delta)`, Pade-(1,1) `(2 - delta)/(2 + delta)`, and
    reciprocal-linear `1/(1 + delta)` bounds on `e^(-delta)`. -/
theorem rational_exp_contraction_sandwich (delta : QRat)
    (hpos : 0 < delta) (hlt2 : delta < 2) :
    let h1_pos : 0 < 1 + delta :=
      qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) (qle_of_lt hpos)
    let h2_pos : 0 < 2 + delta :=
      qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 2) (qle_of_lt hpos)
    let hprod_pos : 0 < (1 + delta) * (2 + delta) := qmul_pos h1_pos h2_pos
    let rho_lin := 1 - delta
    let rho_pade := qdiv (2 - delta) (2 + delta) (qne_of_gt h2_pos)
    let rho_inv := qdiv 1 (1 + delta) (qne_of_gt h1_pos)
    rho_pade - rho_lin = qdiv (delta * delta) (2 + delta) (qne_of_gt h2_pos)
    /\ rho_inv - rho_pade = qdiv (delta * delta) ((1 + delta) * (2 + delta)) (qne_of_gt hprod_pos)
    /\ 1 - rho_inv = qdiv delta (1 + delta) (qne_of_gt h1_pos)
    /\ 0 < rho_pade
    /\ rho_lin < rho_pade
    /\ rho_pade < rho_inv
    /\ rho_inv < 1 := by
  dsimp only
  have h1_pos : 0 < 1 + delta :=
    qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) (qle_of_lt hpos)
  have h2_pos : 0 < 2 + delta :=
    qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 2) (qle_of_lt hpos)
  have hprod_pos : 0 < (1 + delta) * (2 + delta) := qmul_pos h1_pos h2_pos
  have hsq_pos : 0 < delta * delta := qmul_pos hpos hpos
  have hd1 : qdiv (2 - delta) (2 + delta) (qne_of_gt h2_pos) - (1 - delta)
           = qdiv (delta * delta) (2 + delta) (qne_of_gt h2_pos) := by
    rw [eq_qdiv_iff _ _ _ (qne_of_gt h2_pos), qsub_mul, qdiv_mul_cancel]
    have hexp : (1 - delta) * (2 + delta) = (2 - delta) - delta * delta := by
      rw [qsub_mul, qone_mul, qmul_add, qmul_comm delta 2, qtwo_mul]
      let DD := delta * delta
      apply (qsub_eq_zero_iff _ _).mp
      have e : ((2 + delta) - ((delta + delta) + DD)) - ((2 - delta) - DD)
             = (2 - 2) + (delta - delta) + (delta - delta) + (DD - DD) := by qring
      rw [e]; simp only [qsub_self, qadd_zero]
    rw [hexp]
    apply (qsub_eq_zero_iff _ _).mp
    let A := 2 - delta
    let DD := delta * delta
    change (A - (A - DD)) - DD = 0
    have e : (A - (A - DD)) - DD = (A - A) + (DD - DD) := by qring
    rw [e]; simp only [qsub_self, qadd_zero]
  have hd2 : qdiv 1 (1 + delta) (qne_of_gt h1_pos)
             - qdiv (2 - delta) (2 + delta) (qne_of_gt h2_pos)
           = qdiv (delta * delta) ((1 + delta) * (2 + delta)) (qne_of_gt hprod_pos) := by
    rw [eq_qdiv_iff _ _ _ (qne_of_gt hprod_pos), qsub_mul]
    have c1 : qdiv 1 (1 + delta) (qne_of_gt h1_pos) * ((1 + delta) * (2 + delta))
            = 2 + delta := by
      rw [<- qmul_assoc, qdiv_mul_cancel, qone_mul]
    have c2 : qdiv (2 - delta) (2 + delta) (qne_of_gt h2_pos) * ((1 + delta) * (2 + delta))
            = (2 + delta) - delta * delta := by
      have e : qdiv (2 - delta) (2 + delta) (qne_of_gt h2_pos) * ((1 + delta) * (2 + delta))
             = (qdiv (2 - delta) (2 + delta) (qne_of_gt h2_pos) * (2 + delta)) * (1 + delta) := by
        qring
      rw [e, qdiv_mul_cancel, qsub_mul, qmul_add, qmul_one, qmul_add, qmul_one, qtwo_mul]
      let DD := delta * delta
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((2 + (delta + delta)) - (delta + DD)) - ((2 + delta) - DD)
               = (2 - 2) + (delta - delta) + (delta - delta) + (DD - DD) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [c1, c2]
    let A := 2 + delta
    let DD := delta * delta
    apply (qsub_eq_zero_iff _ _).mp
    change (A - (A - DD)) - DD = 0
    have e : (A - (A - DD)) - DD = (A - A) + (DD - DD) := by qring
    rw [e]; simp only [qsub_self, qadd_zero]
  have hd3 : 1 - qdiv 1 (1 + delta) (qne_of_gt h1_pos)
           = qdiv delta (1 + delta) (qne_of_gt h1_pos) := by
    rw [eq_qdiv_iff _ _ _ (qne_of_gt h1_pos), qsub_mul, qone_mul, qdiv_mul_cancel]
    apply (qsub_eq_zero_iff _ _).mp
    have e : ((1 + delta) - 1) - delta = (1 - 1) + (delta - delta) := by qring
    rw [e]; simp only [qsub_self, qadd_zero]
  have hpade_pos : 0 < qdiv (2 - delta) (2 + delta) (qne_of_gt h2_pos) :=
    qdiv_pos ((qsub_pos_iff 2 delta).mpr hlt2) h2_pos
  have hlt_lp : 1 - delta < qdiv (2 - delta) (2 + delta) (qne_of_gt h2_pos) := by
    rw [<- qsub_pos_iff, hd1]
    exact qdiv_pos hsq_pos h2_pos
  have hlt_pi : qdiv (2 - delta) (2 + delta) (qne_of_gt h2_pos)
              < qdiv 1 (1 + delta) (qne_of_gt h1_pos) := by
    rw [<- qsub_pos_iff, hd2]
    exact qdiv_pos hsq_pos hprod_pos
  have hlt_i1 : qdiv 1 (1 + delta) (qne_of_gt h1_pos) < 1 := by
    rw [<- qsub_pos_iff, hd3]
    exact qdiv_pos hpos h1_pos
  exact And.intro hd1 (And.intro hd2 (And.intro hd3
    (And.intro hpade_pos (And.intro hlt_lp (And.intro hlt_pi hlt_i1)))))

private theorem sumRangeQ_nonneg (delta : Nat -> QRat) :
    forall N : Nat, (forall k : Nat, k < N -> 0 <= delta k) -> 0 <= sumRangeQ delta N
  | 0, _ => qle_refl 0
  | N + 1, hall => by
    dsimp only [sumRangeQ]
    exact qadd_le_add
      (sumRangeQ_nonneg delta N (fun k hk => hall k (Nat.lt_succ_of_lt hk)))
      (hall N (Nat.lt_succ_self N))

/-- Coupled multiscale source-radius RG contraction and terminal positivity
    (`cliff40-11` / `#145`, `cliff40-19` / `#153` Theorem 2A & Proposition 3):
    for any depth `N : Nat`, step log-losses `0 <= delta k <= 1`, UV source radius
    `0 < r N`, and backward trajectory `r_N -> ... -> r_0` obeying
    `(1 - delta k) * r (k + 1) <= r k <= r (k + 1) / (1 + delta k)`, proves the
    two-sided Weierstrass-Bernoulli envelope
    `(1 - sum_{k < N} delta_k) * r_N <= r_0 <= r_N / (1 + sum_{k < N} delta_k)`
    with `0 < r_0` whenever `sum_{k < N} delta_k < 1` and strict contraction `r_0 < r_N`
    whenever `sum_{k < N} delta_k > 0`, plus coupled `(C_src * r_k)^2 <= (1/2) * g_k`
    transport across RG steps. -/
theorem coupled_source_radius_rg_contraction
    (N : Nat) (delta r : Nat -> QRat)
    (hdelta_nn : forall k : Nat, k < N -> 0 <= delta k)
    (hdelta_le1 : forall k : Nat, k < N -> delta k <= 1)
    (hrN_pos : 0 < r N)
    (hstep_lo : forall k : Nat, k < N -> (1 - delta k) * r (k + 1) <= r k)
    (hstep_hi : forall (k : Nat) (hk : k < N),
      let hd_pos : 0 < 1 + delta k :=
        qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) (hdelta_nn k hk)
      r k <= qdiv (r (k + 1)) (1 + delta k) (qne_of_gt hd_pos)) :
    let Delta_tot := sumRangeQ delta N
    let hD_pos : 0 < 1 + Delta_tot :=
      qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) (sumRangeQ_nonneg delta N hdelta_nn)
    (1 - Delta_tot) * r N <= r 0
    /\ r 0 <= qdiv (r N) (1 + Delta_tot) (qne_of_gt hD_pos)
    /\ (Delta_tot < 1 -> 0 < r 0)
    /\ (0 < Delta_tot -> r 0 < r N)
    /\ (forall C_src r_in r_out rho g_in g_out : QRat,
          0 <= C_src -> 0 <= r_out -> 0 <= rho -> 0 <= g_in ->
          r_out <= rho * r_in ->
          (C_src * r_in) * (C_src * r_in) <= mkQ 1 2 (by decide) * g_in ->
          (rho * rho) * g_in <= g_out ->
          (C_src * r_out) * (C_src * r_out) <= mkQ 1 2 (by decide) * g_out) := by
  dsimp only
  have hr_nn : forall k : Nat, k <= N -> 0 <= r k := by
    intro k hk
    have hpos_down : forall j : Nat, j <= N -> 0 <= r (N - j) := by
      intro j hj
      induction j with
      | zero =>
        simp only [Nat.sub_zero]
        exact qle_of_lt hrN_pos
      | succ j ihj =>
        have hj_lt : j < N := Nat.lt_of_succ_le hj
        have hprev : 0 <= r (N - j) := ihj (Nat.le_of_lt hj_lt)
        have heq_idx : N - j = (N - (j + 1)) + 1 := by omega
        have hk_lt : N - (j + 1) < N := by omega
        have hlo := hstep_lo (N - (j + 1)) hk_lt
        rw [<- heq_idx] at hlo
        have h1d : 0 <= 1 - delta (N - (j + 1)) :=
          (qsub_nonneg_iff 1 _).mpr (hdelta_le1 _ hk_lt)
        exact qle_trans (qmul_nonneg h1d hprev) hlo
    have hh := hpos_down (N - k) (Nat.sub_le N k)
    have heq : N - (N - k) = k := by omega
    rw [heq] at hh
    exact hh
  have hrec : forall (m : Nat) (hm_le : m <= N),
      let Dm := sumRangeQ delta m
      let hDm_pos : 0 < 1 + Dm :=
        qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1)
          (sumRangeQ_nonneg delta m (fun k hk => hdelta_nn k (Nat.lt_of_lt_of_le hk hm_le)))
      0 <= r m
      /\ (1 - Dm) * r m <= r 0
      /\ r 0 <= qdiv (r m) (1 + Dm) (qne_of_gt hDm_pos) := by
    intro m hm_le
    induction m with
    | zero =>
      dsimp only [sumRangeQ]
      refine And.intro (hr_nn 0 (Nat.zero_le N)) (And.intro ?_ ?_)
      . have e : (1 - (0 : QRat)) * r 0 = r 0 := by
          rw [qsub_eq_add_neg, qneg_zero, qadd_zero, qone_mul]
        rw [e]; exact qle_refl _
      . have h10 : 0 < (1 : QRat) + 0 :=
          qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) (qle_refl 0)
        rw [le_qdiv_iff h10, qadd_zero, qmul_one]
        exact qle_refl _
    | succ m ihm =>
      have hm_lt : m < N := hm_le
      have ih := ihm (Nat.le_of_lt hm_lt)
      dsimp only at ih
      let Dm := sumRangeQ delta m
      have hDm_nn : 0 <= Dm :=
        sumRangeQ_nonneg delta m (fun k hk => hdelta_nn k (Nat.lt_trans hk hm_lt))
      have hdm_nn : 0 <= delta m := hdelta_nn m hm_lt
      have hrm1_nn : 0 <= r (m + 1) := hr_nn (m + 1) hm_le
      refine And.intro hrm1_nn (And.intro ?_ ?_)
      . have hlo_m := hstep_lo m hm_lt
        by_cases h1Dm : 0 <= 1 - Dm
        . have hm1 := qmul_le_mul_of_nonneg_left hlo_m h1Dm
          have hstep1 : (1 - Dm) * ((1 - delta m) * r (m + 1)) <= r 0 :=
            qle_trans hm1 ih.2.1
          have hbern : 1 - (Dm + delta m) <= (1 - Dm) * (1 - delta m) := by
            rw [<- qsub_nonneg_iff]
            have e : (1 - Dm) * (1 - delta m) - (1 - (Dm + delta m)) = Dm * delta m := by
              apply (qsub_eq_zero_iff _ _).mp
              have eq0 : ((1 - Dm) * (1 - delta m) - (1 - (Dm + delta m))) - Dm * delta m
                       = (1 - 1) + (Dm - Dm) + (delta m - delta m) + (Dm * delta m - Dm * delta m) := by
                qring
              rw [eq0]; simp only [qsub_self, qadd_zero]
            rw [e]
            exact qmul_nonneg hDm_nn hdm_nn
          have hm2 := qmul_le_mul_of_nonneg_right hbern hrm1_nn
          rw [qmul_assoc] at hm2
          exact qle_trans hm2 hstep1
        . rcases qle_total_local (1 - Dm) 0 with hneg1 | hpos1
          . have hneg2 : 1 - (Dm + delta m) <= 0 := by
              have hle : 1 - (Dm + delta m) <= 1 - Dm := by
                rw [<- qsub_nonneg_iff]
                have e : (1 - Dm) - (1 - (Dm + delta m)) = delta m := by
                  apply (qsub_eq_zero_iff _ _).mp
                  have eq0 : ((1 - Dm) - (1 - (Dm + delta m))) - delta m
                           = (1 - 1) + (Dm - Dm) + (delta m - delta m) := by qring
                  rw [eq0]; simp only [qsub_self, qadd_zero]
                rw [e]; exact hdm_nn
              exact qle_trans hle hneg1
            have hnp : (1 - (Dm + delta m)) * r (m + 1) <= 0 := by
              rw [<- qsub_nonneg_iff 0 _]
              have e : 0 - (1 - (Dm + delta m)) * r (m + 1)
                     = (0 - (1 - (Dm + delta m))) * r (m + 1) := by qring
              rw [e]
              exact qmul_nonneg ((qsub_nonneg_iff 0 _).mpr hneg2) hrm1_nn
            exact qle_trans hnp (hr_nn 0 (Nat.zero_le N))
          . exact False.elim (h1Dm hpos1)
      . have hDm_pos : 0 < 1 + Dm :=
          qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) hDm_nn
        have hdm_pos : 0 < 1 + delta m :=
          qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) hdm_nn
        have hDms_pos : 0 < 1 + (Dm + delta m) :=
          qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) (qadd_le_add hDm_nn hdm_nn)
        have hhi_m : r m <= qdiv (r (m + 1)) (1 + delta m) (qne_of_gt hdm_pos) :=
          hstep_hi m hm_lt
        have hm1 : qdiv (r m) (1 + Dm) (qne_of_gt hDm_pos)
                 <= qdiv (qdiv (r (m + 1)) (1 + delta m) (qne_of_gt hdm_pos))
                         (1 + Dm) (qne_of_gt hDm_pos) := by
          unfold qdiv
          exact qmul_le_mul_of_nonneg_right hhi_m (qle_of_lt (qinv_pos hDm_pos))
        have hr0_step : r 0 <= qdiv (qdiv (r (m + 1)) (1 + delta m) (qne_of_gt hdm_pos))
                                    (1 + Dm) (qne_of_gt hDm_pos) :=
          qle_trans ih.2.2 hm1
        apply qle_trans hr0_step
        rw [qdiv_le_iff hDm_pos, qdiv_le_iff hdm_pos]
        have hprod_ge : 1 + (Dm + delta m) <= (1 + Dm) * (1 + delta m) := by
          rw [<- qsub_nonneg_iff]
          have e : (1 + Dm) * (1 + delta m) - (1 + (Dm + delta m)) = Dm * delta m := by
            apply (qsub_eq_zero_iff _ _).mp
            have eq0 : ((1 + Dm) * (1 + delta m) - (1 + (Dm + delta m))) - Dm * delta m
                     = (1 - 1) + (Dm - Dm) + (delta m - delta m) + (Dm * delta m - Dm * delta m) := by
              qring
            rw [eq0]; simp only [qsub_self, qadd_zero]
          rw [e]; exact qmul_nonneg hDm_nn hdm_nn
        have hq_nn : 0 <= qdiv (r (m + 1)) (1 + (Dm + delta m)) (qne_of_gt hDms_pos) :=
          qdiv_nonneg hrm1_nn hDms_pos
        have hm2 := qmul_le_mul_of_nonneg_left hprod_ge hq_nn
        rw [qdiv_mul_cancel] at hm2
        dsimp only [sumRangeQ]
        rw [qmul_assoc]
        exact hm2
  have hmain := hrec N (Nat.le_refl N)
  dsimp only at hmain
  let Delta_tot := sumRangeQ delta N
  have hD_pos : 0 < 1 + Delta_tot :=
    qadd_lt_add_of_lt_of_le (by qnum : (0 : QRat) < 1) (sumRangeQ_nonneg delta N hdelta_nn)
  refine And.intro hmain.2.1 (And.intro hmain.2.2 (And.intro ?_ (And.intro ?_ ?_)))
  . intro hlt1
    have hpos : 0 < (1 - Delta_tot) * r N :=
      qmul_pos ((qsub_pos_iff 1 Delta_tot).mpr hlt1) hrN_pos
    exact qlt_of_lt_of_le hpos hmain.2.1
  . intro hD_gt0
    apply qlt_of_le_of_lt hmain.2.2
    rw [<- qsub_pos_iff]
    have hd : r N - qdiv (r N) (1 + Delta_tot) (qne_of_gt hD_pos)
            = qdiv (r N * Delta_tot) (1 + Delta_tot) (qne_of_gt hD_pos) := by
      rw [eq_qdiv_iff _ _ _ (qne_of_gt hD_pos), qsub_mul, qdiv_mul_cancel]
      apply (qsub_eq_zero_iff _ _).mp
      have e : (r N * (1 + Delta_tot) - r N) - r N * Delta_tot
             = (r N - r N) + (r N * Delta_tot - r N * Delta_tot) := by qring
      rw [e]; simp only [qsub_self, qadd_zero]
    rw [hd]
    exact qdiv_pos (qmul_pos hrN_pos hD_gt0) hD_pos
  . intro C_src r_in r_out rho g_in g_out hC hro hrho hgin hrout_le hsrc_in hg_step
    have hCr_nn : 0 <= C_src * r_out := qmul_nonneg hC hro
    have hCr_le : C_src * r_out <= rho * (C_src * r_in) := by
      have hm := qmul_le_mul_of_nonneg_left hrout_le hC
      have e : C_src * (rho * r_in) = rho * (C_src * r_in) := by qring
      rw [e] at hm; exact hm
    have hsq_le : (C_src * r_out) * (C_src * r_out)
                <= (rho * (C_src * r_in)) * (rho * (C_src * r_in)) := by
      have hrr_nn : 0 <= rho * (C_src * r_in) := qle_trans hCr_nn hCr_le
      exact qle_trans
        (qmul_le_mul_of_nonneg_right hCr_le hCr_nn)
        (qmul_le_mul_of_nonneg_left hCr_le hrr_nn)
    have heq_sq : (rho * (C_src * r_in)) * (rho * (C_src * r_in))
                = (rho * rho) * ((C_src * r_in) * (C_src * r_in)) := by qring
    rw [heq_sq] at hsq_le
    have hmid : (rho * rho) * ((C_src * r_in) * (C_src * r_in))
              <= (rho * rho) * (mkQ 1 2 (by decide) * g_in) :=
      qmul_le_mul_of_nonneg_left hsrc_in (qmul_nonneg hrho hrho)
    have hfin : (rho * rho) * (mkQ 1 2 (by decide) * g_in)
              <= mkQ 1 2 (by decide) * g_out := by
      have e : (rho * rho) * (mkQ 1 2 (by decide) * g_in)
             = mkQ 1 2 (by decide) * ((rho * rho) * g_in) := by qring
      rw [e]
      exact qmul_le_mul_of_nonneg_left hg_step (by qnum : (0 : QRat) <= mkQ 1 2 (by decide))
    exact qle_trans hsq_le (qle_trans hmid hfin)

private theorem prodRangeQ_ne_zero (s : Nat -> QRat) :
    forall N : Nat, (forall k : Nat, k < N -> Ne (s k) 0) -> Ne (prodRangeQ s N) 0
  | 0, _ => by dsimp only [prodRangeQ]; qnum
  | N + 1, hall =>
    qmul_ne_zero
      (prodRangeQ_ne_zero s N (fun k hk => hall k (Nat.lt_succ_of_lt hk)))
      (hall N (Nat.lt_succ_self N))

/-- Exact extensive scalar cancellation across arbitrary RG depth `N` over `QRat`
    and mismatched-prefactor exponential growth control (`cliff40-19` / `#153` Theorem 1 & `NC1`). -/
theorem extensive_scalar_ratio_invariance
    (N : Nat) (s : Nat -> QRat) (N_hat D_hat B : QRat)
    (hs_ne : forall k : Nat, k < N -> Ne (s k) 0)
    (hD_ne : Ne D_hat 0) :
    let Y_ext := prodRangeQ s N
    let hY_ne : Ne Y_ext 0 := prodRangeQ_ne_zero s N hs_ne
    let hYD_ne : Ne (Y_ext * D_hat) 0 := qmul_ne_zero hY_ne hD_ne
    qdiv (Y_ext * N_hat) (Y_ext * D_hat) hYD_ne = qdiv N_hat D_hat hD_ne
    /\ (absQ N_hat <= B * absQ D_hat
        <-> absQ (Y_ext * N_hat) <= B * absQ (Y_ext * D_hat))
    /\ (forall (l u : QRat) (hl : 0 < l), l < u -> forall V : Nat,
          powQ (qdiv u l (qne_of_gt hl)) V
            < powQ (qdiv u l (qne_of_gt hl)) (V + 1)) := by
  dsimp only
  let Y_ext := prodRangeQ s N
  have hY_ne : Ne Y_ext 0 := prodRangeQ_ne_zero s N hs_ne
  have hYD_ne : Ne (Y_ext * D_hat) 0 := qmul_ne_zero hY_ne hD_ne
  have hdiv_eq : qdiv (Y_ext * N_hat) (Y_ext * D_hat) hYD_ne = qdiv N_hat D_hat hD_ne := by
    rw [qdiv_eq_qdiv_iff]
    qring
  have habsY_pos : 0 < absQ Y_ext := by
    unfold absQ
    by_cases hY0 : 0 <= Y_ext
    . rw [if_pos hY0]; exact And.intro hY0 (fun h => hY_ne h.symm)
    . rw [if_neg hY0]
      rcases qle_total_local Y_ext 0 with hYn | hYp
      . exact qneg_pos_of_nonpos_ne hYn hY_ne
      . exact False.elim (hY0 hYp)
  have hiff : absQ N_hat <= B * absQ D_hat
            <-> absQ (Y_ext * N_hat) <= B * absQ (Y_ext * D_hat) := by
    rw [absQ_mul_local Y_ext N_hat, absQ_mul_local Y_ext D_hat]
    constructor
    . intro hle
      have hm := qmul_le_mul_of_nonneg_left hle (qle_of_lt habsY_pos)
      have e : absQ Y_ext * (B * absQ D_hat) = B * (absQ Y_ext * absQ D_hat) := by qring
      rw [e] at hm; exact hm
    . intro hle
      have e : B * (absQ Y_ext * absQ D_hat) = absQ Y_ext * (B * absQ D_hat) := by qring
      rw [e] at hle
      have hm := qmul_le_mul_of_nonneg_left hle (qle_of_lt (qinv_pos habsY_pos))
      rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul,
          <- qmul_assoc, qinv_qmul_cancel, qone_mul] at hm
      exact hm
  refine And.intro hdiv_eq (And.intro hiff ?_)
  intro l u hl hlu V
  let r := qdiv u l (qne_of_gt hl)
  have hr_gt1 : 1 < r := by
    dsimp only [r]
    rw [<- qsub_pos_iff]
    have hd : qdiv u l (qne_of_gt hl) - 1 = qdiv (u - l) l (qne_of_gt hl) := by
      rw [eq_qdiv_iff _ _ _ (qne_of_gt hl), qsub_mul, qdiv_mul_cancel, qone_mul]
    rw [hd]
    exact qdiv_pos ((qsub_pos_iff u l).mpr hlu) hl
  have hr_pos : 0 < r := qlt_of_lt_of_le (by qnum : (0 : QRat) < 1) (qle_of_lt hr_gt1)
  change powQ r V < r * powQ r V
  rw [<- qsub_pos_iff]
  have e : r * powQ r V - powQ r V = (r - 1) * powQ r V := by
    rw [qsub_mul, qone_mul]
  rw [e]
  exact qmul_pos ((qsub_pos_iff r 1).mpr hr_gt1) (powQ_pos hr_pos V)

/-- Conditional expectation and conditional variance over `S` discrete gauge states
    with weights `w : Fin S -> QRat` (`cliff40-19` Proposition 3). -/
def meanW {S : Nat} (w F : Fin S -> QRat) : QRat :=
  sumFin (fun a => w a * F a)

def varW {S : Nat} (w F : Fin S -> QRat) : QRat :=
  sumFin (fun a => w a * ((F a - meanW w F) * (F a - meanW w F)))

private theorem sumFin_nonneg {n : Nat} {g : Fin n -> QRat}
    (hg : forall i : Fin n, 0 <= g i) : 0 <= sumFin g := by
  induction n with
  | zero => dsimp only [sumFin]; exact qle_refl 0
  | succ n ih =>
    dsimp only [sumFin]
    exact qadd_le_add (hg (Fin.mk 0 (Nat.zero_lt_succ n)))
      (ih (fun i => hg (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2))))

private theorem sumFin_ge_at {n : Nat} {g : Fin n -> QRat}
    (hg : forall i : Fin n, 0 <= g i) (i0 : Fin n) : g i0 <= sumFin g := by
  induction n with
  | zero => exact Fin.elim0 i0
  | succ n ih =>
    cases i0 with
    | mk iv hip =>
      cases iv with
      | zero =>
        dsimp only [sumFin]
        have hhead : (Fin.mk 0 hip : Fin (n + 1)) = Fin.mk 0 (Nat.zero_lt_succ n) := rfl
        rw [hhead]
        have htail : 0 <= sumFin (fun i : Fin n => g (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2))) :=
          sumFin_nonneg (fun i => hg (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2)))
        have hm := qadd_le_add_right htail (g (Fin.mk 0 (Nat.zero_lt_succ n)))
        rw [qzero_add, qadd_comm] at hm
        exact hm
      | succ iv' =>
        dsimp only [sumFin]
        let i' : Fin n := Fin.mk iv' (Nat.lt_of_succ_lt_succ hip)
        have htail := ih (fun i => hg (Fin.mk (i.1 + 1) (Nat.succ_lt_succ i.2))) i'
        have h0 : 0 <= g (Fin.mk 0 (Nat.zero_lt_succ n)) := hg (Fin.mk 0 (Nat.zero_lt_succ n))
        have hm := qadd_le_add h0 htail
        rw [qzero_add] at hm
        exact hm

/-- Exact finite conditional variance decomposition, pairwise-difference formula,
    nonnegativity, and strict positivity whenever two positive-weight gauge states have
    distinct Schur/collision observables (`cliff40-10` / `cliff40-19` Proposition 3). -/
theorem conditional_variance_pairwise_nonneg {S : Nat}
    (w F : Fin S -> QRat) (hw_sum : sumFin w = 1) :
    varW w F = sumFin (fun a => w a * (F a * F a)) - meanW w F * meanW w F
    /\ 2 * varW w F
       = sumFin (fun a => sumFin (fun b => w a * (w b * ((F a - F b) * (F a - F b)))))
    /\ ((forall a : Fin S, 0 <= w a) -> 0 <= varW w F)
    /\ ((forall a : Fin S, 0 <= w a) ->
        forall a0 b0 : Fin S, 0 < w a0 -> 0 < w b0 -> Ne (F a0) (F b0) ->
        0 < varW w F) := by
  let mu := meanW w F
  have h1 : varW w F = sumFin (fun a => w a * (F a * F a)) - mu * mu := by
    unfold varW
    change sumFin (fun a => w a * ((F a - mu) * (F a - mu)))
         = sumFin (fun a => w a * (F a * F a)) - mu * mu
    have hexp :
        (fun a : Fin S => w a * ((F a - mu) * (F a - mu)))
        = (fun a : Fin S =>
            (w a * (F a * F a) - (w a * F a) * (2 * mu)) + w a * (mu * mu)) := by
      funext a
      rw [qsq_sub (F a) mu, qmul_add, qmul_sub]
      congr 1
      congr 1
      qring
    rw [hexp, sumFin_add, sumFin_sub, sumFin_smul_right, sumFin_smul_right, hw_sum, qone_mul]
    change (sumFin (fun a => w a * (F a * F a)) - mu * (2 * mu)) + mu * mu
         = sumFin (fun a => w a * (F a * F a)) - mu * mu
    rw [qtwo_mul mu, qmul_add mu mu mu]
    have hsub_id : forall s m : QRat, (s - (m + m)) + m = s - m := by
      intro s m
      apply (qsub_eq_zero_iff _ _).mp
      have e : ((s - (m + m)) + m) - (s - m) = (s - s) + (m - m) + (m - m) := by qring
      rw [e]; simp only [qsub_self, qadd_zero]
    exact hsub_id (sumFin (fun a => w a * (F a * F a))) (mu * mu)
  have h2 :
      2 * varW w F
      = sumFin (fun a => sumFin (fun b => w a * (w b * ((F a - F b) * (F a - F b))))) := by
    have Dinner : forall a : Fin S,
        sumFin (fun b => w a * (w b * ((F a - F b) * (F a - F b))))
        = (w a * (F a * F a) - (2 * (w a * F a)) * mu) + w a * sumFin (fun b => w b * (F b * F b)) := by
      intro a
      have hexp :
          (fun b : Fin S => w a * (w b * ((F a - F b) * (F a - F b))))
          = (fun b : Fin S =>
              (w b * (w a * (F a * F a)) - (2 * (w a * F a)) * (w b * F b))
              + w a * (w b * (F b * F b))) := by
        funext b
        rw [qsq_sub (F a) (F b), qmul_add, qmul_add, qmul_sub, qmul_sub]
        congr 1
        congr 1
        . qring
        . qring
      rw [hexp, sumFin_add, sumFin_sub, sumFin_smul_right, hw_sum, qone_mul,
          sumFin_smul_left, sumFin_smul_left]
      rfl
    rw [sumFin_congr Dinner, sumFin_add, sumFin_sub,
        sumFin_smul_right, sumFin_smul_right, hw_sum, qone_mul]
    have h2m : sumFin (fun a => 2 * (w a * F a)) = 2 * mu :=
      sumFin_smul_left 2 (fun a => w a * F a)
    rw [h2m, h1, qtwo_mul (sumFin (fun a => w a * (F a * F a)) - mu * mu),
        qtwo_mul mu, qadd_mul]
    have hsub_id2 : forall s m : QRat, (s - m) + (s - m) = (s - (m + m)) + s := by
      intro s m
      apply (qsub_eq_zero_iff _ _).mp
      have e : ((s - m) + (s - m)) - ((s - (m + m)) + s)
             = (s - s) + (s - s) + (m - m) + (m - m) := by qring
      rw [e]; simp only [qsub_self, qadd_zero]
    exact hsub_id2 (sumFin (fun a => w a * (F a * F a))) (mu * mu)
  refine And.intro h1 (And.intro h2 (And.intro ?_ ?_))
  . intro hw_nn
    exact sumFin_nonneg (fun a => qmul_nonneg (hw_nn a) (qsq_nonneg (F a - mu)))
  . intro hw_nn a0 b0 hwa0 hwb0 hne
    have hterm_nn : forall a b : Fin S,
        0 <= w a * (w b * ((F a - F b) * (F a - F b))) :=
      fun a b => qmul_nonneg (hw_nn a) (qmul_nonneg (hw_nn b) (qsq_nonneg (F a - F b)))
    have hpos0 : 0 < w a0 * (w b0 * ((F a0 - F b0) * (F a0 - F b0))) := by
      have hdiff_ne : Ne (F a0 - F b0) 0 := fun h0 => hne ((qsub_eq_zero_iff _ _).mp h0)
      exact qmul_pos hwa0 (qmul_pos hwb0 (qsq_pos_of_ne_zero hdiff_ne))
    have hinner_ge : w a0 * (w b0 * ((F a0 - F b0) * (F a0 - F b0)))
                  <= sumFin (fun b => w a0 * (w b * ((F a0 - F b) * (F a0 - F b)))) :=
      sumFin_ge_at (fun b => hterm_nn a0 b) b0
    have houter_ge : sumFin (fun b => w a0 * (w b * ((F a0 - F b) * (F a0 - F b))))
                  <= sumFin (fun a => sumFin (fun b => w a * (w b * ((F a - F b) * (F a - F b))))) :=
      sumFin_ge_at (fun a => sumFin_nonneg (fun b => hterm_nn a b)) a0
    have h2v_pos : 0 < 2 * varW w F := by
      rw [h2]
      exact qlt_of_lt_of_le hpos0 (qle_trans hinner_ge houter_ge)
    have hhalf_pos : 0 < mkQ 1 2 (by decide) := by qnum
    have hm : 0 < mkQ 1 2 (by decide) * (2 * varW w F) := qmul_pos hhalf_pos h2v_pos
    have ec : mkQ 1 2 (by decide) * (2 * varW w F) = varW w F := by
      rw [<- qmul_assoc]
      have e12 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
      rw [e12, qone_mul]
    rw [ec] at hm
    exact hm

/-- Inhomogeneous `m`-step conditional-gauge variance generation recursion and explicit
    `W_k = 0` (`eps = 0`) skew-Majorana 2-state counterexample (`1/128 > 0`) refuting any
    homogeneous contraction bound (`cliff40-19` Proposition 3 & `NC4`). -/
theorem inhomogeneous_variance_and_zero_W_witness
    (m : Nat) (eps : Nat -> QRat) (theta Delta_gen : QRat)
    (htheta_nn : 0 <= theta) (htheta_lt1 : theta < 1)
    (hDelta_nn : 0 <= Delta_gen)
    (hstep : forall t : Nat, t < m -> eps (t + 1) <= theta * eps t + Delta_gen) :
    let h1t_pos : 0 < 1 - theta := (qsub_pos_iff 1 theta).mpr htheta_lt1
    eps m <= powQ theta m * eps 0 + Delta_gen * qdiv (1 - powQ theta m) (1 - theta) (qne_of_gt h1t_pos)
    /\ eps m <= powQ theta m * eps 0 + qdiv Delta_gen (1 - theta) (qne_of_gt h1t_pos)
    /\ (let f0 : Fin 2 := Fin.mk 0 (by decide)
        let f1 : Fin 2 := Fin.mk 1 (by decide)
        let J2 : QMat 2 2 := fun i j =>
          if i = f0 /\ j = f1 then 1 else if i = f1 /\ j = f0 then -1 else 0
        let D0 := smulM 2 J2
        let R0 := smulM (mkQ (-1) 2 (by decide)) J2
        let D1 := smulM 4 J2
        let R1 := smulM (mkQ (-1) 4 (by decide)) J2
        let Ja : QMat 1 2 := fun _ j => if j = f0 then 1 else 0
        let Jb : QMat 1 2 := fun _ j => if j = f1 then 1 else 0
        let w2 : Fin 2 -> QRat := fun _ => mkQ 1 2 (by decide)
        let F2 : Fin 2 -> QRat := fun s =>
          if s = f0 then scalarOf1 (mulM Ja (mulM R0 (trM Jb)))
          else scalarOf1 (mulM Ja (mulM R1 (trM Jb)))
        let gen_zero_W := mkQ 1 2 (by decide) * varW w2 F2
        mulM D0 R0 = idM 2
        /\ mulM D1 R1 = idM 2
        /\ sumFin w2 = 1
        /\ F2 f0 = mkQ (-1) 2 (by decide)
        /\ F2 f1 = mkQ (-1) 4 (by decide)
        /\ meanW w2 F2 = mkQ (-3) 8 (by decide)
        /\ gen_zero_W = mkQ 1 128 (by decide)
        /\ 0 < gen_zero_W
        /\ (forall C_hom : QRat, C_hom * 0 < gen_zero_W)) := by
  dsimp only
  have h1t_pos : 0 < 1 - theta := (qsub_pos_iff 1 theta).mpr htheta_lt1
  have hrec : forall k : Nat, k <= m ->
      eps k <= powQ theta k * eps 0
               + Delta_gen * qdiv (1 - powQ theta k) (1 - theta) (qne_of_gt h1t_pos) := by
    intro k hk_le
    induction k with
    | zero =>
      dsimp only [powQ]
      have hz : qdiv (1 - (1 : QRat)) (1 - theta) (qne_of_gt h1t_pos) = 0 := by
        rw [qsub_self]; unfold qdiv; rw [qzero_mul]
      rw [hz, qmul_zero, qadd_zero, qone_mul]
      exact qle_refl _
    | succ k ihk =>
      have hk_lt : k < m := hk_le
      have ih := ihk (Nat.le_of_lt hk_lt)
      have hst := hstep k hk_lt
      have hm1 := qadd_le_add_right (qmul_le_mul_of_nonneg_left ih htheta_nn) Delta_gen
      have hmid := qle_trans hst hm1
      have heq_rhs :
          theta * (powQ theta k * eps 0
                   + Delta_gen * qdiv (1 - powQ theta k) (1 - theta) (qne_of_gt h1t_pos))
          + Delta_gen
          = powQ theta (k + 1) * eps 0
            + Delta_gen * qdiv (1 - powQ theta (k + 1)) (1 - theta) (qne_of_gt h1t_pos) := by
        dsimp only [powQ]
        have hgeom :
            theta * qdiv (1 - powQ theta k) (1 - theta) (qne_of_gt h1t_pos) + 1
            = qdiv (1 - theta * powQ theta k) (1 - theta) (qne_of_gt h1t_pos) := by
          rw [eq_qdiv_iff _ _ _ (qne_of_gt h1t_pos), qadd_mul, qone_mul,
              qmul_assoc, qdiv_mul_cancel]
          apply (qsub_eq_zero_iff _ _).mp
          let P := powQ theta k
          change (theta * (1 - P) + (1 - theta)) - (1 - theta * P) = 0
          have e : (theta * (1 - P) + (1 - theta)) - (1 - theta * P)
                 = (1 - 1) + (theta - theta) + (theta * P - theta * P) := by qring
          rw [e]; simp only [qsub_self, qadd_zero]
        have e :
            theta * (powQ theta k * eps 0
                     + Delta_gen * qdiv (1 - powQ theta k) (1 - theta) (qne_of_gt h1t_pos))
            + Delta_gen
            = (theta * powQ theta k) * eps 0
              + Delta_gen * (theta * qdiv (1 - powQ theta k) (1 - theta) (qne_of_gt h1t_pos) + 1) := by
          qring
        rw [e, hgeom]
      rw [heq_rhs] at hmid
      exact hmid
  have h1 := hrec m (Nat.le_refl m)
  have h2 : eps m <= powQ theta m * eps 0 + qdiv Delta_gen (1 - theta) (qne_of_gt h1t_pos) := by
    apply qle_trans h1
    have hle_num : 1 - powQ theta m <= 1 := by
      rw [<- qsub_nonneg_iff]
      have e : 1 - (1 - powQ theta m) = powQ theta m := by
        apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (1 - (1 - powQ theta m)) - powQ theta m
                 = (1 - 1) + (powQ theta m - powQ theta m) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      rw [e]; exact powQ_nonneg htheta_nn m
    have hq_le : qdiv (1 - powQ theta m) (1 - theta) (qne_of_gt h1t_pos)
               <= qdiv 1 (1 - theta) (qne_of_gt h1t_pos) := by
      unfold qdiv
      exact qmul_le_mul_of_nonneg_right hle_num (qle_of_lt (qinv_pos h1t_pos))
    have hd_le : Delta_gen * qdiv (1 - powQ theta m) (1 - theta) (qne_of_gt h1t_pos)
               <= qdiv Delta_gen (1 - theta) (qne_of_gt h1t_pos) := by
      have hm := qmul_le_mul_of_nonneg_left hq_le hDelta_nn
      unfold qdiv at hm
      unfold qdiv
      rw [qone_mul] at hm
      exact hm
    exact qadd_le_add (qle_refl _) hd_le
  refine And.intro h1 (And.intro h2 ?_)
  let f0 : Fin 2 := Fin.mk 0 (by decide)
  let f1 : Fin 2 := Fin.mk 1 (by decide)
  let J2 : QMat 2 2 := fun i j =>
    if i = f0 /\ j = f1 then 1 else if i = f1 /\ j = f0 then -1 else 0
  have fin2_cases : forall (P : Fin 2 -> Prop), P f0 -> P f1 -> forall k : Fin 2, P k := by
    intro P h00 h01 k
    cases k with
    | mk kv hk =>
      match kv with
      | 0 => exact h00
      | 1 => exact h01
      | kv + 2 => exact False.elim (Nat.not_lt_zero kv (Nat.lt_of_add_lt_add_right hk))
  refine And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_ (And.intro ?_
    (And.intro ?_ (And.intro ?_ (And.intro ?_ ?_)))))))
  . funext i j
    refine fin2_cases (fun i' => mulM (smulM 2 J2) (smulM (mkQ (-1) 2 (by decide)) J2) i' j = idM 2 i' j) ?_ ?_ i <;>
      refine fin2_cases (fun j' => mulM (smulM 2 J2) (smulM (mkQ (-1) 2 (by decide)) J2) _ j' = idM 2 _ j') ?_ ?_ j <;>
      (dsimp only [mulM, sumFin, smulM, idM, J2, f0, f1]; qnum)
  . funext i j
    refine fin2_cases (fun i' => mulM (smulM 4 J2) (smulM (mkQ (-1) 4 (by decide)) J2) i' j = idM 2 i' j) ?_ ?_ i <;>
      refine fin2_cases (fun j' => mulM (smulM 4 J2) (smulM (mkQ (-1) 4 (by decide)) J2) _ j' = idM 2 _ j') ?_ ?_ j <;>
      (dsimp only [mulM, sumFin, smulM, idM, J2, f0, f1]; qnum)
  . dsimp only [sumFin]; qnum
  . dsimp only [scalarOf1, mulM, sumFin, smulM, trM, J2, f0, f1, idx0]; qnum
  . dsimp only [scalarOf1, mulM, sumFin, smulM, trM, J2, f0, f1, idx0]; qnum
  . dsimp only [meanW, sumFin, scalarOf1, mulM, smulM, trM, J2, f0, f1, idx0]; qnum
  . dsimp only [varW, meanW, sumFin, scalarOf1, mulM, smulM, trM, J2, f0, f1, idx0]; qnum
  . dsimp only [varW, meanW, sumFin, scalarOf1, mulM, smulM, trM, J2, f0, f1, idx0]; qnum
  . intro C_hom
    rw [qmul_zero]
    dsimp only [varW, meanW, sumFin, scalarOf1, mulM, smulM, trM, J2, f0, f1, idx0]
    qnum

/-! ## Section 6: Two-Regime Near-Box + Far-Collar Majorana Pfaffian Logarithm Decomposition -/

private theorem two_mul_succ_pos (j : Nat) :
    (0 : QRat) < 2 * natToQ (j + 1) :=
  qmul_pos (by qnum : (0 : QRat) < 2) (natToQ_succ_pos j)

/-- Mercator / ODE-plank Pfaffian logarithm summand `-x^{j+1} / (2*(j+1))` (`m = j + 1 >= 1`)
    for `(1/2) log det(I - x)` (`cliff40-07` / `#141`, `DetLog.lean`). -/
def pfLogSummand (x : QRat) (j : Nat) : QRat :=
  -(qdiv (powQ x (j + 1)) (2 * natToQ (j + 1)) (qne_of_gt (two_mul_succ_pos j)))

def pfLogFull (M : Nat) (x : QRat) : QRat :=
  sumRangeQ (pfLogSummand x) M

def pfLogNear (k1 : Nat) (x : QRat) : QRat :=
  sumRangeQ (pfLogSummand x) k1

def pfLogFar (k1 d : Nat) (x : QRat) : QRat :=
  sumFromLenQ (pfLogSummand x) k1 d

/-- Exact two-regime near-box + far-collar Majorana Pfaffian logarithm decomposition
    and constructive `QRat` far-tail bound (`cliff40-07` Theorem 1 Steps 1-2,
    `OpenAI-QCD-20261104/proof/YM/QCD/Estimate/DetLog.lean`):
    1. Exact partition `pfLogFull (k1 + d) x = pfLogNear k1 x + pfLogFar k1 d x`;
    2. Exact derivative geometric telescoping `(1 - x) * sum_{j < M} x^j = 1 - x^M`;
    3. Whenever `0 <= rho < 1` and `|x| <= rho`, the far-collar sum `m > k1` satisfies
       `|pfLogFar k1 d x| <= rho^{k1 + 1} / (2 * (k1 + 1) * (1 - rho))`. -/
theorem two_regime_pfaffian_log_split_and_far_bound
    (k1 d : Nat) (x rho : QRat)
    (hrho_nn : 0 <= rho) (hrho_lt1 : rho < 1)
    (hx_le : absQ x <= rho) :
    let h1r_pos : 0 < 1 - rho := (qsub_pos_iff 1 rho).mpr hrho_lt1
    let hden_pos : 0 < 2 * natToQ (k1 + 1) * (1 - rho) :=
      qmul_pos (two_mul_succ_pos k1) h1r_pos
    pfLogFull (k1 + d) x = pfLogNear k1 x + pfLogFar k1 d x
    /\ (1 - x) * sumRangeQ (powQ x) (k1 + d) = 1 - powQ x (k1 + d)
    /\ absQ (pfLogFar k1 d x)
       <= qdiv (powQ rho (k1 + 1))
               (2 * natToQ (k1 + 1) * (1 - rho))
               (qne_of_gt hden_pos) := by
  dsimp only
  have hsplit : forall f : Nat -> QRat, forall m : Nat,
      sumRangeQ f (k1 + m) = sumRangeQ f k1 + sumFromLenQ f k1 m := by
    intro f m
    induction m with
    | zero =>
      simp only [Nat.add_zero, sumFromLenQ, qadd_zero]
    | succ m ihm =>
      have heq_add : k1 + (m + 1) = (k1 + m) + 1 := Nat.add_assoc k1 m 1
      rw [heq_add]
      dsimp only [sumRangeQ, sumFromLenQ]
      rw [ihm, qadd_assoc]
  have htel : forall y : QRat, forall M : Nat,
      (1 - y) * sumRangeQ (powQ y) M = 1 - powQ y M := by
    intro y M
    induction M with
    | zero =>
      dsimp only [sumRangeQ, powQ]
      rw [qmul_zero, qsub_self]
    | succ M ihM =>
      dsimp only [sumRangeQ, powQ]
      rw [qmul_add, ihM]
      apply (qsub_eq_zero_iff _ _).mp
      let P := powQ y M
      change ((1 - P) + (1 - y) * P) - (1 - y * P) = 0
      have e : ((1 - P) + (1 - y) * P) - (1 - y * P)
             = (1 - 1) + (P - P) + (y * P - y * P) := by qring
      rw [e]; simp only [qsub_self, qadd_zero]
  refine And.intro (hsplit (pfLogSummand x) d) (And.intro (htel x (k1 + d)) ?_)
  have hpow_abs : forall m : Nat, absQ (powQ x m) <= powQ rho m := by
    intro m
    induction m with
    | zero =>
      dsimp only [powQ]
      rw [absQ_of_nonneg_local (by qnum : (0 : QRat) <= 1)]
      exact qle_refl 1
    | succ m ihm =>
      dsimp only [powQ]
      rw [absQ_mul_local]
      have hm1 := qmul_le_mul_of_nonneg_right hx_le (absQ_nonneg_local (powQ x m))
      have hm2 := qmul_le_mul_of_nonneg_left ihm hrho_nn
      exact qle_trans hm1 hm2
  have hpow_rho_add : forall a b : Nat, powQ rho (a + b) = powQ rho a * powQ rho b := by
    intro a b
    induction b with
    | zero =>
      simp only [Nat.add_zero, powQ, qmul_one]
    | succ b ihb =>
      have he : a + (b + 1) = (a + b) + 1 := Nat.add_assoc a b 1
      rw [he]
      dsimp only [powQ]
      rw [ihb]
      qring
  let c_k1 := qdiv (powQ rho (k1 + 1)) (2 * natToQ (k1 + 1)) (qne_of_gt (two_mul_succ_pos k1))
  have hterm_bd : forall t : Nat,
      absQ (pfLogSummand x (k1 + t)) <= c_k1 * powQ rho t := by
    intro t
    unfold pfLogSummand
    have habs_neg : forall z : QRat, absQ (-z) = absQ z := by
      intro z
      have e : -z = (-1) * z := by rw [qneg_mul, qone_mul]
      rw [e, absQ_mul_local]
      have hm1 : absQ (-1 : QRat) = 1 := by
        unfold absQ
        have hn : Not ((0 : QRat) <= -1) := by
          intro h0; exact (by qnum : Not ((0 : QRat) < -1)) (And.intro h0 (by qnum))
        rw [if_neg hn]
        qnum
      rw [hm1, qone_mul]
    rw [habs_neg]
    unfold qdiv
    rw [absQ_mul_local, absQ_of_nonneg_local (qle_of_lt (qinv_pos (two_mul_succ_pos (k1 + t))))]
    have hden_le : 2 * natToQ (k1 + 1) <= 2 * natToQ (k1 + t + 1) := by
      apply qmul_le_mul_of_nonneg_left _ (by qnum : (0 : QRat) <= 2)
      have heq : k1 + t + 1 = (k1 + 1) + t := by omega
      rw [heq]
      exact natToQ_mono_add (k1 + 1) t
    let ia := qinv (2 * natToQ (k1 + t + 1)) (qne_of_gt (two_mul_succ_pos (k1 + t)))
    let ib := qinv (2 * natToQ (k1 + 1)) (qne_of_gt (two_mul_succ_pos k1))
    have hinv_le : ia <= ib := by
      have hm := qmul_le_mul_of_nonneg_left hden_le
        (qle_of_lt (qmul_pos (qinv_pos (two_mul_succ_pos (k1 + t))) (qinv_pos (two_mul_succ_pos k1))))
      change (ia * ib) * (2 * natToQ (k1 + 1)) <= (ia * ib) * (2 * natToQ (k1 + t + 1)) at hm
      have eL : (ia * ib) * (2 * natToQ (k1 + 1)) = ia := by
        dsimp only [ib]; rw [qmul_assoc, qinv_qmul_cancel, qmul_one]
      have eR : (ia * ib) * (2 * natToQ (k1 + t + 1)) = ib := by
        let B := 2 * natToQ (k1 + t + 1)
        have ec : (ia * ib) * B = ib * (ia * B) := by qring
        rw [ec]; dsimp only [ia, B]; rw [qinv_qmul_cancel, qmul_one]
      rw [eL, eR] at hm
      exact hm
    have hp_le : absQ (powQ x (k1 + t + 1)) <= powQ rho (k1 + 1) * powQ rho t := by
      have h0 := hpow_abs (k1 + t + 1)
      have heq_idx : k1 + t + 1 = (k1 + 1) + t := by omega
      have hrhs : powQ rho (k1 + t + 1) = powQ rho (k1 + 1) * powQ rho t := by
        rw [heq_idx, hpow_rho_add (k1 + 1) t]
      rw [hrhs] at h0
      exact h0
    have hm1 := qmul_le_mul_of_nonneg_right hp_le (qle_of_lt (qinv_pos (two_mul_succ_pos (k1 + t))))
    have hm2 := qmul_le_mul_of_nonneg_left hinv_le
      (qmul_nonneg (powQ_nonneg hrho_nn (k1 + 1)) (powQ_nonneg hrho_nn t))
    have hcomb := qle_trans hm1 hm2
    have eR : (powQ rho (k1 + 1) * powQ rho t) * ib = c_k1 * powQ rho t := by
      change (powQ rho (k1 + 1) * powQ rho t) * ib = (powQ rho (k1 + 1) * ib) * powQ rho t
      rw [qmul_assoc (powQ rho (k1 + 1)) (powQ rho t) ib,
          qmul_comm (powQ rho t) ib,
          <- qmul_assoc (powQ rho (k1 + 1)) ib (powQ rho t)]
    rw [eR] at hcomb
    exact hcomb
  have hsum_bd : forall m : Nat,
      absQ (pfLogFar k1 m x) <= c_k1 * sumRangeQ (powQ rho) m := by
    intro m
    induction m with
    | zero =>
      dsimp only [pfLogFar, sumFromLenQ, sumRangeQ]
      rw [qmul_zero, absQ_of_nonneg_local (qle_refl 0)]
      exact qle_refl 0
    | succ m ihm =>
      dsimp only [pfLogFar, sumFromLenQ, sumRangeQ]
      have htri := absQ_triangle_local (sumFromLenQ (pfLogSummand x) k1 m) (pfLogSummand x (k1 + m))
      have hadd := qadd_le_add ihm (hterm_bd m)
      rw [<- qmul_add] at hadd
      exact qle_trans htri hadd
  have h1r_pos : 0 < 1 - rho := (qsub_pos_iff 1 rho).mpr hrho_lt1
  have hden_pos : 0 < 2 * natToQ (k1 + 1) * (1 - rho) :=
    qmul_pos (two_mul_succ_pos k1) h1r_pos
  have hgeom_bd : sumRangeQ (powQ rho) d <= qdiv 1 (1 - rho) (qne_of_gt h1r_pos) := by
    rw [le_qdiv_iff h1r_pos, qmul_comm, htel rho d]
    rw [<- qsub_nonneg_iff]
    have e : 1 - (1 - powQ rho d) = powQ rho d := by
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : (1 - (1 - powQ rho d)) - powQ rho d
               = (1 - 1) + (powQ rho d - powQ rho d) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [e]; exact powQ_nonneg hrho_nn d
  have hc_nn : 0 <= c_k1 := qdiv_nonneg (powQ_nonneg hrho_nn (k1 + 1)) (two_mul_succ_pos k1)
  have hfin := qle_trans (hsum_bd d) (qmul_le_mul_of_nonneg_left hgeom_bd hc_nn)
  have heq_div :
      c_k1 * qdiv 1 (1 - rho) (qne_of_gt h1r_pos)
      = qdiv (powQ rho (k1 + 1))
             (2 * natToQ (k1 + 1) * (1 - rho))
             (qne_of_gt hden_pos) := by
    rw [eq_qdiv_iff _ _ _ (qne_of_gt hden_pos)]
    let q1 := qdiv 1 (1 - rho) (qne_of_gt h1r_pos)
    let A := 2 * natToQ (k1 + 1)
    let B := 1 - rho
    have e : (c_k1 * q1) * (A * B) = (c_k1 * A) * (q1 * B) := by qring
    rw [e]
    dsimp only [c_k1, q1, A, B]
    rw [qdiv_mul_cancel, qdiv_mul_cancel, qmul_one]
  rw [heq_div] at hfin
  exact hfin

/-- Degree-4 `QRat` jet for near-box axial-gauge quadratic subtraction and even-parity
    quartic remainder (`cliff40-07` Theorem 1 Step 2, `H-06`). -/
structure QPoly4 where
  c0 : QRat
  c1 : QRat
  c2 : QRat
  c3 : QRat
  c4 : QRat

def evalQPoly4 (p : QPoly4) (t : QRat) : QRat :=
  p.c0 + p.c1 * t + p.c2 * (t * t) + p.c3 * (t * t * t) + p.c4 * (t * t * t * t)

private theorem qadd5_sub3 (a b c d e : QRat) :
    (a + b + c + d + e) - a - b - c = d + e := by
  apply (qsub_eq_zero_iff _ _).mp
  have eq0 : ((a + b + c + d + e) - a - b - c) - (d + e)
           = (a - a) + (b - b) + (c - c) + (d - d) + (e - e) := by qring
  rw [eq0]; simp only [qsub_self, qadd_zero]

private theorem qadd3_sub2 (a b c : QRat) :
    (a + b + c) - a - b = c := by
  apply (qsub_eq_zero_iff _ _).mp
  have eq0 : ((a + b + c) - a - b) - c = (a - a) + (b - b) + (c - c) := by qring
  rw [eq0]; simp only [qsub_self, qadd_zero]

private theorem qpoly_even_odd_split (x0 x1 x2 x3 x4 : QRat) :
    x0 + (-x1) + x2 + (-x3) + x4 = (x0 + x2 + x4) - (x1 + x3)
    /\ x0 + x1 + x2 + x3 + x4 = (x0 + x2 + x4) + (x1 + x3) := by
  refine And.intro ?_ ?_
  . apply (qsub_eq_zero_iff _ _).mp
    have eq0 : (x0 + (-x1) + x2 + (-x3) + x4) - ((x0 + x2 + x4) - (x1 + x3))
             = (x0 - x0) + (x1 - x1) + (x2 - x2) + (x3 - x3) + (x4 - x4) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]
  . apply (qsub_eq_zero_iff _ _).mp
    have eq0 : (x0 + x1 + x2 + x3 + x4) - ((x0 + x2 + x4) + (x1 + x3))
             = (x0 - x0) + (x1 - x1) + (x2 - x2) + (x3 - x3) + (x4 - x4) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]

private theorem qeven_eq_imp_two_odd_zero {E O : QRat} (h : E - O = E + O) :
    2 * O = 0 := by
  have sub1 : (E + O) - (E - O) = 0 := (qsub_eq_zero_iff _ _).mpr h.symm
  have eid : (E + O) - (E - O) = 2 * O := by
    rw [qtwo_mul]
    apply (qsub_eq_zero_iff _ _).mp
    have eq0 : ((E + O) - (E - O)) - (O + O) = (E - E) + (O - O) + (O - O) := by qring
    rw [eq0]; simp only [qsub_self, qadd_zero]
  rw [eid] at sub1
  exact sub1

/-- Near-box quadratic curvature subtraction, even-parity odd-jet vanishing (`c_1 = c_3 = 0`),
    and non-normal `Gamma_5`-Hermitian `2 x 2` paired determinant positivity over `QRat`
    (`cliff40-07` / `#141` Section 2 & `RegularMajoranaLogRep.lean`). -/
theorem near_box_quadratic_subtraction_and_even_parity
    (p : QPoly4) (t a b_re b_im : QRat) :
    evalQPoly4 p t - p.c0 - p.c1 * t - p.c2 * (t * t)
      = (t * t * t) * (p.c3 + p.c4 * t)
    /\ ((forall s : QRat, evalQPoly4 p (-s) = evalQPoly4 p s) ->
        p.c1 = 0 /\ p.c3 = 0
        /\ evalQPoly4 p t - p.c0 - p.c2 * (t * t) = (t * t * t * t) * p.c4)
    /\ (Ne (1 + a) 0 ->
        let det_re := (1 + a) * (1 + a) - (b_re * (-b_re) - b_im * b_im)
        let det_im := (1 + a) * 0 + 0 * (1 + a) - (b_re * b_im + b_im * (-b_re))
        det_re = (1 + a) * (1 + a) + b_re * b_re + b_im * b_im
        /\ det_im = 0
        /\ 0 < det_re) := by
  refine And.intro ?_ (And.intro ?_ ?_)
  . unfold evalQPoly4
    rw [qadd5_sub3 p.c0 (p.c1 * t) (p.c2 * (t * t)) (p.c3 * (t * t * t)) (p.c4 * (t * t * t * t))]
    let T3 := t * t * t
    change p.c3 * T3 + p.c4 * (T3 * t) = T3 * (p.c3 + p.c4 * t)
    rw [qmul_add T3 p.c3 (p.c4 * t),
        qmul_comm T3 p.c3,
        <- qmul_assoc T3 p.c4 t,
        qmul_comm T3 p.c4,
        qmul_assoc p.c4 T3 t]
  . intro heven
    have h1 := heven 1
    have h2 := heven 2
    unfold evalQPoly4 at h1 h2
    have e1m : (-1 : QRat) * (-1) = 1 := by qnum
    have e1m3 : (-1 : QRat) * (-1) * (-1) = -1 := by qnum
    have e1m4 : (-1 : QRat) * (-1) * (-1) * (-1) = 1 := by qnum
    simp only [e1m4, e1m3, e1m, qmul_neg, qmul_one] at h1
    have hsp1 := qpoly_even_odd_split p.c0 p.c1 p.c2 p.c3 p.c4
    rw [hsp1.1, hsp1.2] at h1
    have hd1 : 2 * (p.c1 + p.c3) = 0 := qeven_eq_imp_two_odd_zero h1
    have e2s : (2 : QRat) * 2 = 4 := by qnum
    have e2c : (2 : QRat) * 2 * 2 = 8 := by qnum
    have e2q : (2 : QRat) * 2 * 2 * 2 = 16 := by qnum
    have e2ms : (-2 : QRat) * (-2) = 4 := by qnum
    have e2mc : (-2 : QRat) * (-2) * (-2) = -8 := by qnum
    have e2mq : (-2 : QRat) * (-2) * (-2) * (-2) = 16 := by qnum
    rw [e2mq, e2mc, e2ms, e2q, e2c, e2s, qmul_neg p.c1 2, qmul_neg p.c3 8] at h2
    have hsp2 := qpoly_even_odd_split p.c0 (p.c1 * 2) (p.c2 * 4) (p.c3 * 8) (p.c4 * 16)
    rw [hsp2.1, hsp2.2] at h2
    have hd2 : 2 * (p.c1 * 2 + p.c3 * 8) = 0 := qeven_eq_imp_two_odd_zero h2
    have hc13 : p.c1 + p.c3 = 0 := by
      have hm := congrArg (fun z => qinv 2 (by qnum) * z) hd1
      dsimp only at hm
      rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul, qmul_zero] at hm
      exact hm
    have hc13_8 : p.c1 * 2 + p.c3 * 8 = 0 := by
      have hm := congrArg (fun z => qinv 2 (by qnum) * z) hd2
      dsimp only at hm
      rw [<- qmul_assoc, qinv_qmul_cancel, qone_mul, qmul_zero] at hm
      exact hm
    have hc3_6 : p.c3 * 6 = 0 := by
      have hdiff : (p.c1 * 2 + p.c3 * 8) - (p.c1 + p.c3) * 2 = 0 := by
        rw [hc13_8, hc13, qzero_mul, qsub_self]
      have hexp : (p.c1 * 2 + p.c3 * 8) - (p.c1 + p.c3) * 2 = p.c3 * 6 := by
        rw [qadd_mul]
        have e8 : (8 : QRat) = 2 + 6 := by qnum
        rw [e8, qmul_add]
        have e3 : forall x y z : QRat, (x + (y + z)) - (x + y) = z := by
          intro x y z
          apply (qsub_eq_zero_iff _ _).mp
          have eq0 : ((x + (y + z)) - (x + y)) - z = (x - x) + (y - y) + (z - z) := by qring
          rw [eq0]; simp only [qsub_self, qadd_zero]
        exact e3 (p.c1 * 2) (p.c3 * 2) (p.c3 * 6)
      rw [hexp] at hdiff
      exact hdiff
    have hc3 : p.c3 = 0 := by
      have hm := congrArg (fun z => z * qinv 6 (by qnum)) hc3_6
      dsimp only at hm
      rw [qmul_assoc, qmul_qinv_cancel, qmul_one, qzero_mul] at hm
      exact hm
    have hc1 : p.c1 = 0 := by
      rw [hc3, qadd_zero] at hc13
      exact hc13
    refine And.intro hc1 (And.intro hc3 ?_)
    unfold evalQPoly4
    rw [hc1, hc3, qzero_mul, qzero_mul, qadd_zero, qadd_zero,
        qadd3_sub2 p.c0 (p.c2 * (t * t)) (p.c4 * (t * t * t * t)),
        qmul_comm p.c4 (t * t * t * t)]
  . intro ha_ne
    dsimp only
    have hre : (1 + a) * (1 + a) - (b_re * (-b_re) - b_im * b_im)
             = (1 + a) * (1 + a) + b_re * b_re + b_im * b_im := by
      rw [qmul_neg]
      have esign : forall x y z : QRat, x - (-y - z) = x + y + z := by
        intro x y z
        apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (x - (-y - z)) - (x + y + z) = (x - x) + (y - y) + (z - z) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      exact esign ((1 + a) * (1 + a)) (b_re * b_re) (b_im * b_im)
    have him : (1 + a) * 0 + 0 * (1 + a) - (b_re * b_im + b_im * (-b_re)) = 0 := by
      rw [qmul_zero, qzero_mul, qadd_zero, qmul_neg, qmul_comm b_im b_re,
          qadd_neg_cancel, qsub_self]
    refine And.intro hre (And.intro him ?_)
    rw [hre]
    exact qadd_lt_add_of_lt_of_le
      (qadd_lt_add_of_lt_of_le (qsq_pos_of_ne_zero ha_ne) (qsq_nonneg b_re))
      (qsq_nonneg b_im)

private theorem bernoulliQ {x : QRat} (hx : 0 <= x) :
    forall n : Nat, 1 + natToQ n * x <= powQ (1 + x) n
  | 0 => by
    dsimp only [natToQ, powQ]
    rw [qzero_mul, qadd_zero]
    exact qle_refl 1
  | n + 1 => by
    dsimp only [natToQ, powQ]
    have h1x_nn : 0 <= 1 + x :=
      qadd_le_add (by qnum : (0 : QRat) <= 1) hx
    have hm := qmul_le_mul_of_nonneg_left (bernoulliQ hx n) h1x_nn
    have hbern : 1 + (natToQ n + 1) * x <= (1 + x) * (1 + natToQ n * x) := by
      rw [<- qsub_nonneg_iff]
      let N := natToQ n
      have e : (1 + x) * (1 + N * x) - (1 + (N + 1) * x) = N * (x * x) := by
        rw [qadd_mul 1 x, qone_mul, qmul_add x 1, qmul_one, qadd_mul N 1, qone_mul]
        let NX := N * x
        let NXX := N * (x * x)
        have ex : x * NX = NXX := by dsimp only [NX, NXX]; qring
        rw [ex]
        apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (((1 + NX) + (x + NXX)) - (1 + (NX + x))) - NXX
                 = (1 - 1) + (NX - NX) + (x - x) + (NXX - NXX) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      rw [e]
      exact qmul_nonneg (natToQ_nonneg n) (qsq_nonneg x)
    exact qle_trans hbern hm

/-- Coupled-source `Rep/Intake` `g^{11/5}` producer closure over `QRat` and explicit
    `NC1` (`V_c = 17` global Mercator divergence) + `NC2` (unsubtracted `O(g^2)` failure)
    negative controls (`PR #275` / `cliff40-07` Theorem 2 at `e1e26e63`;
    `OpenAI-QCD-20261104` `53f81ca`
    `proof/YM/AnalyticNext/CONNECTED_ACTIVITY_JETS_E6/Intake.lean:23`,
    `incomingE = g^{11/5}`). -/
theorem rep_intake_coupled_source_allowance_and_controls
    (s u B_near B_far B_cum c_quad : QRat) (M : Nat)
    (hs : 2 <= s)
    (hu_nn : 0 <= u) (hu_half : u <= mkQ 1 2 (by decide))
    (hBn : 0 <= B_near) (hBf : 0 <= B_far) (hBc : 0 <= B_cum)
    (hsmall : 8 * (B_near + B_far + B_cum) <= powQ s 4)
    (hc_quad : 1 <= c_quad) :
    let hs_pos : 0 < s := qlt_of_lt_of_le (by qnum : (0 : QRat) < 2) hs
    let hs10_pos : 0 < powQ s 10 := powQ_pos hs_pos 10
    let hs11_pos : 0 < powQ s 11 := powQ_pos hs_pos 11
    let hs15_pos : 0 < powQ s 15 := powQ_pos hs_pos 15
    let g2 := qinv (powQ s 10) (qne_of_gt hs10_pos)
    let eps_allow := qinv (powQ s 11) (qne_of_gt hs11_pos)
    let g3 := qinv (powQ s 15) (qne_of_gt hs15_pos)
    let f17 := powQ (mkQ 17 16 (by decide)) 17
    sumRangeQ (powQ u) (M + 1) <= 2
    /\ (B_near + B_far + B_cum) * g3 * sumRangeQ (powQ u) (M + 1)
       <= mkQ 1 4 (by decide) * eps_allow
    /\ mkQ 1 4 (by decide) * eps_allow < c_quad * g2
    /\ 0 < f17
    /\ 1 < f17 - 1 := by
  dsimp only
  have hs_pos : 0 < s := qlt_of_lt_of_le (by qnum : (0 : QRat) < 2) hs
  have htel_u : forall K : Nat, (1 - u) * sumRangeQ (powQ u) K = 1 - powQ u K := by
    intro K
    induction K with
    | zero => dsimp only [sumRangeQ, powQ]; rw [qmul_zero, qsub_self]
    | succ K ihK =>
      dsimp only [sumRangeQ, powQ]
      rw [qmul_add, ihK]
      apply (qsub_eq_zero_iff _ _).mp
      let P := powQ u K
      change ((1 - P) + (1 - u) * P) - (1 - u * P) = 0
      have e : ((1 - P) + (1 - u) * P) - (1 - u * P)
             = (1 - 1) + (P - P) + (u * P - u * P) := by qring
      rw [e]; simp only [qsub_self, qadd_zero]
  have h1u_ge : mkQ 1 2 (by decide) <= 1 - u := by
    rw [<- qsub_nonneg_iff]
    have e : (1 - u) - mkQ 1 2 (by decide) = mkQ 1 2 (by decide) - u := by
      have e1 : (1 : QRat) = mkQ 1 2 (by decide) + mkQ 1 2 (by decide) := by qnum
      rw [e1]
      apply (qsub_eq_zero_iff _ _).mp
      let h := mkQ 1 2 (by decide)
      change (((h + h) - u) - h) - (h - u) = 0
      have eq0 : (((h + h) - u) - h) - (h - u) = (h - h) + (h - h) + (u - u) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [e, qsub_nonneg_iff]
    exact hu_half
  have hsum_nn : 0 <= sumRangeQ (powQ u) (M + 1) :=
    sumRangeQ_nonneg (powQ u) (M + 1) (fun k _ => powQ_nonneg hu_nn k)
  have hgeom2 : sumRangeQ (powQ u) (M + 1) <= 2 := by
    have hm1 := qmul_le_mul_of_nonneg_right h1u_ge hsum_nn
    rw [htel_u (M + 1)] at hm1
    have hle1 : 1 - powQ u (M + 1) <= 1 := by
      rw [<- qsub_nonneg_iff]
      have e : 1 - (1 - powQ u (M + 1)) = powQ u (M + 1) := by
        apply (qsub_eq_zero_iff _ _).mp
        have eq0 : (1 - (1 - powQ u (M + 1))) - powQ u (M + 1)
                 = (1 - 1) + (powQ u (M + 1) - powQ u (M + 1)) := by qring
        rw [eq0]; simp only [qsub_self, qadd_zero]
      rw [e]; exact powQ_nonneg hu_nn (M + 1)
    have hm2 := qle_trans hm1 hle1
    have hm3 := qmul_le_mul_of_nonneg_left hm2 (by qnum : (0 : QRat) <= 2)
    have ec : 2 * (mkQ 1 2 (by decide) * sumRangeQ (powQ u) (M + 1))
            = sumRangeQ (powQ u) (M + 1) := by
      rw [<- qmul_assoc]
      have e2 : (2 : QRat) * mkQ 1 2 (by decide) = 1 := by qnum
      rw [e2, qone_mul]
    rw [ec, qmul_one] at hm3
    exact hm3
  have hs15_split : powQ s 15 = powQ s 4 * powQ s 11 := by
    dsimp only [powQ]; qring
  have hs11_split : powQ s 11 = s * powQ s 10 := rfl
  let i4 := qinv (powQ s 4) (qne_of_gt (powQ_pos hs_pos 4))
  let i10 := qinv (powQ s 10) (qne_of_gt (powQ_pos hs_pos 10))
  let i11 := qinv (powQ s 11) (qne_of_gt (powQ_pos hs_pos 11))
  let i15 := qinv (powQ s 15) (qne_of_gt (powQ_pos hs_pos 15))
  have hallow :
      (B_near + B_far + B_cum) * i15 * sumRangeQ (powQ u) (M + 1)
      <= mkQ 1 4 (by decide) * i11 := by
    let Btot := B_near + B_far + B_cum
    have hB_nn : 0 <= Btot := qadd_le_add (qadd_le_add hBn hBf) hBc
    have hm1 := qmul_le_mul_of_nonneg_left hgeom2
      (qmul_nonneg hB_nn (qle_of_lt (qinv_pos (powQ_pos hs_pos 15))))
    have hinv15_eq : i15 = i4 * i11 := by
      apply qinv_eq_of_mul_eq_one
      rw [hs15_split]
      let P4 := powQ s 4
      let P11 := powQ s 11
      have ea : (P4 * P11) * (i4 * i11) = (P4 * i4) * (P11 * i11) := by qring
      rw [ea]
      dsimp only [P4, P11, i4, i11]
      rw [qmul_qinv_cancel, qmul_qinv_cancel, qmul_one]
    change Btot * i15 * sumRangeQ (powQ u) (M + 1) <= Btot * i15 * 2 at hm1
    rw [hinv15_eq] at hm1
    have hB_s4 : 2 * Btot * i4 <= mkQ 1 4 (by decide) := by
      have hm_s := qmul_le_mul_of_nonneg_right hsmall
        (qmul_nonneg (by qnum : (0 : QRat) <= mkQ 1 4 (by decide))
                     (qle_of_lt (qinv_pos (powQ_pos hs_pos 4))))
      have eL : (8 * Btot) * (mkQ 1 4 (by decide) * i4) = 2 * Btot * i4 := by
        have e84 : (8 : QRat) * mkQ 1 4 (by decide) = 2 := by qnum
        have ea : (8 * Btot) * (mkQ 1 4 (by decide) * i4)
                = (8 * mkQ 1 4 (by decide)) * Btot * i4 := by qring
        rw [ea, e84]
      have eR : powQ s 4 * (mkQ 1 4 (by decide) * i4) = mkQ 1 4 (by decide) := by
        let P4 := powQ s 4
        have ea : P4 * (mkQ 1 4 (by decide) * i4) = mkQ 1 4 (by decide) * (P4 * i4) := by qring
        rw [ea]; dsimp only [P4, i4]; rw [qmul_qinv_cancel, qmul_one]
      rw [eL, eR] at hm_s
      exact hm_s
    have hm2 := qmul_le_mul_of_nonneg_right hB_s4 (qle_of_lt (qinv_pos (powQ_pos hs_pos 11)))
    have eL : Btot * (i4 * i11) * 2 = (2 * Btot * i4) * i11 := by qring
    rw [eL] at hm1
    change Btot * i15 * sumRangeQ (powQ u) (M + 1) <= mkQ 1 4 (by decide) * i11
    rw [hinv15_eq]
    exact qle_trans hm1 hm2
  have hnc2 : mkQ 1 4 (by decide) * i11 < c_quad * i10 := by
    have hlt_core : mkQ 1 4 (by decide) < c_quad * s := by
      have h2_le : 2 <= c_quad * s := by
        have hm1 := qmul_le_mul_of_nonneg_right hc_quad (qle_of_lt hs_pos)
        rw [qone_mul] at hm1
        exact qle_trans hs hm1
      exact qlt_of_lt_of_le (by qnum : mkQ 1 4 (by decide) < 2) h2_le
    have hinv11_pos : 0 < i11 := qinv_pos (powQ_pos hs_pos 11)
    have hm := qmul_pos ((qsub_pos_iff (c_quad * s) (mkQ 1 4 (by decide))).mpr hlt_core) hinv11_pos
    rw [qsub_mul] at hm
    have hi10_eq : s * i11 = i10 := by
      symm
      apply qinv_eq_of_mul_eq_one
      let P10 := powQ s 10
      have ea : P10 * (s * i11) = (s * P10) * i11 := by qring
      rw [ea]
      dsimp only [P10, i11]
      exact qmul_qinv_cancel (powQ s 11) (qne_of_gt (powQ_pos hs_pos 11))
    have eR : (c_quad * s) * i11 = c_quad * i10 := by
      rw [qmul_assoc, hi10_eq]
    rw [eR] at hm
    exact (qsub_pos_iff _ _).mp hm
  refine And.intro hgeom2 (And.intro hallow (And.intro hnc2 (And.intro ?_ ?_)))
  . exact powQ_pos (by qnum : (0 : QRat) < mkQ 17 16 (by decide)) 17
  . have h17_eq : mkQ 17 16 (by decide) = 1 + mkQ 1 16 (by decide) := by qnum
    have hbern := bernoulliQ (by qnum : (0 : QRat) <= mkQ 1 16 (by decide)) 17
    rw [<- h17_eq] at hbern
    have hnat17 : natToQ 17 = 17 := by dsimp only [natToQ]; qnum
    rw [hnat17] at hbern
    have hgt2 : (2 : QRat) < 1 + 17 * mkQ 1 16 (by decide) := by qnum
    have hf_gt2 : (2 : QRat) < powQ (mkQ 17 16 (by decide)) 17 :=
      qlt_of_lt_of_le hgt2 hbern
    rw [<- qsub_pos_iff]
    have hpos2 := (qsub_pos_iff _ 2).mpr hf_gt2
    have e : (powQ (mkQ 17 16 (by decide)) 17 - 1) - 1
           = powQ (mkQ 17 16 (by decide)) 17 - 2 := by
      have e2 : (2 : QRat) = 1 + 1 := by qnum
      rw [e2]
      let F := powQ (mkQ 17 16 (by decide)) 17
      apply (qsub_eq_zero_iff _ _).mp
      have eq0 : ((F - 1) - 1) - (F - (1 + 1)) = (F - F) + (1 - 1) + (1 - 1) := by qring
      rw [eq0]; simp only [qsub_self, qadd_zero]
    rw [e]
    exact hpos2

#print axioms skew_inverse_is_skew
#print axioms schur_block_congruence
#print axioms exterior_source_transport
#print axioms polarized_source_square
#print axioms stress_jet_contacts
#print axioms missing_deltaD_breaks_rg
#print axioms sequential_block_fubini
#print axioms undivided_singular_fixture
#print axioms rational_exp_contraction_sandwich
#print axioms coupled_source_radius_rg_contraction
#print axioms extensive_scalar_ratio_invariance
#print axioms conditional_variance_pairwise_nonneg
#print axioms inhomogeneous_variance_and_zero_W_witness
#print axioms two_regime_pfaffian_log_split_and_far_bound
#print axioms near_box_quadratic_subtraction_and_even_parity
#print axioms rep_intake_coupled_source_allowance_and_controls

end MajoranaCoincidentSourceRG

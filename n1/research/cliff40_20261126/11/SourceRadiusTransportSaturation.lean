/-
Module: SourceRadiusTransportSaturation.lean
Task: cliff40-11 (Issue #145, frozen gates C14 / C18, Workstream 3)
Branch: work/145-november-source-radius-saturation
Base SHA: 2bc49aaff6fcbe8e9540c05a3938772989327073
Human operator: Li Botao
AI system: Google Antigravity (Gemini)

Standalone pure-core Lean 4.19.0 formalization of:
  1. Exact Schur source completion for coupled (psi, chi, eta) quadratic + linear forms;
  2. Canonical physical-to-lattice source rescaling cocycle and one-step radius recurrence;
  3. Submultiplicative source-shift substitution budget across all Grassmann degrees;
  4. Conditional denominator subtraction cancelling volume-extensive gauge drift, plus NC1;
  5. Repeated-insertion bilinear collision expansion (tadpole + negative fermion loop), plus NC2;
  6. Exact Berezin Ward source identity pushforward across a Majorana block step, plus NC3;
  7. All-degree Grassmann saturation Gram majorant and top-degree volume growth;
  8. Division-free Schur-Pfaffian zero-mode transfer and near-zero quartet cofactor smoothness, plus NC4;
  9. Two-clause cofactor-weighted low-mode interface criterion for cliff40-19 (#153).

Zero Custom Axioms: standard Lean kernel axioms only; zero incomplete proof placeholders.
100% 7-bit ASCII.
-/

set_option autoImplicit false

namespace Cliff40_11

/- Section 1: Exact Schur Source Completion and Canonical Rescaling Laws -/

/-- Cleared-denominator scalar model of the skew-Gaussian exponent
    `-m_op * psi_pair + 2 * psi * (q_blk * chi - f_row * eta) - c_inv * chi_pair`
    multiplied by `m_op` to avoid division: completing the square shifts
    `m_op * psi' = m_op * psi - (q_blk * chi - f_row * eta)`. -/
def fineExponentScaled (m_op c_inv q_blk f_row psi chi eta : Int) : Int :=
  let xi := q_blk * chi - f_row * eta;
  (-(m_op * m_op * psi * psi)) + 2 * m_op * psi * xi - m_op * c_inv * chi * chi

/-- Completed Schur decomposition into shifted fluctuation square, coarse Gaussian
    Schur operator `(m_op * c_inv - q_blk^2) * chi^2`, mixed Schur propagation
    `-2 * q_blk * f_row * chi * eta`, and pure-fluctuation quadratic source contact
    `+ f_row^2 * eta^2`. -/
def schurCompletedScaled (m_op c_inv q_blk f_row psi chi eta : Int) : Int :=
  let psi_shifted := m_op * psi - (q_blk * chi - f_row * eta);
  let d_coarse_scaled := m_op * c_inv - q_blk * q_blk;
  (-(psi_shifted * psi_shifted))
    - d_coarse_scaled * chi * chi
    - 2 * q_blk * f_row * chi * eta
    + f_row * f_row * eta * eta

private theorem sq_sub_identity (a b : Int) :
    (a - b) * (a - b) = a * a - 2 * a * b + b * b := by
  have h1 : (a - b) * (a - b) = a * a - a * b - b * a + b * b := by
    simp [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.neg_add, Int.neg_mul,
          Int.mul_neg, Int.neg_neg, Int.add_assoc, Int.add_comm, Int.add_left_comm]
  have h2 : b * a = a * b := Int.mul_comm b a
  have h3 : 2 * a * b = a * b + a * b := by
    have : (2 : Int) * a = a + a := by omega
    rw [this, Int.add_mul]
  omega

/-- Theorem 1 (Theorem 1 / Lemma 2.1 algebraic core):
    Completing the fluctuation square decomposes the coupled `(psi, chi, eta)`
    exponent identically into the shifted fluctuation square, the coarse Schur
    quadratic form, the mixed `eta-chi` Schur bridge, and the pure-fluctuation
    `eta-eta` contact without dropping any cross term. -/
theorem schur_source_completion_exact
    (m_op c_inv q_blk f_row psi chi eta : Int) :
    fineExponentScaled m_op c_inv q_blk f_row psi chi eta =
      schurCompletedScaled m_op c_inv q_blk f_row psi chi eta := by
  unfold fineExponentScaled schurCompletedScaled
  dsimp
  rw [sq_sub_identity (m_op * psi) (q_blk * chi - f_row * eta)]
  rw [sq_sub_identity (q_blk * chi) (f_row * eta)]
  have h_mp : (m_op * psi) * (m_op * psi) = m_op * m_op * psi * psi := by
    simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have h_qc : (q_blk * chi) * (q_blk * chi) = q_blk * q_blk * chi * chi := by
    simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have h_fe : (f_row * eta) * (f_row * eta) = f_row * f_row * eta * eta := by
    simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have h_mix1 : 2 * (m_op * psi) * (q_blk * chi - f_row * eta) =
      2 * m_op * psi * (q_blk * chi - f_row * eta) := by
    simp [Int.mul_assoc]
  have h_mix2 : 2 * (q_blk * chi) * (f_row * eta) = 2 * q_blk * f_row * chi * eta := by
    simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have h_chi : (m_op * c_inv - q_blk * q_blk) * chi * chi =
      m_op * c_inv * chi * chi - q_blk * q_blk * chi * chi := by
    simp [Int.sub_eq_add_neg, Int.add_mul, Int.neg_mul, Int.mul_assoc]
  rw [h_mp, h_qc, h_fe, h_mix1, h_mix2, h_chi]
  omega

#print axioms schur_source_completion_exact

/-- Exact nonnegative rational value `num / den` with `0 < den` for division-free
    norm and source-radius recurrences. -/
structure QNonneg where
  num : Nat
  den : Nat
  den_pos : 0 < den

def qLe (a b : QNonneg) : Prop :=
  a.num * b.den <= b.num * a.den

def qEq (a b : QNonneg) : Prop :=
  a.num * b.den = b.num * a.den

def qMul (a b : QNonneg) : QNonneg :=
  { num := a.num * b.num
    den := a.den * b.den
    den_pos := Nat.mul_pos a.den_pos b.den_pos }

/-- Canonical lattice-source dilation factor `(L^exp_two) * z_next / z_curr`
    (working in half-integer dimension units `exp_two = 2 * (4 - Delta_alpha)` so
    gluino `5`, bilinear `2`, supercurrent `1`, stress/defect `0` are exact `Nat`s)
    combined with physical retention `loss_keep / loss_den`. -/
def canonicalStepFactor
    (L_sq_root : Nat)
    (exp_two : Nat)
    (z_next z_curr : Nat) (hz : 0 < z_curr)
    (loss_keep loss_den : Nat) (hd : 0 < loss_den) : QNonneg :=
  { num := (L_sq_root ^ exp_two) * z_next * loss_keep
    den := z_curr * loss_den
    den_pos := Nat.mul_pos hz hd }

private theorem nat_mul_pow_local (a b n : Nat) : (a * b) ^ n = (a ^ n) * (b ^ n) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Nat.pow_succ, ih, Nat.pow_succ, Nat.pow_succ]
    simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

/-- Theorem 2 (Theorem 1 Part 3 cocycle):
    Across two consecutive RG steps with half-ratios `s1, s2` (`L_k = s_k^2`),
    wavefunction factors `z2 -> z1 -> z0`, and retention factors `k1/d1`, `k2/d2`,
    composing the two one-step canonical rescalings equals the telescoping product
    with combined ratio `(s1 * s2)^exp_two`, intermediate `z1` cancelled (`qEq`),
    and compounded retention `(k1 * k2) / (d1 * d2)`. -/
theorem canonical_rescaling_two_step_cocycle
    (s1 s2 exp_two z0 z1 z2 : Nat) (hz1 : 0 < z1) (hz2 : 0 < z2)
    (k1 d1 k2 d2 : Nat) (hd1 : 0 < d1) (hd2 : 0 < d2) :
    qEq
      (qMul
        (canonicalStepFactor s1 exp_two z1 z2 hz2 k1 d1 hd1)
        (canonicalStepFactor s2 exp_two z0 z1 hz1 k2 d2 hd2))
      (canonicalStepFactor (s1 * s2) exp_two
        z0 z2 hz2 (k1 * k2) (d1 * d2) (Nat.mul_pos hd1 hd2)) := by
  unfold qEq qMul canonicalStepFactor
  dsimp
  rw [nat_mul_pow_local s1 s2 exp_two]
  simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

#print axioms canonical_rescaling_two_step_cocycle

private theorem nat_pow_le_pow_of_le (a b d : Nat) (hab : a <= b) : a ^ d <= b ^ d := by
  induction d with
  | zero => simp
  | succ k ih =>
    rw [Nat.pow_succ, Nat.pow_succ]
    exact Nat.mul_le_mul ih hab

/-- Theorem 3 (Theorem 1 Eq. (4) global fixed-U submultiplicative shift admissibility):
    If `kappa_R * h_coarse + kappa_SF * rho_next <= h_shift` and
    `h_int + h_shift <= h_fine`, then for every exterior degree `d` up to and
    beyond lattice saturation, `(h_int + kappa_R * h_coarse + kappa_SF * rho_next)^d <= h_fine^d`. -/
theorem shift_substitution_budget_admissible
    (h_int h_shift h_fine kappa_R h_coarse kappa_SF rho_next d : Nat)
    (h_shift_adm : kappa_R * h_coarse + kappa_SF * rho_next <= h_shift)
    (h_split : h_int + h_shift <= h_fine) :
    (h_int + (kappa_R * h_coarse + kappa_SF * rho_next)) ^ d <= h_fine ^ d := by
  have hbase : h_int + (kappa_R * h_coarse + kappa_SF * rho_next) <= h_fine := by
    omega
  exact nat_pow_le_pow_of_le _ _ d hbase

#print axioms shift_substitution_budget_admissible

private theorem one_add_le_two_pow (m : Nat) : 1 + m <= 2 ^ m := by
  induction m with
  | zero => decide
  | succ k ih =>
    rw [Nat.pow_succ]
    have hpos : 1 <= 2 ^ k := by
      clear ih
      induction k with
      | zero => decide
      | succ j ihj =>
        rw [Nat.pow_succ]
        omega
    omega

/-- Theorem 3b (Theorem 1 Eq. (19) rooted polymer-jet `(1 + m)` re-rooting factor `2`):
    In the rooted polymer-jet norm Eq. (5), expanding `m` shifted open-word legs splits
    a root `z in X cup S(w_1) cup ... cup S(w_m)` into at most `1 + m` root-pinning
    branches (`z in X` or `z in S(w_r)`). Since `1 + m <= 2 ^ m` (`(1 + m) 2^{-m} <= 1`),
    the factor-`2` shift inequality `2 * (kappa_R_jet * h_coarse + kappa_SF_jet * rho_next) <= h_shift`
    pays all `1 + m` branches at every degree `m` (`(1 + m) * delta^m <= h_shift^m`) and
    satisfies `(h_int + 2 * delta)^d <= h_fine^d` whenever `h_int + h_shift <= h_fine`. -/
theorem rooted_shift_branch_budget_admissible
    (h_int h_shift h_fine kappa_R_jet h_coarse kappa_SF_jet rho_next m d : Nat)
    (h_rooted_adm : 2 * (kappa_R_jet * h_coarse + kappa_SF_jet * rho_next) <= h_shift)
    (h_split : h_int + h_shift <= h_fine) :
    1 + m <= 2 ^ m /\
    (1 + m) * ((kappa_R_jet * h_coarse + kappa_SF_jet * rho_next) ^ m) <= h_shift ^ m /\
    (h_int + 2 * (kappa_R_jet * h_coarse + kappa_SF_jet * rho_next)) ^ d <= h_fine ^ d := by
  let delta := kappa_R_jet * h_coarse + kappa_SF_jet * rho_next
  have hbranch : 1 + m <= 2 ^ m := one_add_le_two_pow m
  have h1 : (1 + m) * (delta ^ m) <= (2 ^ m) * (delta ^ m) :=
    Nat.mul_le_mul_right (delta ^ m) hbranch
  have h2 : (2 ^ m) * (delta ^ m) = (2 * delta) ^ m :=
    (nat_mul_pow_local 2 delta m).symm
  have h3 : (2 * delta) ^ m <= h_shift ^ m :=
    nat_pow_le_pow_of_le (2 * delta) h_shift m h_rooted_adm
  have hm_bound : (1 + m) * (delta ^ m) <= h_shift ^ m := by
    rw [h2] at h1
    exact Nat.le_trans h1 h3
  have hbase : h_int + 2 * delta <= h_fine := by omega
  have hd_bound : (h_int + 2 * delta) ^ d <= h_fine ^ d :=
    nat_pow_le_pow_of_le (h_int + 2 * delta) h_fine d hbase
  exact And.intro hbranch (And.intro hm_bound hd_bound)

#print axioms rooted_shift_branch_budget_admissible

/- Section 2: Conditional Denominator Subtraction and NC1 -/

/-- Unnormalized two-point weighted covariance numerator on a two-state conditional
    gauge fiber with positive weights `w1, w2`, log-density derivative values
    `ell1, ell2`, and fluctuation source observable `s1, s2`:
    `Z_cond^2 * Cov(ell, S) = (w1 + w2) * (w1*ell1*s1 + w2*ell2*s2) - (w1*ell1 + w2*ell2)*(w1*s1 + w2*s2)`. -/
def condCovNum (w1 w2 ell1 ell2 s1 s2 : Int) : Int :=
  (w1 + w2) * (w1 * ell1 * s1 + w2 * ell2 * s2)
    - (w1 * ell1 + w2 * ell2) * (w1 * s1 + w2 * s2)

/-- Unsubtracted numerator obtained when `-log Z_{k,cond}(V; 0)` is omitted:
    `Z_cond * E[ell * S]` scaled by `(w1 + w2)` for common denominator `(w1 + w2)^2`. -/
def unsubtractedMomentNum (w1 w2 ell1 ell2 s1 s2 : Int) : Int :=
  (w1 + w2) * (w1 * ell1 * s1 + w2 * ell2 * s2)

/-- Theorem 4 (Theorem 1 Eq. (24) conditional denominator cancellation):
    Adding any volume-extensive gauge-body constant `V_vol * c_bg` to `(ell1, ell2)`
    leaves `condCovNum` strictly invariant (`0` volume drift), because differentiating
    `-log Z_{k,cond}(V; 0)` cancels the disconnected extensive term identically. -/
theorem two_gas_denominator_cancels_volume_drift
    (w1 w2 ell1 ell2 s1 s2 V_vol c_bg : Int) :
    condCovNum w1 w2 (ell1 + V_vol * c_bg) (ell2 + V_vol * c_bg) s1 s2 =
      condCovNum w1 w2 ell1 ell2 s1 s2 := by
  unfold condCovNum
  have h1 :
      (w1 + w2) * (w1 * (ell1 + V_vol * c_bg) * s1 + w2 * (ell2 + V_vol * c_bg) * s2)
      = (w1 + w2) * (w1 * ell1 * s1 + w2 * ell2 * s2)
        + (w1 + w2) * (V_vol * c_bg) * (w1 * s1 + w2 * s2) := by
    simp [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm,
          Int.add_assoc, Int.add_comm, Int.add_left_comm]
  have h2 :
      (w1 * (ell1 + V_vol * c_bg) + w2 * (ell2 + V_vol * c_bg)) * (w1 * s1 + w2 * s2)
      = (w1 * ell1 + w2 * ell2) * (w1 * s1 + w2 * s2)
        + (w1 + w2) * (V_vol * c_bg) * (w1 * s1 + w2 * s2) := by
    simp [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm,
          Int.add_assoc, Int.add_comm, Int.add_left_comm]
  rw [h1, h2]
  omega

#print axioms two_gas_denominator_cancels_volume_drift

/-- Theorem 5 (Negative Control NC1 -- Omitted conditional denominator obstruction):
    Without the `-log Z_{k,cond}(V; 0)` subtraction, shifting `(ell1, ell2)` by an
    extensive body term `V_vol * c_bg` creates a nonzero error
    `(w1 + w2) * V_vol * c_bg * (w1 * s1 + w2 * s2)` that exceeds any fixed local
    bound `B` once `V_vol = B + 1` (whenever `w1 + w2 >= 1`, `c_bg >= 1`, `w1*s1 + w2*s2 >= 1`). -/
theorem nc1_omitted_denominator_obstruction
    (w1 w2 ell1 ell2 s1 s2 c_bg B : Int)
    (hw : 1 <= w1 + w2)
    (hc : 1 <= c_bg)
    (hs : 1 <= w1 * s1 + w2 * s2)
    (hB : 0 <= B) :
    unsubtractedMomentNum w1 w2 (ell1 + (B + 1) * c_bg) (ell2 + (B + 1) * c_bg) s1 s2
      - unsubtractedMomentNum w1 w2 ell1 ell2 s1 s2 > B := by
  unfold unsubtractedMomentNum
  have hdiff :
      (w1 + w2) * (w1 * (ell1 + (B + 1) * c_bg) * s1 + w2 * (ell2 + (B + 1) * c_bg) * s2)
        - (w1 + w2) * (w1 * ell1 * s1 + w2 * ell2 * s2)
      = ((w1 + w2) * c_bg * (w1 * s1 + w2 * s2)) * (B + 1) := by
    simp [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm,
          Int.add_assoc, Int.add_comm, Int.add_left_comm]
    omega
  rw [hdiff]
  have hprod1 : 1 <= (w1 + w2) * c_bg := by
    have := Int.mul_le_mul hw hc (by omega) (by omega)
    simpa using this
  have hprod2 : 1 <= (w1 + w2) * c_bg * (w1 * s1 + w2 * s2) := by
    have := Int.mul_le_mul hprod1 hs (by omega) (by omega)
    simpa using this
  have hmul : 1 * (B + 1) <= ((w1 + w2) * c_bg * (w1 * s1 + w2 * s2)) * (B + 1) :=
    Int.mul_le_mul_of_nonneg_right hprod2 (by omega)
  omega

#print axioms nc1_omitted_denominator_obstruction

/- Section 3: Repeated-Insertion Bilinear Collisions and NC2 -/

/-- Oriented 4-component Majorana Pfaffian `Pf(C * (mu * I_4 + t_s * I_4 + t_p * gamma_5)) / Pf(C)`
    in the project Majorana spin basis `C = sigma_1 tensor eps`, `gamma_5 = -sigma_1 tensor I_2`. -/
def orientedPfSpinor4 (mu t_s t_p : Int) : Int :=
  (mu + t_s) * (mu + t_s) - t_p * t_p

/-- Cleared-denominator cumulant expansion `8 * mu^2 * exp((1/2) Tr Log(I_4 + M^{-1} B_t))`
    retaining both the one-point tadpole `Tr(B_t) = 4 * t_s` and the negative fermionic
    repeated-insertion collision loop `-2 * Tr(B_t^2) = -8 * (t_s^2 + t_p^2)`. -/
def tadpolePlusCollisionScaled (mu t_s t_p : Int) : Int :=
  let tr1 := 4 * t_s
  let tr2 := 4 * (t_s * t_s + t_p * t_p)
  8 * mu * mu + 4 * mu * tr1 + tr1 * tr1 - 2 * tr2

/-- Theorem 6 (Proposition 3.1 exact repeated-insertion collision decomposition):
    On the 4-component Majorana spinor block, `8 * orientedPfSpinor4 mu t_s t_p`
    equals `8*mu^2 + 4*mu*Tr(B_t) + (Tr B_t)^2 - 2*Tr(B_t^2)` identically, where
    `-2*Tr(B_t^2)` is the negative fermionic bubble collision contact. -/
theorem repeated_insertion_bilinear_collision_exact (mu t_s t_p : Int) :
    8 * orientedPfSpinor4 mu t_s t_p = tadpolePlusCollisionScaled mu t_s t_p := by
  unfold orientedPfSpinor4 tadpolePlusCollisionScaled
  dsimp
  have h1 : (mu + t_s) * (mu + t_s) = mu * mu + 2 * (mu * t_s) + t_s * t_s := by
    have ha : (mu + t_s) * (mu + t_s) = mu * mu + mu * t_s + t_s * mu + t_s * t_s := by
      simp [Int.mul_add, Int.add_mul, Int.add_assoc, Int.add_comm, Int.add_left_comm]
    have hb : t_s * mu = mu * t_s := Int.mul_comm t_s mu
    omega
  rw [h1]
  have hleft :
      8 * (mu * mu + 2 * (mu * t_s) + t_s * t_s - t_p * t_p)
      = 8 * (mu * mu) + 16 * (mu * t_s) + 8 * (t_s * t_s) - 8 * (t_p * t_p) := by
    omega
  have hmu : 8 * mu * mu = 8 * (mu * mu) := by simp [Int.mul_assoc]
  have htr1 : 4 * mu * (4 * t_s) = 16 * (mu * t_s) := by
    have : 4 * mu * (4 * t_s) = (4 * 4) * (mu * t_s) := by
      simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega
  have htr1sq : (4 * t_s) * (4 * t_s) = 16 * (t_s * t_s) := by
    have : (4 * t_s) * (4 * t_s) = (4 * 4) * (t_s * t_s) := by
      simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega
  have htr2 : 2 * (4 * (t_s * t_s + t_p * t_p)) = 8 * (t_s * t_s) + 8 * (t_p * t_p) := by
    omega
  omega

#print axioms repeated_insertion_bilinear_collision_exact

/-- Theorem 7 (Negative Control NC2 -- Omitted collision contact obstruction):
    If the repeated-insertion collision trace `-2 * Tr(B_t^2)` is omitted (retaining
    only the exponentiated one-point tadpole `8*mu^2 + 4*mu*Tr(B_t) + (Tr B_t)^2`),
    the bilinear generating function is strictly wrong whenever `t_s^2 + t_p^2 > 0`. -/
theorem nc2_omitted_collision_contact_obstruction
    (mu t_s t_p : Int) (ht : t_s * t_s + t_p * t_p > 0) :
    Not (8 * orientedPfSpinor4 mu t_s t_p =
      8 * mu * mu + 4 * mu * (4 * t_s) + (4 * t_s) * (4 * t_s)) := by
  rw [repeated_insertion_bilinear_collision_exact]
  unfold tadpolePlusCollisionScaled
  dsimp
  intro heq
  omega

#print axioms nc2_omitted_collision_contact_obstruction

/- Section 4: Genuine 2-Generator Fine Grassmann Algebra, Berezin Pushforward, and NC3 -/

/-- Exact exterior polynomial in `G(eta_1, eta_2)` in the ordered basis `[1, eta_1, eta_2, eta_1 * eta_2]`. -/
structure EtaPoly where
  c0 : Int
  c1 : Int
  c2 : Int
  c12 : Int
  deriving DecidableEq, Repr

def etaZero : EtaPoly := { c0 := 0, c1 := 0, c2 := 0, c12 := 0 }
def etaOne : EtaPoly := { c0 := 1, c1 := 0, c2 := 0, c12 := 0 }

def etaAdd (p q : EtaPoly) : EtaPoly :=
  { c0 := p.c0 + q.c0
    c1 := p.c1 + q.c1
    c2 := p.c2 + q.c2
    c12 := p.c12 + q.c12 }

def etaNeg (p : EtaPoly) : EtaPoly :=
  { c0 := -p.c0
    c1 := -p.c1
    c2 := -p.c2
    c12 := -p.c12 }

def etaSub (p q : EtaPoly) : EtaPoly :=
  { c0 := p.c0 - q.c0
    c1 := p.c1 - q.c1
    c2 := p.c2 - q.c2
    c12 := p.c12 - q.c12 }

def etaScale (s : Int) (p : EtaPoly) : EtaPoly :=
  { c0 := s * p.c0
    c1 := s * p.c1
    c2 := s * p.c2
    c12 := s * p.c12 }

/-- Koszul parity involution `(-1)^|eta|` on `G(eta_1, eta_2)` (`+1` on even `1, eta_1*eta_2`,
    `-1` on odd `eta_1, eta_2`). -/
def etaParityConj (p : EtaPoly) : EtaPoly :=
  { c0 := p.c0
    c1 := -p.c1
    c2 := -p.c2
    c12 := p.c12 }

/-- Genuine Grassmann multiplication in `G(eta_1, eta_2)` (`eta_1 * eta_2 = - eta_2 * eta_1`). -/
def etaMul (p q : EtaPoly) : EtaPoly :=
  { c0 := p.c0 * q.c0
    c1 := p.c0 * q.c1 + p.c1 * q.c0
    c2 := p.c0 * q.c2 + p.c2 * q.c0
    c12 := p.c0 * q.c12 + p.c1 * q.c2 - p.c2 * q.c1 + p.c12 * q.c0 }

/-- Coarse Grassmann element in `G(eta_1, eta_2)[chi_1, chi_2]` with left-`eta` ordered
    basis `[1, chi_1, chi_2, chi_1 * chi_2]`. -/
structure CoarseElem where
  b0 : EtaPoly
  b1 : EtaPoly
  b2 : EtaPoly
  b12 : EtaPoly
  deriving DecidableEq, Repr

def coarseZero : CoarseElem :=
  { b0 := etaZero, b1 := etaZero, b2 := etaZero, b12 := etaZero }

def coarseOne : CoarseElem :=
  { b0 := etaOne, b1 := etaZero, b2 := etaZero, b12 := etaZero }

def coarseAdd (A B : CoarseElem) : CoarseElem :=
  { b0 := etaAdd A.b0 B.b0
    b1 := etaAdd A.b1 B.b1
    b2 := etaAdd A.b2 B.b2
    b12 := etaAdd A.b12 B.b12 }

def coarseNeg (A : CoarseElem) : CoarseElem :=
  { b0 := etaNeg A.b0
    b1 := etaNeg A.b1
    b2 := etaNeg A.b2
    b12 := etaNeg A.b12 }

def coarseSub (A B : CoarseElem) : CoarseElem :=
  { b0 := etaSub A.b0 B.b0
    b1 := etaSub A.b1 B.b1
    b2 := etaSub A.b2 B.b2
    b12 := etaSub A.b12 B.b12 }

def coarseScale (s : Int) (A : CoarseElem) : CoarseElem :=
  { b0 := etaScale s A.b0
    b1 := etaScale s A.b1
    b2 := etaScale s A.b2
    b12 := etaScale s A.b12 }

/-- Total Grassmann parity involution `(-1)^(|eta| + |chi|)` on `G(eta_1, eta_2)[chi_1, chi_2]`. -/
def coarseParityConj (A : CoarseElem) : CoarseElem :=
  { b0 := etaParityConj A.b0
    b1 := etaNeg (etaParityConj A.b1)
    b2 := etaNeg (etaParityConj A.b2)
    b12 := etaParityConj A.b12 }

/-- Genuine graded Grassmann multiplication in `G(eta_1, eta_2)[chi_1, chi_2]`,
    accounting for Koszul signs `chi_p * d = etaParityConj(d) * chi_p`. -/
def coarseMul (A B : CoarseElem) : CoarseElem :=
  { b0 := etaMul A.b0 B.b0
    b1 := etaAdd (etaMul A.b0 B.b1) (etaMul A.b1 (etaParityConj B.b0))
    b2 := etaAdd (etaMul A.b0 B.b2) (etaMul A.b2 (etaParityConj B.b0))
    b12 := etaAdd
      (etaAdd (etaMul A.b0 B.b12) (etaMul A.b12 B.b0))
      (etaSub (etaMul A.b1 (etaParityConj B.b2)) (etaMul A.b2 (etaParityConj B.b1))) }

/-- Oriented 2-generator coarse Berezin integral `int d_{C_2} chi = - coeff(chi_1 * chi_2)`. -/
def berezinIntCoarse (F : CoarseElem) : EtaPoly :=
  etaNeg F.b12

/-- Left Grassmann derivative `\overrightarrow{\partial} / \partial chi_1` on
    `b0 * 1 + b1 * chi_1 + b2 * chi_2 + b12 * chi_1 * chi_2` (moving past `b_k in G(eta)`). -/
def leftDerivChi1 (C : CoarseElem) : CoarseElem :=
  { b0 := etaParityConj C.b1
    b1 := etaZero
    b2 := etaParityConj C.b12
    b12 := etaZero }

/-- Left Grassmann derivative `\overrightarrow{\partial} / \partial chi_2` on
    `b0 * 1 + b1 * chi_1 + b2 * chi_2 + b12 * chi_1 * chi_2` (moving past `b_k` and `chi_1`). -/
def leftDerivChi2 (C : CoarseElem) : CoarseElem :=
  { b0 := etaParityConj C.b2
    b1 := etaNeg (etaParityConj C.b12)
    b2 := etaZero
    b12 := etaZero }

/-- Genuine 2-generator fine Grassmann algebra `G(eta_1, eta_2, chi_1, chi_2)[psi_1, psi_2]`
    in the ordered basis `[1, psi_1, psi_2, psi_1 * psi_2]` over graded `CoarseElem`. -/
structure FineElem where
  f0 : CoarseElem
  f1 : CoarseElem
  f2 : CoarseElem
  f12 : CoarseElem
  deriving DecidableEq, Repr

def fineZero : FineElem :=
  { f0 := coarseZero, f1 := coarseZero, f2 := coarseZero, f12 := coarseZero }

def fineOne : FineElem :=
  { f0 := coarseOne, f1 := coarseZero, f2 := coarseZero, f12 := coarseZero }

def fineAdd (X Y : FineElem) : FineElem :=
  { f0 := coarseAdd X.f0 Y.f0
    f1 := coarseAdd X.f1 Y.f1
    f2 := coarseAdd X.f2 Y.f2
    f12 := coarseAdd X.f12 Y.f12 }

def fineNeg (X : FineElem) : FineElem :=
  { f0 := coarseNeg X.f0
    f1 := coarseNeg X.f1
    f2 := coarseNeg X.f2
    f12 := coarseNeg X.f12 }

def fineSub (X Y : FineElem) : FineElem :=
  { f0 := coarseSub X.f0 Y.f0
    f1 := coarseSub X.f1 Y.f1
    f2 := coarseSub X.f2 Y.f2
    f12 := coarseSub X.f12 Y.f12 }

def fineScale (s : Int) (X : FineElem) : FineElem :=
  { f0 := coarseScale s X.f0
    f1 := coarseScale s X.f1
    f2 := coarseScale s X.f2
    f12 := coarseScale s X.f12 }

/-- Genuine graded Grassmann multiplication in `G(eta, chi)[psi_1, psi_2]`,
    accounting for Koszul signs `psi_i * C = coarseParityConj(C) * psi_i`. -/
def fineMul (X Y : FineElem) : FineElem :=
  { f0 := coarseMul X.f0 Y.f0
    f1 := coarseAdd (coarseMul X.f0 Y.f1) (coarseMul X.f1 (coarseParityConj Y.f0))
    f2 := coarseAdd (coarseMul X.f0 Y.f2) (coarseMul X.f2 (coarseParityConj Y.f0))
    f12 := coarseAdd
      (coarseAdd (coarseMul X.f0 Y.f12) (coarseMul X.f12 Y.f0))
      (coarseSub (coarseMul X.f1 (coarseParityConj Y.f2)) (coarseMul X.f2 (coarseParityConj Y.f1))) }

/-- Oriented 2-generator fine Berezin integral `int d_{C_2} psi = - coeff(psi_1 * psi_2)`. -/
def berezinIntFine (F : FineElem) : CoarseElem :=
  coarseNeg F.f12

/-- The 6 elementary Grassmann generators `(eta_1, eta_2, chi_1, chi_2, psi_1, psi_2)` inside `FineElem`. -/
def eta1Elem : FineElem :=
  { f0 := { b0 := { c0 := 0, c1 := 1, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
    f1 := coarseZero, f2 := coarseZero, f12 := coarseZero }

def eta2Elem : FineElem :=
  { f0 := { b0 := { c0 := 0, c1 := 0, c2 := 1, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
    f1 := coarseZero, f2 := coarseZero, f12 := coarseZero }

def chi1Elem : FineElem :=
  { f0 := { b0 := etaZero, b1 := etaOne, b2 := etaZero, b12 := etaZero }
    f1 := coarseZero, f2 := coarseZero, f12 := coarseZero }

def chi2Elem : FineElem :=
  { f0 := { b0 := etaZero, b1 := etaZero, b2 := etaOne, b12 := etaZero }
    f1 := coarseZero, f2 := coarseZero, f12 := coarseZero }

def psi1Elem : FineElem :=
  { f0 := coarseZero, f1 := coarseOne, f2 := coarseZero, f12 := coarseZero }

def psi2Elem : FineElem :=
  { f0 := coarseZero, f1 := coarseZero, f2 := coarseOne, f12 := coarseZero }

/-- Genuine fine Majorana blocking kernel (with constant normalization `c_inv` cleared):
    `K_blk(chi, psi) = exp(-c_inv * (chi_1 - q * psi_1) * (chi_2 - q * psi_2))`
    `= 1 - c_inv * (chi_1 - q * psi_1) * (chi_2 - q * psi_2)` (exact since `delta_1^2 = delta_2^2 = 0`). -/
def K_blk (c_inv q : Int) : FineElem :=
  let delta1 := fineSub chi1Elem (fineScale q psi1Elem)
  let delta2 := fineSub chi2Elem (fineScale q psi2Elem)
  fineSub fineOne (fineScale c_inv (fineMul delta1 delta2))

/-- Genuine fine Majorana source-generating density:
    `Z_f(psi; eta) = exp(-m * psi_1 * psi_2 + f * eta_1 * psi_1 + f * eta_2 * psi_2)`
    `= (1 - m * psi_1 * psi_2) * (1 + f * eta_1 * psi_1) * (1 + f * eta_2 * psi_2)`. -/
def Z_f (m f : Int) : FineElem :=
  fineMul
    (fineSub fineOne (fineScale m (fineMul psi1Elem psi2Elem)))
    (fineMul
      (fineAdd fineOne (fineScale f (fineMul eta1Elem psi1Elem)))
      (fineAdd fineOne (fineScale f (fineMul eta2Elem psi2Elem))))

/-- Complete fine Ward defect-and-contact operator `W_A(psi; eta)` for `A = diag(a1, a2)`:
    `-(a1 + a2) * m * psi_1 * psi_2 + f * a1 * eta_1 * psi_1 + f * a2 * eta_2 * psi_2 - (a1 + a2)`. -/
def W_A (m f a1 a2 : Int) : FineElem :=
  fineSub
    (fineAdd
      (fineScale (-(a1 + a2) * m) (fineMul psi1Elem psi2Elem))
      (fineAdd
        (fineScale (f * a1) (fineMul eta1Elem psi1Elem))
        (fineScale (f * a2) (fineMul eta2Elem psi2Elem))))
    (fineScale (a1 + a2) fineOne)

/-- Broken fine Ward operator `W_A_no_src` omitting the source-row contact `+eta^T F A psi`. -/
def W_A_no_src (m a1 a2 : Int) : FineElem :=
  fineSub
    (fineScale (-(a1 + a2) * m) (fineMul psi1Elem psi2Elem))
    (fineScale (a1 + a2) fineOne)

/-- Coarse-projected odd Ward currents `v_1 = q * a1 * psi_1` and `v_2 = q * a2 * psi_2`. -/
def v_1 (q a1 : Int) : FineElem := fineScale (q * a1) psi1Elem
def v_2 (q a2 : Int) : FineElem := fineScale (q * a2) psi2Elem

private theorem etaPoly_ext (p q : EtaPoly)
    (h0 : p.c0 = q.c0) (h1 : p.c1 = q.c1) (h2 : p.c2 = q.c2) (h12 : p.c12 = q.c12) :
    p = q := by
  cases p; cases q; dsimp at *; subst h0 h1 h2 h12; rfl

private theorem coarseElem_ext (A B : CoarseElem)
    (hb0 : A.b0 = B.b0) (hb1 : A.b1 = B.b1) (hb2 : A.b2 = B.b2) (hb12 : A.b12 = B.b12) :
    A = B := by
  cases A; cases B; dsimp at *; subst hb0 hb1 hb2 hb12; rfl

private theorem etaMul_zero_left (q : EtaPoly) : etaMul etaZero q = etaZero := by
  cases q; simp [etaMul, etaZero]

private theorem etaMul_zero_right (p : EtaPoly) : etaMul p etaZero = etaZero := by
  cases p; simp [etaMul, etaZero]

private theorem etaAdd_zero_left (q : EtaPoly) : etaAdd etaZero q = q := by
  cases q; simp [etaAdd, etaZero]

private theorem etaAdd_zero_right (p : EtaPoly) : etaAdd p etaZero = p := by
  cases p; simp [etaAdd, etaZero]

private theorem etaSub_zero_right (p : EtaPoly) : etaSub p etaZero = p := by
  cases p; simp [etaSub, etaZero]

private theorem etaNeg_zero : etaNeg etaZero = etaZero := rfl
private theorem etaParityConj_zero : etaParityConj etaZero = etaZero := rfl

private theorem coarseMul_zero_left (B : CoarseElem) : coarseMul coarseZero B = coarseZero := by
  cases B
  simp [coarseMul, coarseZero, etaMul_zero_left, etaAdd_zero_left, etaSub_zero_right]

private theorem coarseMul_zero_right (A : CoarseElem) : coarseMul A coarseZero = coarseZero := by
  cases A
  simp [coarseMul, coarseZero, etaParityConj_zero, etaMul_zero_right,
        etaAdd_zero_left, etaSub_zero_right]

private theorem coarseAdd_zero_left (B : CoarseElem) : coarseAdd coarseZero B = B := by
  cases B; simp [coarseAdd, coarseZero, etaAdd_zero_left]

private theorem coarseAdd_zero_right (A : CoarseElem) : coarseAdd A coarseZero = A := by
  cases A; simp [coarseAdd, coarseZero, etaAdd_zero_right]

private theorem coarseSub_zero_right (A : CoarseElem) : coarseSub A coarseZero = A := by
  cases A; simp [coarseSub, coarseZero, etaSub_zero_right]

private theorem coarseNeg_zero : coarseNeg coarseZero = coarseZero := rfl
private theorem coarseParityConj_zero : coarseParityConj coarseZero = coarseZero := rfl

/-- Exact coarse divergence element `- (leftDerivChi1 T_k[v_1] + leftDerivChi2 T_k[v_2])`. -/
def coarseCurrentDiv (c_inv q f a1 a2 : Int) : CoarseElem :=
  { b0 := { c0 := -((a1 + a2) * c_inv * (q * q)), c1 := 0, c2 := 0, c12 := 0 }
    b1 := { c0 := 0, c1 := -(a2 * c_inv * q * f), c2 := 0, c12 := 0 }
    b2 := { c0 := 0, c1 := 0, c2 := -(a1 * c_inv * q * f), c12 := 0 }
    b12 := etaZero }

private theorem psi12_eq :
    fineMul psi1Elem psi2Elem =
      { f0 := coarseZero, f1 := coarseZero, f2 := coarseZero, f12 := coarseOne } := rfl

private theorem eta1psi1_eq :
    fineMul eta1Elem psi1Elem =
      { f0 := coarseZero
        f1 := { b0 := { c0 := 0, c1 := 1, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f2 := coarseZero
        f12 := coarseZero } := rfl

private theorem eta2psi2_eq :
    fineMul eta2Elem psi2Elem =
      { f0 := coarseZero
        f1 := coarseZero
        f2 := { b0 := { c0 := 0, c1 := 0, c2 := 1, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f12 := coarseZero } := rfl

private theorem K_blk_flat (c_inv q : Int) :
    K_blk c_inv q =
      { f0 := { b0 := etaOne, b1 := etaZero, b2 := etaZero, b12 := { c0 := -c_inv, c1 := 0, c2 := 0, c12 := 0 } }
        f1 := { b0 := etaZero, b1 := etaZero, b2 := { c0 := -(c_inv * q), c1 := 0, c2 := 0, c12 := 0 }, b12 := etaZero }
        f2 := { b0 := etaZero, b1 := { c0 := c_inv * q, c1 := 0, c2 := 0, c12 := 0 }, b2 := etaZero, b12 := etaZero }
        f12 := { b0 := { c0 := -(c_inv * (q * q)), c1 := 0, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero } } := by
  unfold K_blk
  dsimp only [chi1Elem, chi2Elem, psi1Elem, psi2Elem, fineSub, fineScale, fineOne, fineZero,
    coarseSub, coarseScale, coarseOne, coarseZero, etaSub, etaScale, etaOne, etaZero]
  simp only [fineMul, coarseMul_zero_left, coarseMul_zero_right, coarseAdd_zero_left,
    coarseAdd_zero_right, coarseSub_zero_right, coarseNeg_zero, coarseParityConj_zero,
    coarseMul, coarseAdd, coarseSub, coarseNeg, coarseScale, coarseParityConj,
    etaMul_zero_left, etaMul_zero_right, etaAdd_zero_left, etaAdd_zero_right,
    etaSub_zero_right, etaNeg_zero, etaParityConj_zero,
    etaMul, etaAdd, etaSub, etaNeg, etaScale, etaParityConj, etaOne, etaZero,
    Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add, Int.sub_zero, Int.zero_sub,
    Int.neg_zero, Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg, Int.neg_neg]

private theorem Z_f_flat (m f : Int) :
    Z_f m f =
      { f0 := coarseOne
        f1 := { b0 := { c0 := 0, c1 := f, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f2 := { b0 := { c0 := 0, c1 := 0, c2 := f, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f12 := { b0 := { c0 := -m, c1 := 0, c2 := 0, c12 := -(f * f) }, b1 := etaZero, b2 := etaZero, b12 := etaZero } } := by
  unfold Z_f
  rw [psi12_eq, eta1psi1_eq, eta2psi2_eq]
  dsimp only [fineAdd, fineSub, fineScale, fineOne, fineZero,
    coarseAdd, coarseSub, coarseScale, coarseOne, coarseZero,
    etaAdd, etaSub, etaScale, etaOne, etaZero]
  simp only [fineMul, coarseMul_zero_left, coarseMul_zero_right, coarseAdd_zero_left,
    coarseAdd_zero_right, coarseSub_zero_right, coarseNeg_zero, coarseParityConj_zero,
    coarseMul, coarseAdd, coarseSub, coarseNeg, coarseParityConj,
    etaMul_zero_left, etaMul_zero_right, etaAdd_zero_left, etaAdd_zero_right,
    etaSub_zero_right, etaNeg_zero, etaParityConj_zero,
    etaMul, etaAdd, etaSub, etaNeg, etaParityConj, etaOne, etaZero,
    Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add, Int.sub_zero, Int.zero_sub,
    Int.neg_zero, Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg, Int.neg_neg]

private theorem W_A_flat (m f a1 a2 : Int) :
    W_A m f a1 a2 =
      { f0 := { b0 := { c0 := -(a1 + a2), c1 := 0, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f1 := { b0 := { c0 := 0, c1 := f * a1, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f2 := { b0 := { c0 := 0, c1 := 0, c2 := f * a2, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f12 := { b0 := { c0 := -((a1 + a2) * m), c1 := 0, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero } } := by
  unfold W_A
  rw [psi12_eq, eta1psi1_eq, eta2psi2_eq]
  simp only [fineAdd, fineSub, fineScale, fineOne, fineZero,
    coarseAdd_zero_left, coarseAdd_zero_right, coarseSub_zero_right,
    coarseAdd, coarseSub, coarseScale, coarseOne, coarseZero,
    etaAdd, etaSub, etaScale, etaOne, etaZero,
    Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add, Int.sub_zero, Int.zero_sub,
    Int.mul_one, Int.neg_mul]

private theorem unblocked_fine_ward_zero (m f a1 a2 : Int) :
    berezinIntFine (fineMul (W_A m f a1 a2) (Z_f m f)) = coarseZero := by
  rw [W_A_flat, Z_f_flat]
  dsimp only [berezinIntFine, fineMul,
    coarseMul, coarseAdd, coarseSub, coarseNeg, coarseParityConj, coarseOne, coarseZero,
    etaMul, etaAdd, etaSub, etaNeg, etaParityConj, etaOne, etaZero]
  apply coarseElem_ext <;> apply etaPoly_ext <;> (
    dsimp
    simp only [Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add,
      Int.sub_zero, Int.zero_sub, Int.neg_zero, Int.one_mul, Int.mul_one]
    try simp [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.neg_add, Int.neg_mul,
              Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm,
              Int.add_assoc, Int.add_comm, Int.add_left_comm]
    try omega)

private theorem fineElem_ext (X Y : FineElem)
    (hf0 : X.f0 = Y.f0) (hf1 : X.f1 = Y.f1) (hf2 : X.f2 = Y.f2) (hf12 : X.f12 = Y.f12) :
    X = Y := by
  cases X; cases Y; dsimp at *; subst hf0 hf1 hf2 hf12; rfl

private theorem WZ_flat (m f a1 a2 : Int) :
    fineMul (W_A m f a1 a2) (Z_f m f) =
      { f0 := { b0 := { c0 := -(a1 + a2), c1 := 0, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f1 := { b0 := { c0 := 0, c1 := -(a2 * f), c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f2 := { b0 := { c0 := 0, c1 := 0, c2 := -(a1 * f), c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f12 := coarseZero } := by
  rw [W_A_flat, Z_f_flat]
  dsimp only [fineMul,
    coarseMul, coarseAdd, coarseSub, coarseNeg, coarseParityConj, coarseOne, coarseZero,
    etaMul, etaAdd, etaSub, etaNeg, etaParityConj, etaOne, etaZero]
  apply fineElem_ext <;> apply coarseElem_ext <;> apply etaPoly_ext <;> (
    dsimp
    simp only [Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add,
      Int.sub_zero, Int.zero_sub, Int.neg_zero, Int.one_mul, Int.mul_one]
    try simp [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.neg_add, Int.neg_mul,
              Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm,
              Int.add_assoc, Int.add_comm, Int.add_left_comm]
    try omega)

private theorem pushed_ward_eq_coarseCurrentDiv (c_inv q f m a1 a2 : Int) :
    berezinIntFine (fineMul (K_blk c_inv q) (fineMul (W_A m f a1 a2) (Z_f m f))) =
      coarseCurrentDiv c_inv q f a1 a2 := by
  rw [K_blk_flat, WZ_flat]
  dsimp only [berezinIntFine, coarseCurrentDiv, fineMul,
    coarseMul, coarseAdd, coarseSub, coarseNeg, coarseParityConj, coarseOne, coarseZero,
    etaMul, etaAdd, etaSub, etaNeg, etaParityConj, etaOne, etaZero]
  apply coarseElem_ext <;> apply etaPoly_ext <;> (
    dsimp
    simp only [Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add,
      Int.sub_zero, Int.zero_sub, Int.neg_zero, Int.one_mul, Int.mul_one]
    try simp [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.neg_add, Int.neg_mul,
              Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm,
              Int.add_assoc, Int.add_comm, Int.add_left_comm]
    try omega)

private theorem v1Z_flat (q f m a1 : Int) :
    fineMul (v_1 q a1) (Z_f m f) =
      { f0 := coarseZero
        f1 := { b0 := { c0 := q * a1, c1 := 0, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f2 := coarseZero
        f12 := { b0 := { c0 := 0, c1 := 0, c2 := -(q * a1 * f), c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero } } := by
  unfold v_1
  rw [Z_f_flat]
  dsimp only [psi1Elem, fineScale, fineMul,
    coarseScale, coarseMul, coarseAdd, coarseSub, coarseNeg, coarseParityConj, coarseOne, coarseZero,
    etaScale, etaMul, etaAdd, etaSub, etaNeg, etaParityConj, etaOne, etaZero]
  apply fineElem_ext <;> apply coarseElem_ext <;> apply etaPoly_ext <;> (
    dsimp
    simp only [Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add,
      Int.sub_zero, Int.zero_sub, Int.neg_zero, Int.one_mul, Int.mul_one]
    try simp [Int.neg_mul, Int.mul_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm])

private theorem v2Z_flat (q f m a2 : Int) :
    fineMul (v_2 q a2) (Z_f m f) =
      { f0 := coarseZero
        f1 := coarseZero
        f2 := { b0 := { c0 := q * a2, c1 := 0, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero }
        f12 := { b0 := { c0 := 0, c1 := q * a2 * f, c2 := 0, c12 := 0 }, b1 := etaZero, b2 := etaZero, b12 := etaZero } } := by
  unfold v_2
  rw [Z_f_flat]
  dsimp only [psi2Elem, fineScale, fineMul,
    coarseScale, coarseMul, coarseAdd, coarseSub, coarseNeg, coarseParityConj, coarseOne, coarseZero,
    etaScale, etaMul, etaAdd, etaSub, etaNeg, etaParityConj, etaOne, etaZero]
  apply fineElem_ext <;> apply coarseElem_ext <;> apply etaPoly_ext <;> (
    dsimp
    simp only [Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add,
      Int.sub_zero, Int.zero_sub, Int.neg_zero, Int.one_mul, Int.mul_one]
    try simp [Int.neg_mul, Int.mul_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm])

private theorem neg_div_currents_eq_coarseCurrentDiv (c_inv q f m a1 a2 : Int) :
    coarseNeg (coarseAdd
      (leftDerivChi1 (berezinIntFine (fineMul (K_blk c_inv q) (fineMul (v_1 q a1) (Z_f m f)))))
      (leftDerivChi2 (berezinIntFine (fineMul (K_blk c_inv q) (fineMul (v_2 q a2) (Z_f m f)))))) =
      coarseCurrentDiv c_inv q f a1 a2 := by
  rw [K_blk_flat, v1Z_flat, v2Z_flat]
  dsimp only [berezinIntFine, leftDerivChi1, leftDerivChi2, coarseCurrentDiv, fineMul,
    coarseMul, coarseAdd, coarseSub, coarseNeg, coarseParityConj, coarseOne, coarseZero,
    etaMul, etaAdd, etaSub, etaNeg, etaParityConj, etaOne, etaZero]
  apply coarseElem_ext <;> apply etaPoly_ext <;> first
    | rfl
    | (dsimp
       try simp only [Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add,
         Int.sub_zero, Int.zero_sub, Int.neg_zero, Int.one_mul, Int.mul_one]
       try simp [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.neg_add, Int.neg_mul,
                 Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm,
                 Int.add_assoc, Int.add_comm, Int.add_left_comm])

/-- Theorem 8 (Theorem 2 Eqs. (37) and (39) from genuine fine Berezin integration):
    For all `(c_inv, q, f, m, a1, a2)`:
    1. The unblocked fine Berezin integral `berezinIntFine (fineMul W_A Z_f)` vanishes identically;
    2. At EVERY retained coarse `chi`, the blocked pushforward
       `berezinIntFine (fineMul K_blk (fineMul W_A Z_f))` equals the exact coarse
       Grassmann divergence `- (leftDerivChi1 T_k[v_1] + leftDerivChi2 T_k[v_2])`
       (with genuine cancellation of `m` inside `fineMul`);
    3. Its coarse Berezin integral vanishes identically across all exterior degrees of `eta`. -/
theorem berezin_ward_pushforward_divergence_zero
    (c_inv q f m a1 a2 : Int) :
    berezinIntFine (fineMul (W_A m f a1 a2) (Z_f m f)) = coarseZero /\
    berezinIntFine (fineMul (K_blk c_inv q) (fineMul (W_A m f a1 a2) (Z_f m f))) =
      coarseNeg (coarseAdd
        (leftDerivChi1 (berezinIntFine (fineMul (K_blk c_inv q) (fineMul (v_1 q a1) (Z_f m f)))))
        (leftDerivChi2 (berezinIntFine (fineMul (K_blk c_inv q) (fineMul (v_2 q a2) (Z_f m f)))))) /\
    berezinIntCoarse
      (berezinIntFine (fineMul (K_blk c_inv q) (fineMul (W_A m f a1 a2) (Z_f m f)))) = etaZero := by
  refine And.intro (unblocked_fine_ward_zero m f a1 a2) (And.intro ?_ ?_)
  . rw [pushed_ward_eq_coarseCurrentDiv, neg_div_currents_eq_coarseCurrentDiv]
  . rw [pushed_ward_eq_coarseCurrentDiv]
    rfl

#print axioms berezin_ward_pushforward_divergence_zero

/-- Theorem 9 (Negative Control NC3 -- Omitted source-contact Ward obstruction from `FineElem`):
    When `+eta^T F A psi` is omitted (`W_A_no_src`), pushing forward through `K_blk * (...) * Z_f`:
    (A) For traceful `a1 = a2 = a != 0`, the coarse Berezin integral fails at `eta_1 * eta_2`
        (`= -2 * a * c_inv * f^2 != 0`);
    (B) For traceless axial `a1 = a, a2 = -a`, the spectator contact `.b1.c1` collapses to `0`
        instead of the exact contact `a * c_inv * q * f != 0`. -/
theorem nc3_omitted_source_contact_ward_obstruction
    (c_inv q f m a : Int)
    (hc : Not (c_inv = 0)) (hq : Not (q = 0)) (hf : Not (f = 0)) (ha : Not (a = 0)) :
    Not ((berezinIntCoarse
      (berezinIntFine (fineMul (K_blk c_inv q) (fineMul (W_A_no_src m a a) (Z_f m f))))).c12 = 0) /\
    Not ((berezinIntFine (fineMul (K_blk c_inv q) (fineMul (W_A_no_src m a (-a)) (Z_f m f)))).b1.c1 =
      (berezinIntFine (fineMul (K_blk c_inv q) (fineMul (W_A m f a (-a)) (Z_f m f)))).b1.c1) := by
  constructor
  . intro hzero
    have hval :
        (berezinIntCoarse
          (berezinIntFine (fineMul (K_blk c_inv q) (fineMul (W_A_no_src m a a) (Z_f m f))))).c12 =
        -(2 * a * c_inv * f * f) := by
      simp only [berezinIntCoarse, berezinIntFine, K_blk, W_A_no_src, Z_f,
        fineMul, fineAdd, fineSub, fineNeg, fineScale, fineOne, fineZero,
        psi1Elem, psi2Elem, chi1Elem, chi2Elem, eta1Elem, eta2Elem,
        coarseMul, coarseAdd, coarseSub, coarseNeg, coarseScale, coarseParityConj,
        coarseOne, coarseZero, etaMul, etaAdd, etaSub, etaNeg, etaScale, etaParityConj,
        etaOne, etaZero, Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add,
        Int.sub_zero, Int.zero_sub, Int.neg_zero, Int.one_mul, Int.mul_one]
      have h2a : a + a = 2 * a := by omega
      simp [h2a, Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.neg_add, Int.neg_mul,
            Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm,
            Int.add_assoc, Int.add_comm, Int.add_left_comm]
    rw [hval] at hzero
    have hprod : 2 * a * c_inv * f * f = 0 := by omega
    rcases Int.mul_eq_zero.mp hprod with h1 | hf2
    . rcases Int.mul_eq_zero.mp h1 with h2 | hf1
      . rcases Int.mul_eq_zero.mp h2 with h3 | hc1
        . rcases Int.mul_eq_zero.mp h3 with htwo | ha0
          . omega
          . exact ha ha0
        . exact hc hc1
      . exact hf hf1
    . exact hf hf2
  . intro heq
    have hleft :
        (berezinIntFine (fineMul (K_blk c_inv q) (fineMul (W_A_no_src m a (-a)) (Z_f m f)))).b1.c1 = 0 := by
      simp only [berezinIntFine, K_blk, W_A_no_src, Z_f,
        fineMul, fineAdd, fineSub, fineNeg, fineScale, fineOne, fineZero,
        psi1Elem, psi2Elem, chi1Elem, chi2Elem, eta1Elem, eta2Elem,
        coarseMul, coarseAdd, coarseSub, coarseNeg, coarseScale, coarseParityConj,
        coarseOne, coarseZero, etaMul, etaAdd, etaSub, etaNeg, etaScale, etaParityConj,
        etaOne, etaZero, Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add,
        Int.sub_zero, Int.zero_sub, Int.neg_zero, Int.one_mul, Int.mul_one]
      have hz : a + -a = 0 := by omega
      simp [hz]
    have hright :
        (berezinIntFine (fineMul (K_blk c_inv q) (fineMul (W_A m f a (-a)) (Z_f m f)))).b1.c1 =
        a * c_inv * q * f := by
      simp only [berezinIntFine, K_blk, W_A, Z_f,
        fineMul, fineAdd, fineSub, fineNeg, fineScale, fineOne, fineZero,
        psi1Elem, psi2Elem, chi1Elem, chi2Elem, eta1Elem, eta2Elem,
        coarseMul, coarseAdd, coarseSub, coarseNeg, coarseScale, coarseParityConj,
        coarseOne, coarseZero, etaMul, etaAdd, etaSub, etaNeg, etaScale, etaParityConj,
        etaOne, etaZero, Int.zero_mul, Int.mul_zero, Int.add_zero, Int.zero_add,
        Int.sub_zero, Int.zero_sub, Int.neg_zero, Int.one_mul, Int.mul_one]
      have hz : a + -a = 0 := by omega
      simp [hz, Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.neg_add, Int.neg_mul,
            Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm,
            Int.add_assoc, Int.add_comm, Int.add_left_comm]
    rw [hleft, hright] at heq
    rcases Int.mul_eq_zero.mp heq.symm with h1 | hf1
    . rcases Int.mul_eq_zero.mp h1 with h2 | hq1
      . rcases Int.mul_eq_zero.mp h2 with ha0 | hc1
        . exact ha ha0
        . exact hc hc1
      . exact hq hq1
    . exact hf hf1

#print axioms nc3_omitted_source_contact_ward_obstruction

/- Section 5: All-Degree Grassmann Saturation Majorant and Volume Growth -/

/-- Partial geometric sum `1 + x + ... + x^R`. -/
def geomSum (x : Nat) : Nat -> Nat
  | 0 => 1
  | r + 1 => geomSum x r + x ^ (r + 1)

/-- Weighted degree-norm sum `\sum_{r=0}^R c(r) * rho_sq^r`. -/
def saturatedDegreeSum (c : Nat -> Nat) (rho_sq : Nat) : Nat -> Nat
  | 0 => c 0
  | r + 1 => saturatedDegreeSum c rho_sq r + c (r + 1) * (rho_sq ^ (r + 1))

/-- Theorem 10 (Theorem 3A all-degree saturation Gram majorant + extensive top degree):
    (a) If every even-degree exterior coefficient `c r` (`0 <= r <= 6 * V_sites`) obeys
        the Gram-Pfaffian bound `c r <= gamma_inv ^ r`, then the full untruncated
        saturated exterior polynomial norm up to `2 * r_max = 12 * V_sites` satisfies
        `saturatedDegreeSum c rho_sq (6 * V_sites) <= geomSum (gamma_inv * rho_sq) (6 * V_sites)`.
    (b) Conversely, for `gamma_inv >= 2`, the top-degree saturation bound
        `gamma_inv ^ (6 * V_sites)` grows strictly with `V_sites`, proving that
        fixed-volume top-degree saturation is NOT volume-independent ("cutoff-uniform"). -/
theorem all_degree_saturation_gram_majorant
    (c : Nat -> Nat) (gamma_inv rho_sq V_sites : Nat)
    (h_gram : forall r, r <= 6 * V_sites -> c r <= gamma_inv ^ r) :
    saturatedDegreeSum c rho_sq (6 * V_sites)
      <= geomSum (gamma_inv * rho_sq) (6 * V_sites) /\
    (2 <= gamma_inv ->
      gamma_inv ^ (6 * V_sites) < gamma_inv ^ (6 * (V_sites + 1))) := by
  have hbound : forall R, R <= 6 * V_sites ->
      saturatedDegreeSum c rho_sq R <= geomSum (gamma_inv * rho_sq) R := by
    intro R hR
    induction R with
    | zero =>
      simp only [saturatedDegreeSum, geomSum]
      have h0 := h_gram 0 (by omega)
      simpa using h0
    | succ k ih =>
      simp only [saturatedDegreeSum, geomSum]
      have ihk := ih (by omega)
      have hk1 := h_gram (k + 1) hR
      have hterm : c (k + 1) * (rho_sq ^ (k + 1)) <= (gamma_inv * rho_sq) ^ (k + 1) := by
        rw [nat_mul_pow_local gamma_inv rho_sq (k + 1)]
        exact Nat.mul_le_mul_right (rho_sq ^ (k + 1)) hk1
      omega
  apply And.intro (hbound (6 * V_sites) (Nat.le_refl _))
  intro hg2
  have hpos : 0 < gamma_inv ^ (6 * V_sites) := by
    have hbase : 0 < gamma_inv := by omega
    clear h_gram hbound
    induction (6 * V_sites) with
    | zero => simp
    | succ m ihm =>
      rw [Nat.pow_succ]
      exact Nat.mul_pos ihm hbase
  have hexp : 6 * (V_sites + 1) = 6 * V_sites + 6 := by omega
  rw [hexp, Nat.pow_add]
  have hp6 : 2 <= gamma_inv ^ 6 := by
    have h2pow : 2 ^ 6 <= gamma_inv ^ 6 := nat_pow_le_pow_of_le 2 gamma_inv 6 hg2
    omega
  have hmul : gamma_inv ^ (6 * V_sites) * 2 <= gamma_inv ^ (6 * V_sites) * (gamma_inv ^ 6) :=
    Nat.mul_le_mul_left _ hp6
  omega

#print axioms all_degree_saturation_gram_majorant

/- Section 6: Division-Free Schur Zero-Mode Transfer, Near-Zero Quartets and NC4 -/

def pfPhysQuartet (eps : Int) : Int := eps * eps
def pfFlucQuartetScaled (L c_inv eps : Int) : Int := (L * eps + c_inv) * (L * eps + c_inv)
def pfCoarseQuartetNumer (L c_inv eps : Int) : Int := (L * c_inv * eps) * (L * c_inv * eps)

/-- Theorem 11 (Theorem 3B Eqs. (45)--(47) division-free Schur-Pfaffian zero-mode transfer):
    For every `L >= 1`, `c_inv >= 1`, and every `eps >= 0` (including exact zero mode `eps = 0`):
    1. The lifted fluctuation quartet Pfaffian is strictly positive (`>= 1`);
    2. The cleared-denominator Schur factorization holds identically without division by `eps`;
    3. `pfPhysQuartet eps = 0 <-> pfCoarseQuartetNumer L c_inv eps = 0`. -/
theorem division_free_schur_pfaffian_transfer
    (L c_inv eps : Int) (hL : 1 <= L) (hc : 1 <= c_inv) (heps : 0 <= eps) :
    1 <= pfFlucQuartetScaled L c_inv eps /\
    (L * c_inv) * (L * c_inv) * pfPhysQuartet eps * pfFlucQuartetScaled L c_inv eps =
      pfFlucQuartetScaled L c_inv eps * pfCoarseQuartetNumer L c_inv eps /\
    (pfPhysQuartet eps = 0 <-> pfCoarseQuartetNumer L c_inv eps = 0) := by
  unfold pfPhysQuartet pfFlucQuartetScaled pfCoarseQuartetNumer
  have hLeps : 0 <= L * eps := Int.mul_nonneg (by omega) heps
  have hbase : 1 <= L * eps + c_inv := by omega
  have hfluc : 1 <= (L * eps + c_inv) * (L * eps + c_inv) := by
    have := Int.mul_le_mul hbase hbase (by omega) (by omega)
    simpa using this
  apply And.intro hfluc
  apply And.intro
  . simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  . constructor
    . intro h0
      rcases Int.mul_eq_zero.mp h0 with he | he
      . subst he; simp
      . subst he; simp
    . intro h0
      rcases Int.mul_eq_zero.mp h0 with h1 | h1
      . rcases Int.mul_eq_zero.mp h1 with h2 | he
        . rcases Int.mul_eq_zero.mp h2 with hL0 | hc0
          . omega
          . omega
        . subst he; simp
      . rcases Int.mul_eq_zero.mp h1 with h2 | he
        . rcases Int.mul_eq_zero.mp h2 with hL0 | hc0
          . omega
          . omega
        . subst he; simp

#print axioms division_free_schur_pfaffian_transfer

/-- Pure-core fuel-guarded integer Pfaffian evaluator `pfInt` on skew matrices. -/
def pfInt (m : Nat -> Nat -> Int) : Nat -> List Nat -> Int
  | _, [] => 1
  | 0, _ :: _ => 0
  | fuel + 1, i :: js =>
    let rec loop (idx : Nat) (rem : List Nat) : Int :=
      match rem with
      | [] => 0
      | j :: rest =>
        let sign : Int := if idx % 2 = 0 then 1 else -1
        let term := sign * m i j * pfInt m fuel (js.eraseIdx idx)
        term + loop (idx + 1) rest
    loop 0 js

/-- Explicit 6x6 bordered skew matrix `borderedQuartet eps g_reg f_src`:
    4-component Majorana mode pair (near-zero block `(0,1)` with parameter `eps`,
    gapped block `(2,3)` with gap `g_reg`, plus 2 external odd source rows `(4,5)`
    coupling with strength `f_src` to `(0,1)`). -/
def borderedQuartet (eps g_reg f_src : Int) (i j : Nat) : Int :=
  if i = 0 && j = 1 then eps
  else if i = 1 && j = 0 then -eps
  else if i = 2 && j = 3 then g_reg
  else if i = 3 && j = 2 then -g_reg
  else if i = 0 && j = 4 then f_src
  else if i = 4 && j = 0 then -f_src
  else if i = 1 && j = 5 then f_src
  else if i = 5 && j = 1 then -f_src
  else 0

/-- Theorem 12 (Theorem 3B Eq. (48) near-zero quartet cofactor smoothness):
    For EVERY `eps, g_reg, f_src : Int`:
    1. The unsourced physical Pfaffian on `[0,1,2,3]` equals `eps * g_reg`, vanishing at `eps = 0`;
    2. The 2-source saturated Berezin cofactor Pfaffian on `[0,1,2,3,4,5]` equals
       `-(g_reg * f_src * f_src)`, independent of `eps` and smooth through `eps = 0`. -/
theorem near_zero_quartet_cofactor_smooth_at_zero
    (eps g_reg f_src : Int) :
    pfInt (borderedQuartet eps g_reg f_src) 2 [0, 1, 2, 3] = eps * g_reg /\
    pfInt (borderedQuartet 0 g_reg f_src) 2 [0, 1, 2, 3] = 0 /\
    pfInt (borderedQuartet eps g_reg f_src) 3 [0, 1, 2, 3, 4, 5] = -(g_reg * f_src * f_src) := by
  apply And.intro
  . simp [pfInt, pfInt.loop, borderedQuartet, List.eraseIdx]
  . apply And.intro
    . simp [pfInt, pfInt.loop, borderedQuartet, List.eraseIdx]
    . simp [pfInt, pfInt.loop, borderedQuartet, List.eraseIdx,
            Int.neg_mul, Int.mul_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]

#print axioms near_zero_quartet_cofactor_smooth_at_zero

/-- Theorem 13 (Negative Control NC4 -- Naive physical-inverse propagator blow-up vs bounded Schur):
    For any prescribed bound `K : Nat` and source scale `f_sq >= 1`:
    1. At near-zero mode `eps = 1 / (K + 1) > 0`, naive physical inverse `f_sq / eps = f_sq * (K + 1) > K`;
    2. For ALL nonnegative `eps_num / eps_den >= 0` (including `eps_num = 0`), the lifted
       fluctuation Schur contact `f_sq / (eps + gamma)` (`gamma = g_num / g_den > 0`) is
       uniformly bounded by `f_sq / gamma = (f_sq * g_den) / g_num`. -/
theorem nc4_naive_physical_inverse_blowup
    (K f_sq g_num g_den : Nat)
    (hf : 1 <= f_sq) (hg_num : 1 <= g_num) :
    K < f_sq * (K + 1) /\
    (forall (eps_num eps_den : Nat) (he_den : 0 < eps_den),
      qLe
        { num := f_sq * eps_den * g_den
          den := eps_num * g_den + eps_den * g_num
          den_pos := by
            have : 0 < eps_den * g_num := Nat.mul_pos he_den (by omega)
            omega }
        { num := f_sq * g_den
          den := g_num
          den_pos := by omega }) := by
  constructor
  . have h1 : 1 * (K + 1) <= f_sq * (K + 1) := Nat.mul_le_mul_right (K + 1) hf
    omega
  . intro eps_num eps_den _he_den
    unfold qLe
    dsimp
    rw [Nat.mul_add]
    have heq :
        f_sq * eps_den * g_den * g_num = f_sq * g_den * (eps_den * g_num) := by
      simp [Nat.mul_assoc, Nat.mul_comm, Int.mul_left_comm, Nat.mul_left_comm]
    omega

#print axioms nc4_naive_physical_inverse_blowup

/- Section 7: Cofactor-Weighted Low-Mode Interface Criterion for `cliff40-19` (#153) -/

/-- Theorem 14 (Theorem 3C two-clause terminal interface criterion for `cliff40-19` / `#153`):
    Under Clause `(L1)` (`W_good >= delta_plus`, `-delta_minus <= W_bad`, `delta_minus < delta_plus`)
    and Clause `(L2)` (`abs_Delta_src * lambda_den <= lambda_num * K_cof`,
    `2 * lambda_num * K_cof <= (delta_plus - delta_minus) * lambda_den`),
    `Z_phys = W_good + W_bad >= delta_plus - delta_minus > 0` and `2 * abs_Delta_src <= Z_phys`. -/
theorem weighted_low_mode_cofactor_interface_criterion
    (W_good W_bad delta_plus delta_minus abs_Delta_src lambda_num lambda_den K_cof : Int)
    (h_good : delta_plus <= W_good)
    (h_bad_lo : -delta_minus <= W_bad)
    (h_screen : delta_minus < delta_plus)
    (h_lam_den : 0 < lambda_den)
    (h_cof_env : abs_Delta_src * lambda_den <= lambda_num * K_cof)
    (h_radius : 2 * lambda_num * K_cof <= (delta_plus - delta_minus) * lambda_den) :
    let Z_phys := W_good + W_bad
    delta_plus - delta_minus <= Z_phys /\
    0 < Z_phys /\
    2 * abs_Delta_src <= Z_phys := by
  dsimp
  have hZ : delta_plus - delta_minus <= W_good + W_bad := by omega
  have hZ_pos : 0 < W_good + W_bad := by omega
  have hscaled : (2 * abs_Delta_src) * lambda_den <= (W_good + W_bad) * lambda_den := by
    have h1 : (2 * abs_Delta_src) * lambda_den = 2 * (abs_Delta_src * lambda_den) := by
      simp [Int.mul_assoc]
    have h2 : 2 * (abs_Delta_src * lambda_den) <= 2 * (lambda_num * K_cof) :=
      Int.mul_le_mul_of_nonneg_left h_cof_env (by omega)
    have h3 : 2 * (lambda_num * K_cof) = 2 * lambda_num * K_cof := by
      simp [Int.mul_assoc]
    have h4 : (delta_plus - delta_minus) * lambda_den <= (W_good + W_bad) * lambda_den :=
      Int.mul_le_mul_of_nonneg_right hZ (by omega)
    omega
  have hfinal : 2 * abs_Delta_src <= W_good + W_bad := by
    by_cases hle : 2 * abs_Delta_src <= W_good + W_bad
    . exact hle
    . have hgt : W_good + W_bad + 1 <= 2 * abs_Delta_src := by omega
      have hmul : (W_good + W_bad + 1) * lambda_den <= (2 * abs_Delta_src) * lambda_den :=
        Int.mul_le_mul_of_nonneg_right hgt (by omega)
      have hexp : (W_good + W_bad + 1) * lambda_den = (W_good + W_bad) * lambda_den + lambda_den := by
        simp [Int.add_mul]
      omega
  exact And.intro hZ (And.intro hZ_pos hfinal)

#print axioms weighted_low_mode_cofactor_interface_criterion

end Cliff40_11

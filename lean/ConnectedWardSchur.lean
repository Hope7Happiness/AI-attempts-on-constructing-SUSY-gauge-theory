import Lean
import NovemberMassShooting

/-!
# X2a Connected Ward-Schur Slope, Ward-Sigma Contact Cancellation, and Root Sign Gate

Kernel-checked exact rational (`QRat`, with proof-gated division `qdiv a b hb`) foundations
for Gate `X2a` of four-dimensional `N = 1` `SU(2)` Wilson-Majorana SYM
(companion open-PR research notes `PR #268`, pinned at commit `91029a50`, not yet merged
into `main`:
`n1/research/openai_november_reproduction_20261201/ward_mass/x2a_connected_ward_schur.md`
Sections 1-3, lines 1-81, and
`n1/research/openai_november_reproduction_20261201/ward_mass/verify_x2a_connected_ward_schur.py`
lines 18-49; upstream marked-contact and calibration context in `OpenAI-QCD-20261104`
`53f81ca`, `proof/YM/Massive/Target/Calibration.lean:98-105, 167-171`, and
`yang-mills-group/QCD` commit `9b2971888b9d525431bdb398ae2cb3ac33bf28e5`,
`docs/mass-current-normalization.md:9-55`):

1. Frozen physical zero-mean residual and connected cumulant vacuum-mean invariance
   (`x2a_connected_ward_schur.md` Section 1 Eq. (1), lines 7-28, 33):
   - When `W = det2(c, d) > 0` with `F = 2 P / W` and `T = 2 D / W`, the integrated
     frozen residual `R_vec = 2 * tau - F * c - T * d` vanishes identically (`R_vec = 0`),
     and at any numerator root `F = 0` the `c^{op}` insertion drops identically from
     `R^{op} = 2 * tau^{op} - F * c^{op} - T * d^{op}`;
   - Subtracting `(Sigma_mean - xi * Sg_mean) * R_vec` leaves both the connected insertion
     and `C_SW` unchanged (proven both for integrated vectors and over arbitrary finite
     signed-weight ensembles without `|Pf|` or auxiliary reference laws), and common
     nonzero scalar rescaling of all signed weights leaves `C_SW` invariant.

2. Exact connected Ward-Schur derivative projection (`x2a_connected_ward_schur.md`
   Section 1 Eq. (2), lines 29-34):
   - Differentiating `2 * tau = F * c + T * d` along `D_xi = partial_m - xi * partial_beta`
     and projecting with `det2(-, d)` annihilates `(D_xi T) * det2(d, d) = 0` and yields
     `det2(2 * D_xi(tau) - F * D_xi(c) - T * D_xi(d), d) = (D_xi F) * W`, hence
     `F_m - xi * F_beta = -C_SW` with zero leftover `T`-derivative or `W`-derivative terms;
   - Verified unconditionally against the explicit quotient-rule derivative
     `2 * ((D_xi P) * W - P * (D_xi W)) / W^2` by pure `2 x 2` Plucker algebra.

3. Ward-`Sigma` `+c` local scalar contact cancellation, `+1` wrong-contact contrast, and
   compact `0.8`-to-`1` defect target (`x2a_connected_ward_schur.md` Sections 2-3,
   lines 35-45 and 58-75):
   - Substituting the mass-differentiated bare Ward identity
     `I_b = 2 * I_tau - I_d + c - m * I_c` into the differentiated `F = m + det2(b, d) / W`
     cancels the explicit `+1` bare mass slope via `1 - det2(c, d) / W = 0` and yields
     `F_m = -det2(2 * I_tau - F * I_c - T * I_d, d) / W` and
     `F_m|_{F=0} = -det2(2 * I_tau - T * I_d, d) / W`;
   - Explicit contrast theorem proving that omitting the `+c` local scalar contact shifts
     the slope by exact `+1` (`F_m_wrong = F_m + 1`);
   - Exact `B_* = b - u * c - v * d` defect-projection identity combining unconditional
     quotient-rule Plucker cancellation on `1 + det2(b, d) / W` with product-rule
     directional projection `F_m - xi * F_beta = 1 - det2(D_xi(B_*), d) / W` and
     equivalence of Eq. (4) `det2(D_xi(B_*), d) <= (1/5) * W` with `F_m - xi * F_beta >= 4/5`.

4. Orthogonal current `T` regularity floor and one-sided integrated sign gate
   (`x2a_connected_ward_schur.md` Section 3 Eq. (3), lines 49-56 and 76-81):
   - For `T = 1 + (normE_sq - normB_sq) / g + (c1_norm / g) * F` (`g > 0, eta > 0`),
     `normB_sq - normE_sq <= (1 - eta) * g` implies `T >= eta > 0` at `F = 0` (and
     `T >= eta / 2 > 0` across a candidate root tube);
   - If `F(m_0 + r) - F(m_0) >= mu * r`, `F(m_0) - F(m_0 - r) >= mu * r`, and
     `|F(m_0)| < mu * r`, then `F(m_0 - r) < 0 < F(m_0 + r)` strictly, together with the
     finite-partition telescoping bridge from Eq. (3) and a non-monotone sign-changing
     derivative witness.
-/

namespace ConnectedWardSchur

open NovemberMassShooting

/-! ## Section 1: Frozen Physical Zero-Mean Residual & Connected Cumulant Invariance -/

/-- Frozen residual linear combination `2 * tau - F * c - T * d`
    (`x2a_connected_ward_schur.md` Section 1, line 14). -/
def frozenResidual (F T : QRat) (c tau d : Vec2) : Vec2 :=
  subV (subV (smulV 2 tau) (smulV F c)) (smulV T d)

/-- Projected connected Ward-Schur cumulant `C_SW` (`x2a_connected_ward_schur.md` Eq. (1),
    lines 20-25): `det2(R_cov + xi * dBeta_op_R - dM_op_R, d) / W`. -/
def cumulantCsw
    (W : QRat) (R_cov dBeta_op_R dM_op_R : Vec2) (xi : QRat) (d : Vec2)
    (hW : Ne W 0) : QRat :=
  qdiv (det2 (subV (addV R_cov (smulV xi dBeta_op_R)) dM_op_R) d) W hW

/-- Signed configuration in a finite unnormalized ensemble (allowing arbitrary signs on `w`,
    with zero `|Pf|` replacement). -/
structure SignedConfig where
  w : QRat
  c_op : Vec2
  tau_op : Vec2
  d_op : Vec2
  sigma : QRat
  sg : QRat

def sumVec : List Vec2 -> Vec2
  | [] => zeroV
  | v :: vs => addV v (sumVec vs)

def signedMeanVec (cfgs : List SignedConfig) (f : SignedConfig -> Vec2) : Vec2 :=
  sumVec (cfgs.map fun cfg => smulV cfg.w (f cfg))

private theorem addV_zero_right (u : Vec2) : addV u zeroV = u := by
  apply Prod.ext <;> (dsimp only [addV, zeroV]; rw [qadd_zero])

private theorem subV_zero_right (u : Vec2) : subV u zeroV = u := by
  apply Prod.ext <;> (dsimp only [subV, zeroV]; rw [qsub_eq_add_neg, qneg_zero, qadd_zero])

private theorem smulV_zero_right (r : QRat) : smulV r zeroV = zeroV := by
  apply Prod.ext <;> (dsimp only [smulV, zeroV]; rw [qmul_zero])

private theorem sumVec_add {alpha : Type} (xs : List alpha) (f g : alpha -> Vec2) :
    sumVec (xs.map fun x => addV (f x) (g x))
      = addV (sumVec (xs.map f)) (sumVec (xs.map g)) := by
  induction xs with
  | nil =>
    simp only [List.map, sumVec]
    exact (addV_zero_right zeroV).symm
  | cons x xs ih =>
    simp only [List.map, sumVec]
    rw [ih]
    apply Prod.ext <;> (dsimp only [addV]; qring)

private theorem sumVec_sub {alpha : Type} (xs : List alpha) (f g : alpha -> Vec2) :
    sumVec (xs.map fun x => subV (f x) (g x))
      = subV (sumVec (xs.map f)) (sumVec (xs.map g)) := by
  induction xs with
  | nil =>
    simp only [List.map, sumVec]
    exact (subV_zero_right zeroV).symm
  | cons x xs ih =>
    simp only [List.map, sumVec]
    rw [ih]
    apply Prod.ext <;> dsimp only [addV, subV]
    . apply (qsub_eq_zero_iff _ _).mp
      have e : ((f x).1 - (g x).1 + ((sumVec (List.map f xs)).1 - (sumVec (List.map g xs)).1))
               - ((f x).1 + (sumVec (List.map f xs)).1 - ((g x).1 + (sumVec (List.map g xs)).1))
             = ((f x).1 - (f x).1) + ((g x).1 - (g x).1)
               + ((sumVec (List.map f xs)).1 - (sumVec (List.map f xs)).1)
               + ((sumVec (List.map g xs)).1 - (sumVec (List.map g xs)).1) := by qring
      rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
    . apply (qsub_eq_zero_iff _ _).mp
      have e : ((f x).2 - (g x).2 + ((sumVec (List.map f xs)).2 - (sumVec (List.map g xs)).2))
               - ((f x).2 + (sumVec (List.map f xs)).2 - ((g x).2 + (sumVec (List.map g xs)).2))
             = ((f x).2 - (f x).2) + ((g x).2 - (g x).2)
               + ((sumVec (List.map f xs)).2 - (sumVec (List.map f xs)).2)
               + ((sumVec (List.map g xs)).2 - (sumVec (List.map g xs)).2) := by qring
      rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]

private theorem sumVec_smul {alpha : Type} (xs : List alpha) (r : QRat) (f : alpha -> Vec2) :
    sumVec (xs.map fun x => smulV r (f x)) = smulV r (sumVec (xs.map f)) := by
  induction xs with
  | nil =>
    simp only [List.map, sumVec]
    exact (smulV_zero_right r).symm
  | cons x xs ih =>
    simp only [List.map, sumVec]
    rw [ih]
    apply Prod.ext <;> (dsimp only [addV, smulV]; rw [qmul_add])

private theorem det2_sub_right (u v w : Vec2) :
    det2 u (subV v w) = det2 u v - det2 u w := by
  rw [det2_swap u (subV v w), det2_sub_left, det2_swap v u, det2_swap w u]
  apply (qsub_eq_zero_iff _ _).mp
  have e : (-((-det2 u v) - (-det2 u w))) - (det2 u v - det2 u w)
         = (det2 u v - det2 u v) + (det2 u w - det2 u w) := by qring
  rw [e, qsub_self, qsub_self, qadd_zero]

private theorem add_sub_sub_zero (a b : QRat) : a + b - a - b = 0 := by
  apply (qsub_eq_zero_iff _ _).mp
  rw [qsub_eq_add_neg _ 0, qneg_zero, qadd_zero]
  have e : a + b - a - b = (a - a) + (b - b) := by qring
  rw [e, qsub_self, qsub_self, qadd_zero]

private theorem add_sub_sub_cancel (a b x y : QRat) :
    a + x + (b + y) - x - y = a + b := by
  apply (qsub_eq_zero_iff _ _).mp
  have e : (a + x + (b + y) - x - y) - (a + b)
         = (a - a) + (b - b) + (x - x) + (y - y) := by qring
  rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]

/-- Identical vanishing of the integrated frozen physical residual `R_vec = 2*tau - F*c - T*d`
    and exact `c^{op}` dropout at any numerator root `F = 0`
    (`x2a_connected_ward_schur.md` Section 1, lines 8-16). -/
theorem frozen_residual_zero_and_root
    (c tau d c_op tau_op d_op : Vec2) (F0 T0 : QRat)
    (hW_pos : 0 < wardW c d) :
    let hW_ne := qne_of_gt hW_pos
    let F := wardF c tau d hW_ne
    let T := wardT c tau d hW_ne
    frozenResidual F T c tau d = zeroV
    /\ (smulV 2 tau = addV (smulV F0 c) (smulV T0 d) ->
        frozenResidual F0 T0 c tau d = zeroV)
    /\ (F = 0 ->
        frozenResidual F T c_op tau_op d_op = subV (smulV 2 tau_op) (smulV T d_op)) := by
  dsimp only
  have hW_ne : Ne (wardW c d) 0 := qne_of_gt hW_pos
  have hfrom_eq : forall f0 t0 : QRat,
      smulV 2 tau = addV (smulV f0 c) (smulV t0 d) ->
      frozenResidual f0 t0 c tau d = zeroV := by
    intro f0 t0 heq
    unfold frozenResidual
    rw [heq]
    apply Prod.ext <;> dsimp only [subV, addV, smulV, zeroV]
    . exact add_sub_sub_zero _ _
    . exact add_sub_sub_zero _ _
  refine And.intro (hfrom_eq _ _ (two_tau_planar_decomposition c tau d hW_ne))
    (And.intro (hfrom_eq F0 T0) ?_)
  intro hF0
  unfold frozenResidual
  rw [hF0]
  apply Prod.ext <;> (dsimp only [subV, smulV]; rw [qzero_mul, qsub_eq_add_neg _ 0, qneg_zero, qadd_zero])

/-- Vacuum-mean subtraction invariance and common signed-weight scaling invariance of `C_SW`
    (`x2a_connected_ward_schur.md` Section 1 Eq. (1), lines 20-28, 33):
    holds for arbitrary signed configuration weights without `|Pf|` or auxiliary ensembles. -/
theorem connected_cumulant_vac_invariance
    (cfgs : List SignedConfig)
    (R_cov dBeta_op_R dM_op_R : Vec2)
    (xi Sigma_mean Sg_mean r : QRat)
    (hW_pos : 0 < wardW (signedMeanVec cfgs SignedConfig.c_op)
                        (signedMeanVec cfgs SignedConfig.d_op))
    (hr_ne : Ne r 0) :
    let c := signedMeanVec cfgs SignedConfig.c_op
    let tau := signedMeanVec cfgs SignedConfig.tau_op
    let d := signedMeanVec cfgs SignedConfig.d_op
    let W := wardW c d
    let hW_ne := qne_of_gt hW_pos
    let F := wardF c tau d hW_ne
    let T := wardT c tau d hW_ne
    let R_vec := frozenResidual F T c tau d
    let R_op := fun cfg : SignedConfig => frozenResidual F T cfg.c_op cfg.tau_op cfg.d_op
    let rawCov := signedMeanVec cfgs (fun cfg => smulV (cfg.sigma - xi * cfg.sg) (R_op cfg))
    let centeredCov := signedMeanVec cfgs
      (fun cfg => smulV ((cfg.sigma - Sigma_mean) - xi * (cfg.sg - Sg_mean)) (R_op cfg))
    let hWr_ne : Ne ((r * r) * W) 0 := qmul_ne_zero (qmul_ne_zero hr_ne hr_ne) hW_ne
    signedMeanVec cfgs R_op = zeroV
    /\ centeredCov = rawCov
    /\ cumulantCsw W (subV R_cov (smulV (Sigma_mean - xi * Sg_mean) R_vec))
         dBeta_op_R dM_op_R xi d hW_ne
       = cumulantCsw W R_cov dBeta_op_R dM_op_R xi d hW_ne
    /\ cumulantCsw ((r * r) * W) (smulV r R_cov) (smulV r dBeta_op_R)
         (smulV r dM_op_R) xi (smulV r d) hWr_ne
       = cumulantCsw W R_cov dBeta_op_R dM_op_R xi d hW_ne := by
  dsimp only
  let c := signedMeanVec cfgs SignedConfig.c_op
  let tau := signedMeanVec cfgs SignedConfig.tau_op
  let d := signedMeanVec cfgs SignedConfig.d_op
  let W := wardW c d
  have hW_ne : Ne W 0 := qne_of_gt hW_pos
  let F := wardF c tau d hW_ne
  let T := wardT c tau d hW_ne
  have hR_zero : frozenResidual F T c tau d = zeroV :=
    (frozen_residual_zero_and_root c tau d c tau d 0 0 hW_pos).1
  have hMeanR : signedMeanVec cfgs
      (fun cfg => frozenResidual F T cfg.c_op cfg.tau_op cfg.d_op) = zeroV := by
    unfold signedMeanVec frozenResidual
    have hmap :
        (cfgs.map fun cfg =>
          smulV cfg.w (subV (subV (smulV 2 cfg.tau_op) (smulV F cfg.c_op)) (smulV T cfg.d_op)))
        = (cfgs.map fun cfg =>
            subV (subV (smulV 2 (smulV cfg.w cfg.tau_op))
                       (smulV F (smulV cfg.w cfg.c_op)))
                 (smulV T (smulV cfg.w cfg.d_op))) := by
      apply congrArg (fun f => List.map f cfgs)
      funext cfg
      apply Prod.ext <;> (dsimp only [smulV, subV]; rw [qmul_sub, qmul_sub]; qring)
    rw [hmap, sumVec_sub, sumVec_sub, sumVec_smul, sumVec_smul, sumVec_smul]
    exact hR_zero
  have hCentered :
      signedMeanVec cfgs
        (fun cfg => smulV ((cfg.sigma - Sigma_mean) - xi * (cfg.sg - Sg_mean))
                          (frozenResidual F T cfg.c_op cfg.tau_op cfg.d_op))
      = signedMeanVec cfgs
          (fun cfg => smulV (cfg.sigma - xi * cfg.sg)
                            (frozenResidual F T cfg.c_op cfg.tau_op cfg.d_op)) := by
    unfold signedMeanVec
    have hmap :
        (cfgs.map fun cfg =>
          smulV cfg.w (smulV ((cfg.sigma - Sigma_mean) - xi * (cfg.sg - Sg_mean))
                             (frozenResidual F T cfg.c_op cfg.tau_op cfg.d_op)))
        = (cfgs.map fun cfg =>
            subV (smulV cfg.w (smulV (cfg.sigma - xi * cfg.sg)
                                     (frozenResidual F T cfg.c_op cfg.tau_op cfg.d_op)))
                 (smulV (Sigma_mean - xi * Sg_mean)
                        (smulV cfg.w (frozenResidual F T cfg.c_op cfg.tau_op cfg.d_op)))) := by
      apply congrArg (fun f => List.map f cfgs)
      funext cfg
      have hsc : (cfg.sigma - Sigma_mean) - xi * (cfg.sg - Sg_mean)
               = (cfg.sigma - xi * cfg.sg) - (Sigma_mean - xi * Sg_mean) := by
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((cfg.sigma - Sigma_mean) - xi * (cfg.sg - Sg_mean))
                 - ((cfg.sigma - xi * cfg.sg) - (Sigma_mean - xi * Sg_mean))
               = (cfg.sigma - cfg.sigma) + (Sigma_mean - Sigma_mean)
                 + (xi * cfg.sg - xi * cfg.sg) + (xi * Sg_mean - xi * Sg_mean) := by qring
        rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
      rw [hsc]
      apply Prod.ext <;> (dsimp only [smulV, subV]; rw [qsub_mul, qmul_sub]; qring)
    rw [hmap, sumVec_sub, sumVec_smul]
    change subV _ (smulV (Sigma_mean - xi * Sg_mean)
      (signedMeanVec cfgs (fun cfg => frozenResidual F T cfg.c_op cfg.tau_op cfg.d_op))) = _
    rw [hMeanR, smulV_zero_right, subV_zero_right]
  refine And.intro hMeanR (And.intro hCentered (And.intro ?_ ?_))
  . change cumulantCsw W (subV R_cov (smulV (Sigma_mean - xi * Sg_mean) (frozenResidual F T c tau d)))
             dBeta_op_R dM_op_R xi d hW_ne = _
    rw [hR_zero, smulV_zero_right, subV_zero_right]
  . have hWr_ne : Ne ((r * r) * W) 0 := qmul_ne_zero (qmul_ne_zero hr_ne hr_ne) hW_ne
    unfold cumulantCsw
    rw [qdiv_eq_qdiv_iff _ _ _ _ hWr_ne hW_ne]
    have hlin : subV (addV (smulV r R_cov) (smulV xi (smulV r dBeta_op_R))) (smulV r dM_op_R)
              = smulV r (subV (addV R_cov (smulV xi dBeta_op_R)) dM_op_R) := by
      apply Prod.ext <;> (dsimp only [subV, addV, smulV]; rw [qmul_sub, qmul_add]; qring)
    rw [hlin, det2_scale_both]
    qring

/-! ## Section 2: Connected Ward-Schur Derivative Projection (`F_m - xi * F_beta = -C_SW`) -/

/-- Exact connected Ward-Schur derivative projection (companion `PR #268` at `91029a50`,
    `x2a_connected_ward_schur.md` Section 1 Eq. (2), lines 29-34, and
    `verify_x2a_connected_ward_schur.py` lines 21-31):
    1. Under product-rule differentiation of `2 * tau = F * c + T * d`, `det2(d, d) = 0`
       eliminates `D_xi T` and yields `det2(2*D_tau - F*D_c - T*D_d, d) = D_F * W`;
    2. With `e^{-S}` measure derivatives `D_xi(X) = -D_cal(X)`, `F_m - xi * F_beta = -C_SW`;
    3. Unconditionally for all `c, tau, d, D_c, D_tau, D_d`, the explicit quotient-rule
       derivative `2 * ((D_P * W - P * D_W) / W^2)` equals
       `det2(2 * D_tau - F * D_c - T * D_d, d) / W` with zero leftover `D_W` term. -/
theorem schur_slope_projection_identity
    (c tau d D_c D_tau D_d R_cov dBeta_op_R dM_op_R : Vec2)
    (D_F D_T F_m F_beta xi : QRat)
    (hW_pos : 0 < wardW c d) :
    let W := wardW c d
    let hW_ne := qne_of_gt hW_pos
    let hWW_ne := qmul_ne_zero hW_ne hW_ne
    let F := wardF c tau d hW_ne
    let T := wardT c tau d hW_ne
    let P := wardP tau d
    let D_P := det2 D_tau d + det2 tau D_d
    let D_W := det2 D_c d + det2 c D_d
    let R_prime := frozenResidual F T D_c D_tau D_d
    let D_cal_R := subV (addV R_cov (smulV xi dBeta_op_R)) dM_op_R
    (smulV 2 D_tau = addV (addV (smulV D_F c) (smulV F D_c))
                          (addV (smulV D_T d) (smulV T D_d)) ->
      det2 R_prime d = D_F * W
      /\ qdiv (det2 R_prime d) W hW_ne = D_F)
    /\ (D_F = F_m - xi * F_beta ->
        smulV 2 D_tau = addV (addV (smulV D_F c) (smulV F D_c))
                             (addV (smulV D_T d) (smulV T D_d)) ->
        R_prime = negV D_cal_R ->
        F_m - xi * F_beta = -(cumulantCsw W R_cov dBeta_op_R dM_op_R xi d hW_ne))
    /\ qdiv (2 * (D_P * W - P * D_W)) (W * W) hWW_ne
       = qdiv (det2 R_prime d) W hW_ne := by
  dsimp only
  let W := wardW c d
  have hW_ne : Ne W 0 := qne_of_gt hW_pos
  have hWW_ne : Ne (W * W) 0 := qmul_ne_zero hW_ne hW_ne
  let F := wardF c tau d hW_ne
  let T := wardT c tau d hW_ne
  have hproj :
      smulV 2 D_tau = addV (addV (smulV D_F c) (smulV F D_c))
                           (addV (smulV D_T d) (smulV T D_d)) ->
      det2 (frozenResidual F T D_c D_tau D_d) d = D_F * W := by
    intro hdiff
    have hsub : frozenResidual F T D_c D_tau D_d = addV (smulV D_F c) (smulV D_T d) := by
      unfold frozenResidual
      rw [hdiff]
      apply Prod.ext <;> dsimp only [subV, addV, smulV]
      . exact add_sub_sub_cancel _ _ _ _
      . exact add_sub_sub_cancel _ _ _ _
    rw [hsub, det2_add_left, det2_smul_left, det2_smul_left, det2_self, qmul_zero, qadd_zero]
    rfl
  refine And.intro ?_ (And.intro ?_ ?_)
  . intro hdiff
    have hp := hproj hdiff
    refine And.intro hp ?_
    rw [qdiv_eq_iff _ _ _ hW_ne]
    exact hp
  . intro hDF hdiff hneg
    have hp := hproj hdiff
    have hneg_det : det2 (frozenResidual F T D_c D_tau D_d) d
                  = -(det2 (subV (addV R_cov (smulV xi dBeta_op_R)) dM_op_R) d) := by
      have hsm : negV (subV (addV R_cov (smulV xi dBeta_op_R)) dM_op_R)
               = smulV (-1) (subV (addV R_cov (smulV xi dBeta_op_R)) dM_op_R) := by
        apply Prod.ext <;> (dsimp only [negV, smulV]; rw [qneg_mul, qone_mul])
      rw [hneg, hsm, det2_smul_left, qneg_mul, qone_mul]
    rw [<- hDF]
    unfold cumulantCsw
    have hmul : (-(qdiv (det2 (subV (addV R_cov (smulV xi dBeta_op_R)) dM_op_R) d) W hW_ne)) * W
              = D_F * W := by
      rw [qneg_mul, qdiv_mul_cancel, <- hneg_det, hp]
    have hc := congrArg (fun t => t * qinv W hW_ne) hmul
    dsimp only at hc
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one,
        qmul_assoc, qmul_qinv_cancel, qmul_one] at hc
    exact hc.symm
  . rw [qdiv_eq_qdiv_iff _ _ _ _ hWW_ne hW_ne]
    have hplucker : det2 c d * det2 tau D_d
                  = det2 tau d * det2 c D_d - det2 c tau * det2 D_d d := by
      have hcr := congrArg (fun u => det2 u D_d) (cramer2_identity c d tau)
      dsimp only at hcr
      rw [det2_smul_left, det2_add_left, det2_smul_left, det2_smul_left, det2_swap d D_d] at hcr
      rw [hcr, qmul_neg, <- qsub_eq_add_neg]
    have hR_exp : det2 (frozenResidual F T D_c D_tau D_d) d * (W * W)
                = (2 * det2 D_tau d * W - 2 * det2 tau d * det2 D_c d
                   - 2 * det2 c tau * det2 D_d d) * W := by
      unfold frozenResidual
      rw [det2_sub_left, det2_sub_left, det2_smul_left, det2_smul_left, det2_smul_left]
      have e : (2 * det2 D_tau d - F * det2 D_c d - T * det2 D_d d) * (W * W)
             = (2 * det2 D_tau d * W - (F * W) * det2 D_c d - (T * W) * det2 D_d d) * W := by qring
      rw [e]
      have hFW : F * W = 2 * det2 tau d := qdiv_mul_cancel _ W hW_ne
      have hTW : T * W = 2 * det2 c tau := qdiv_mul_cancel _ W hW_ne
      rw [hFW, hTW]
    rw [hR_exp]
    dsimp only [W, wardW, wardP]
    have hcore : forall A B P C D H E W0 : QRat,
        W0 * B = P * D - H * E ->
        2 * ((A + B) * W0 - P * (C + D))
          = 2 * A * W0 - 2 * P * C - 2 * H * E := by
      intro A B P C D H E W0 hpl
      have s1 : (A + B) * W0 - P * (C + D) = (A * W0 - P * C) + (W0 * B - P * D) := by
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((A + B) * W0 - P * (C + D)) - ((A * W0 - P * C) + (W0 * B - P * D))
               = (A * W0 - A * W0) + (W0 * B - W0 * B) + (P * C - P * C) + (P * D - P * D) := by qring
        rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
      have s2 : (P * D - H * E) - P * D = -(H * E) := by
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((P * D - H * E) - P * D) - (-(H * E)) = (P * D - P * D) + (H * E - H * E) := by qring
        rw [e, qsub_self, qsub_self, qadd_zero]
      rw [s1, hpl, s2]
      apply (qsub_eq_zero_iff _ _).mp
      have e : (2 * ((A * W0 - P * C) + -(H * E))) - (2 * A * W0 - 2 * P * C - 2 * H * E)
             = (2 * A * W0 - 2 * A * W0) + (2 * P * C - 2 * P * C) + (2 * H * E - 2 * H * E) := by qring
      rw [e, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero]
    rw [hcore (det2 D_tau d) (det2 tau D_d) (det2 tau d) (det2 D_c d) (det2 c D_d)
              (det2 c tau) (det2 D_d d) (det2 c d) hplucker]

/-! ## Section 3: Ward-Sigma `+c` Contact Cancellation, `+1` Contrast, & `0.8`-to-`1` Gate -/

/-- Exact Ward-`Sigma` `+c` local scalar contact cancellation (companion `PR #268` at
    `91029a50`, `x2a_connected_ward_schur.md` Section 2, lines 37-44, and
    `verify_x2a_connected_ward_schur.py` lines 33-37):
    differentiating `2*tau = d + m*c + b` under `X_m = -I_X` forces
    `I_b = 2*I_tau - I_d + c - m*I_c`, whose `+c` local contact cancels the explicit `+1`
    slope in `F = m + det2(b, d)/W` and yields `F_m|_{F=0} = -det2(2*I_tau - T*I_d, d)/W`. -/
theorem ward_sigma_contact_cancellation
    (c tau d b I_c I_tau I_d I_b : Vec2) (m : QRat)
    (hW_pos : 0 < wardW c d)
    (hWard : smulV 2 tau = addV (addV d (smulV m c)) b)
    (hWardDiff : smulV 2 (negV I_tau)
                 = addV (addV (negV I_d) (addV c (smulV m (negV I_c)))) (negV I_b)) :
    let W := wardW c d
    let hW_ne := qne_of_gt hW_pos
    let F := wardF c tau d hW_ne
    let T := wardT c tau d hW_ne
    let u := qdiv (det2 b d) W hW_ne
    let W_m := det2 (negV I_c) d + det2 c (negV I_d)
    let F_m := 1 + qdiv (det2 (negV I_b) d + det2 b (negV I_d) - u * W_m) W hW_ne
    I_b = subV (addV (subV (smulV 2 I_tau) I_d) c) (smulV m I_c)
    /\ F_m = -(qdiv (det2 (subV (subV (smulV 2 I_tau) (smulV F I_c)) (smulV T I_d)) d) W hW_ne)
    /\ (F = 0 ->
        F_m = -(qdiv (det2 (subV (smulV 2 I_tau) (smulV T I_d)) d) W hW_ne)) := by
  dsimp only
  let W := wardW c d
  have hW_ne : Ne W 0 := qne_of_gt hW_pos
  let F := wardF c tau d hW_ne
  let T := wardT c tau d hW_ne
  have hcoord := ward_defect_coordinate_identities c tau d b m hW_pos hWard
  dsimp only at hcoord
  have hIb : I_b = subV (addV (subV (smulV 2 I_tau) I_d) c) (smulV m I_c) := by
    have hsolve : forall it id0 cc mc ib : QRat,
        2 * (-it) = (-id0 + (cc + m * (-mc))) + (-ib) ->
        ib = (2 * it - id0 + cc) - m * mc := by
      intro it id0 cc mc ib h
      have h1 : (2 * (-it)) + ib = ((-id0 + (cc + m * (-mc))) + (-ib)) + ib :=
        congrArg (fun x => x + ib) h
      rw [qadd_assoc (-id0 + _), qneg_add_cancel, qadd_zero] at h1
      have h2 : (-(2 * (-it))) + ((2 * (-it)) + ib) = (-(2 * (-it))) + (-id0 + (cc + m * (-mc))) :=
        congrArg (fun x => (-(2 * (-it))) + x) h1
      rw [<- qadd_assoc, qneg_add_cancel, qzero_add] at h2
      rw [h2]
      apply (qsub_eq_zero_iff _ _).mp
      have e : (-(2 * (-it)) + (-id0 + (cc + m * (-mc)))) - ((2 * it - id0 + cc) - m * mc)
             = (2 * it - 2 * it) + (id0 - id0) + (cc - cc) + (m * mc - m * mc) := by qring
      rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
    apply Prod.ext <;> dsimp only [subV, addV, smulV]
    . exact hsolve _ _ _ _ _ (congrArg Prod.fst hWardDiff)
    . exact hsolve _ _ _ _ _ (congrArg Prod.snd hWardDiff)
  have hb_cram : det2 b (negV I_d) - qdiv (det2 b d) W hW_ne * det2 c (negV I_d)
               = qdiv (det2 c b) W hW_ne * det2 I_d d := by
    have hcr := congrArg (fun x => det2 x (negV I_d)) (cramer2_identity c d b)
    dsimp only at hcr
    rw [det2_smul_left, det2_add_left, det2_smul_left, det2_smul_left] at hcr
    have hneg_r : forall x : Vec2, det2 x (negV I_d) = -(det2 x I_d) := by
      intro x
      have hx : negV I_d = smulV (-1) I_d := by
        apply Prod.ext <;> (dsimp only [negV, smulV]; rw [qneg_mul, qone_mul])
      rw [hx, det2_smul_right, qneg_mul, qone_mul]
    rw [hneg_r b, hneg_r c, hneg_r d, det2_swap d I_d] at hcr
    have hmul : (det2 b (negV I_d) - qdiv (det2 b d) W hW_ne * det2 c (negV I_d)) * W
              = (qdiv (det2 c b) W hW_ne * det2 I_d d) * W := by
      rw [hneg_r b, hneg_r c]
      have eL : (-(det2 b I_d) - qdiv (det2 b d) W hW_ne * (-(det2 c I_d))) * W
              = -(det2 c d * det2 b I_d) + (qdiv (det2 b d) W hW_ne * W) * det2 c I_d := by
        dsimp only [W, wardW]; qring
      have eR : (qdiv (det2 c b) W hW_ne * det2 I_d d) * W
              = (qdiv (det2 c b) W hW_ne * W) * det2 I_d d := by qring
      rw [eL, eR, qdiv_mul_cancel, qdiv_mul_cancel]
      have hcr' : -(det2 c d * det2 b I_d) = -(det2 b d * det2 c I_d) + det2 c b * det2 I_d d := by
        rw [qneg_neg, qmul_neg, qmul_neg] at hcr
        exact hcr
      rw [hcr', qadd_comm (-(det2 b d * det2 c I_d)) (det2 c b * det2 I_d d),
          qadd_assoc, qneg_add_cancel, qadd_zero]
    have hc := congrArg (fun t => t * qinv W hW_ne) hmul
    dsimp only at hc
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one,
        qmul_assoc, qmul_qinv_cancel, qmul_one] at hc
    exact hc
  have hneg_det : forall x : Vec2, det2 (negV x) d = -(det2 x d) := by
    intro x
    have hx : negV x = smulV (-1) x := by
      apply Prod.ext <;> (dsimp only [negV, smulV]; rw [qneg_mul, qone_mul])
    rw [hx, det2_smul_left, qneg_mul, qone_mul]
  have hFm :
      1 + qdiv (det2 (negV I_b) d + det2 b (negV I_d)
                - qdiv (det2 b d) W hW_ne * (det2 (negV I_c) d + det2 c (negV I_d))) W hW_ne
      = -(qdiv (det2 (subV (subV (smulV 2 I_tau) (smulV F I_c)) (smulV T I_d)) d) W hW_ne) := by
    have hmul :
        (1 + qdiv (det2 (negV I_b) d + det2 b (negV I_d)
                   - qdiv (det2 b d) W hW_ne * (det2 (negV I_c) d + det2 c (negV I_d))) W hW_ne) * W
        = (-(qdiv (det2 (subV (subV (smulV 2 I_tau) (smulV F I_c)) (smulV T I_d)) d) W hW_ne)) * W := by
      rw [qadd_mul, qone_mul, qdiv_mul_cancel, qneg_mul, qdiv_mul_cancel]
      have hsplit :
          det2 (negV I_b) d + det2 b (negV I_d)
            - qdiv (det2 b d) W hW_ne * (det2 (negV I_c) d + det2 c (negV I_d))
          = det2 (negV I_b) d - qdiv (det2 b d) W hW_ne * det2 (negV I_c) d
            + (det2 b (negV I_d) - qdiv (det2 b d) W hW_ne * det2 c (negV I_d)) := by
        apply (qsub_eq_zero_iff _ _).mp
        have e : (det2 (negV I_b) d + det2 b (negV I_d)
                  - qdiv (det2 b d) W hW_ne * (det2 (negV I_c) d + det2 c (negV I_d)))
                 - (det2 (negV I_b) d - qdiv (det2 b d) W hW_ne * det2 (negV I_c) d
                    + (det2 b (negV I_d) - qdiv (det2 b d) W hW_ne * det2 c (negV I_d)))
               = (det2 (negV I_b) d - det2 (negV I_b) d)
                 + (det2 b (negV I_d) - det2 b (negV I_d))
                 + (qdiv (det2 b d) W hW_ne * det2 (negV I_c) d
                    - qdiv (det2 b d) W hW_ne * det2 (negV I_c) d)
                 + (qdiv (det2 b d) W hW_ne * det2 c (negV I_d)
                    - qdiv (det2 b d) W hW_ne * det2 c (negV I_d)) := by qring
        rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
      rw [hsplit, hb_cram, hneg_det I_b, hneg_det I_c, hIb]
      rw [det2_sub_left, det2_add_left, det2_sub_left, det2_smul_left, det2_smul_left]
      rw [det2_sub_left, det2_sub_left, det2_smul_left, det2_smul_left, det2_smul_left]
      dsimp only [F, T]
      rw [hcoord.1, hcoord.2]
      have halg : forall W0 A D m0 C u0 v0 : QRat,
          W0 + (-(2 * A - D + W0 - m0 * C) - u0 * (-C) + v0 * D)
            = -(2 * A - (m0 + u0) * C - (1 + v0) * D) := by
        intro W0 A D m0 C u0 v0
        have sL : -(2 * A - D + W0 - m0 * C) = ((-(2 * A) + D) + (-W0)) + m0 * C := by
          rw [qsub_eq_add_neg (2 * A) D, qsub_eq_add_neg _ (m0 * C),
              qneg_add, qneg_neg, qneg_add, qneg_add, qneg_neg]
        have sR : -(2 * A - (m0 + u0) * C - (1 + v0) * D)
                = -(2 * A) + (m0 * C + u0 * C) + (D + v0 * D) := by
          rw [qsub_eq_add_neg (2 * A), qsub_eq_add_neg _ ((1 + v0) * D),
              qneg_add, qneg_neg, qneg_add, qneg_neg,
              qadd_mul, qadd_mul, qone_mul]
        rw [sL, sR, qmul_neg, qsub_eq_add_neg _ (-(u0 * C)), qneg_neg]
        have sM : W0 + ((((-(2 * A) + D) + (-W0)) + m0 * C) + u0 * C + v0 * D)
                = (W0 + (-W0)) + (-(2 * A) + (m0 * C + u0 * C) + (D + v0 * D)) := by qring
        rw [sM, qadd_neg_cancel, qzero_add]
      exact halg W (det2 I_tau d) (det2 I_d d) m (det2 I_c d)
                 (qdiv (det2 b d) W hW_ne) (qdiv (det2 c b) W hW_ne)
    have hc := congrArg (fun t => t * qinv W hW_ne) hmul
    dsimp only at hc
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one,
        qmul_assoc, qmul_qinv_cancel, qmul_one] at hc
    exact hc
  refine And.intro hIb (And.intro hFm ?_)
  intro hF0
  rw [hFm]
  dsimp only [F]
  rw [hF0]
  have hz : subV (smulV 2 I_tau) (smulV 0 I_c) = smulV 2 I_tau := by
    apply Prod.ext <;> (dsimp only [subV, smulV]; rw [qzero_mul, qsub_eq_add_neg _ 0, qneg_zero, qadd_zero])
  rw [hz]

/-- Explicit wrong-contact contrast theorem (companion `PR #268` at `91029a50`,
    `x2a_connected_ward_schur.md` Section 2 line 45 and
    `verify_x2a_connected_ward_schur.py` line 39):
    omitting the `+c` local scalar Ward contact (`I_b_wrong = 2*I_tau - I_d - m*I_c`)
    shifts the projected mass slope by exact `+1` (`F_m_wrong = F_m + 1`). -/
theorem ward_sigma_missing_contact_shift
    (c tau d b I_c I_tau I_d : Vec2) (m : QRat)
    (hW_pos : 0 < wardW c d)
    (hWard : smulV 2 tau = addV (addV d (smulV m c)) b) :
    let W := wardW c d
    let hW_ne := qne_of_gt hW_pos
    let F := wardF c tau d hW_ne
    let T := wardT c tau d hW_ne
    let u := qdiv (det2 b d) W hW_ne
    let W_m := det2 (negV I_c) d + det2 c (negV I_d)
    let I_b_true := subV (addV (subV (smulV 2 I_tau) I_d) c) (smulV m I_c)
    let I_b_wrong := subV (subV (smulV 2 I_tau) I_d) (smulV m I_c)
    let F_m_true := 1 + qdiv (det2 (negV I_b_true) d + det2 b (negV I_d) - u * W_m) W hW_ne
    let F_m_wrong := 1 + qdiv (det2 (negV I_b_wrong) d + det2 b (negV I_d) - u * W_m) W hW_ne
    F_m_wrong = F_m_true + 1
    /\ F_m_wrong
       = 1 - qdiv (det2 (subV (subV (smulV 2 I_tau) (smulV F I_c)) (smulV T I_d)) d) W hW_ne
    /\ (F = 0 ->
        F_m_wrong = 1 - qdiv (det2 (subV (smulV 2 I_tau) (smulV T I_d)) d) W hW_ne) := by
  dsimp only
  let W := wardW c d
  have hW_ne : Ne W 0 := qne_of_gt hW_pos
  let I_b_true := subV (addV (subV (smulV 2 I_tau) I_d) c) (smulV m I_c)
  let I_b_wrong := subV (subV (smulV 2 I_tau) I_d) (smulV m I_c)
  have hWardDiff :
      smulV 2 (negV I_tau)
        = addV (addV (negV I_d) (addV c (smulV m (negV I_c)))) (negV I_b_true) := by
    apply Prod.ext <;> dsimp only [I_b_true, smulV, negV, addV, subV]
    . apply (qsub_eq_zero_iff _ _).mp
      have e : 2 * (-I_tau.1) - (-I_d.1 + (c.1 + m * (-I_c.1)) + -((2 * I_tau.1 - I_d.1 + c.1) - m * I_c.1))
             = (2 * I_tau.1 - 2 * I_tau.1) + (I_d.1 - I_d.1) + (c.1 - c.1) + (m * I_c.1 - m * I_c.1) := by
        qring
      rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
    . apply (qsub_eq_zero_iff _ _).mp
      have e : 2 * (-I_tau.2) - (-I_d.2 + (c.2 + m * (-I_c.2)) + -((2 * I_tau.2 - I_d.2 + c.2) - m * I_c.2))
             = (2 * I_tau.2 - 2 * I_tau.2) + (I_d.2 - I_d.2) + (c.2 - c.2) + (m * I_c.2 - m * I_c.2) := by
        qring
      rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
  have htrue := ward_sigma_contact_cancellation c tau d b I_c I_tau I_d I_b_true m hW_pos hWard hWardDiff
  dsimp only at htrue
  have hdiff_b : negV I_b_wrong = addV (negV I_b_true) c := by
    apply Prod.ext <;> dsimp only [I_b_wrong, I_b_true, negV, addV, subV, smulV]
    . apply (qsub_eq_zero_iff _ _).mp
      have e : (-((2 * I_tau.1 - I_d.1) - m * I_c.1))
               - (-((2 * I_tau.1 - I_d.1 + c.1) - m * I_c.1) + c.1)
             = (2 * I_tau.1 - 2 * I_tau.1) + (I_d.1 - I_d.1) + (m * I_c.1 - m * I_c.1) + (c.1 - c.1) := by
        qring
      rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
    . apply (qsub_eq_zero_iff _ _).mp
      have e : (-((2 * I_tau.2 - I_d.2) - m * I_c.2))
               - (-((2 * I_tau.2 - I_d.2 + c.2) - m * I_c.2) + c.2)
             = (2 * I_tau.2 - 2 * I_tau.2) + (I_d.2 - I_d.2) + (m * I_c.2 - m * I_c.2) + (c.2 - c.2) := by
        qring
      rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
  have hshift :
      1 + qdiv (det2 (negV I_b_wrong) d + det2 b (negV I_d)
                - qdiv (det2 b d) W hW_ne * (det2 (negV I_c) d + det2 c (negV I_d))) W hW_ne
      = (1 + qdiv (det2 (negV I_b_true) d + det2 b (negV I_d)
                   - qdiv (det2 b d) W hW_ne * (det2 (negV I_c) d + det2 c (negV I_d))) W hW_ne) + 1 := by
    rw [hdiff_b, det2_add_left]
    have hmul :
        (1 + qdiv ((det2 (negV I_b_true) d + W) + det2 b (negV I_d)
                   - qdiv (det2 b d) W hW_ne * (det2 (negV I_c) d + det2 c (negV I_d))) W hW_ne) * W
        = ((1 + qdiv (det2 (negV I_b_true) d + det2 b (negV I_d)
                      - qdiv (det2 b d) W hW_ne * (det2 (negV I_c) d + det2 c (negV I_d))) W hW_ne) + 1) * W := by
      rw [qadd_mul, qadd_mul, qadd_mul, qone_mul, qdiv_mul_cancel, qdiv_mul_cancel]
      qring
    have hc := congrArg (fun t => t * qinv W hW_ne) hmul
    dsimp only at hc
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one,
        qmul_assoc, qmul_qinv_cancel, qmul_one] at hc
    exact hc
  refine And.intro hshift (And.intro ?_ ?_)
  . rw [hshift, htrue.2.1, qadd_comm, <- qsub_eq_add_neg]
  . intro hF0
    rw [hshift, htrue.2.2 hF0, qadd_comm, <- qsub_eq_add_neg]

/-- Compact `0.8`-to-`1` Ward-defect target (companion `PR #268` at `91029a50`,
    `x2a_connected_ward_schur.md` Section 3 Eq. (4), lines 60-75):
    for `u = F - m = det2(b, d)/W`, `v = T - 1 = det2(c, b)/W`, and `2*tau = d + m*c + b`:
    1. `B_* = b - u*c - v*d = 0`;
    2. Unconditionally for arbitrary `D_c, D_b, D_d`, the explicit quotient-rule derivative
       `1 + (D_B * W - det2(b, d) * D_W) / W^2` equals
       `1 + det2(D_b - u*D_c - v*D_d, d) / W` (`= 1 - det2(D_xi_Bstar, d) / W`);
    3. Under product-rule differentiation along `D_xi = partial_m - xi * partial_beta`,
       `F_m - xi * F_beta = 1 - det2(D_xi_Bstar, d) / W`, and Eq. (4)
       `det2(D_xi_Bstar, d) <= (1/5) * W` is equivalent to `F_m - xi * F_beta >= 4/5`. -/
theorem ward_defect_compact_slope_gate
    (c tau d b D_c D_b D_d D_xi_Bstar : Vec2) (m D_F D_T F_m F_beta xi : QRat)
    (hW_pos : 0 < wardW c d)
    (hWard : smulV 2 tau = addV (addV d (smulV m c)) b) :
    let W := wardW c d
    let hW_ne := qne_of_gt hW_pos
    let hW2_ne := qmul_ne_zero hW_ne hW_ne
    let F := wardF c tau d hW_ne
    let T := wardT c tau d hW_ne
    let u := F - m
    let v := T - 1
    let B_star := subV (subV b (smulV u c)) (smulV v d)
    let D_B := det2 D_b d + det2 b D_d
    let D_W := det2 D_c d + det2 c D_d
    let B_prime := subV (subV D_b (smulV u D_c)) (smulV v D_d)
    B_star = zeroV
    /\ (u = qdiv (det2 b d) W hW_ne /\ v = qdiv (det2 c b) W hW_ne)
    /\ (1 + qdiv (D_B * W - det2 b d * D_W) (W * W) hW2_ne
        = 1 + qdiv (det2 B_prime d) W hW_ne)
    /\ (B_prime = negV D_xi_Bstar ->
        1 + qdiv (D_B * W - det2 b d * D_W) (W * W) hW2_ne
        = 1 - qdiv (det2 D_xi_Bstar d) W hW_ne)
    /\ (D_F = F_m - xi * F_beta ->
        D_b = addV (addV (smulV (D_F - 1) c) (smulV u D_c))
                   (addV (smulV D_T d) (smulV v D_d)) ->
        B_prime = negV D_xi_Bstar ->
        F_m - xi * F_beta = 1 - qdiv (det2 D_xi_Bstar d) W hW_ne
        /\ (det2 D_xi_Bstar d <= mkQ 1 5 (by decide) * W
            <-> mkQ 4 5 (by decide) <= F_m - xi * F_beta)
        /\ (det2 D_xi_Bstar d <= 0 <-> 1 <= F_m - xi * F_beta)) := by
  dsimp only
  let W := wardW c d
  have hW_ne : Ne W 0 := qne_of_gt hW_pos
  have hW2_ne : Ne (W * W) 0 := qmul_ne_zero hW_ne hW_ne
  let F := wardF c tau d hW_ne
  let T := wardT c tau d hW_ne
  have hplan := two_tau_planar_decomposition c tau d hW_ne
  have hcoord := ward_defect_coordinate_identities c tau d b m hW_pos hWard
  dsimp only at hcoord
  have hu : F - m = qdiv (det2 b d) W hW_ne := by
    dsimp only [F]
    rw [hcoord.1, qadd_comm m _, qsub_eq_add_neg, qadd_assoc, qadd_neg_cancel, qadd_zero]
  have hv : T - 1 = qdiv (det2 c b) W hW_ne := by
    dsimp only [T]
    rw [hcoord.2, qadd_comm 1 _, qsub_eq_add_neg, qadd_assoc, qadd_neg_cancel, qadd_zero]
  have hB0 : subV (subV b (smulV (F - m) c)) (smulV (T - 1) d) = zeroV := by
    have hcomp : forall cx dx bx : QRat,
        F * cx + T * dx = dx + m * cx + bx ->
        bx - (F - m) * cx - (T - 1) * dx = 0 := by
      intro cx dx bx heq
      rw [qsub_mul, qsub_mul, qone_mul,
          qsub_eq_add_neg bx (F * cx - m * cx), qsub_eq_add_neg (F * cx) (m * cx),
          qneg_add, qneg_neg,
          qsub_eq_add_neg _ (T * dx - dx), qsub_eq_add_neg (T * dx) dx,
          qneg_add, qneg_neg]
      have e : bx + (-(F * cx) + m * cx) + (-(T * dx) + dx)
             = (dx + m * cx + bx) + (-(F * cx) + -(T * dx)) := by qring
      rw [e, <- heq, <- qneg_add, qadd_neg_cancel]
    apply Prod.ext <;> dsimp only [subV, smulV, zeroV]
    . have hp1 := congrArg Prod.fst hplan
      have hw1 := congrArg Prod.fst hWard
      dsimp only [smulV, addV] at hp1 hw1
      exact hcomp c.1 d.1 b.1 (by rw [<- hp1, hw1])
    . have hp2 := congrArg Prod.snd hplan
      have hw2 := congrArg Prod.snd hWard
      dsimp only [smulV, addV] at hp2 hw2
      exact hcomp c.2 d.2 b.2 (by rw [<- hp2, hw2])
  have hQuotPlucker :
      1 + qdiv ((det2 D_b d + det2 b D_d) * W - det2 b d * (det2 D_c d + det2 c D_d)) (W * W) hW2_ne
      = 1 + qdiv (det2 (subV (subV D_b (smulV (F - m) D_c)) (smulV (T - 1) D_d)) d) W hW_ne := by
    apply congrArg (fun t => 1 + t)
    rw [qdiv_eq_qdiv_iff _ _ _ _ hW2_ne hW_ne]
    have hplucker : det2 c d * det2 b D_d
                  = det2 b d * det2 c D_d - det2 c b * det2 D_d d := by
      have hcr := congrArg (fun x => det2 x D_d) (cramer2_identity c d b)
      dsimp only at hcr
      rw [det2_smul_left, det2_add_left, det2_smul_left, det2_smul_left, det2_swap d D_d] at hcr
      rw [hcr, qmul_neg, <- qsub_eq_add_neg]
    have hB_exp :
        det2 (subV (subV D_b (smulV (F - m) D_c)) (smulV (T - 1) D_d)) d * (W * W)
        = (det2 D_b d * W - det2 b d * det2 D_c d - det2 c b * det2 D_d d) * W := by
      rw [hu, hv, det2_sub_left, det2_sub_left, det2_smul_left, det2_smul_left]
      have e : (det2 D_b d - qdiv (det2 b d) W hW_ne * det2 D_c d
                - qdiv (det2 c b) W hW_ne * det2 D_d d) * (W * W)
             = (det2 D_b d * W - (qdiv (det2 b d) W hW_ne * W) * det2 D_c d
                - (qdiv (det2 c b) W hW_ne * W) * det2 D_d d) * W := by qring
      rw [e, qdiv_mul_cancel, qdiv_mul_cancel]
    rw [hB_exp]
    dsimp only [W, wardW]
    have hcore : forall A B P C D H E W0 : QRat,
        W0 * B = P * D - H * E ->
        (A + B) * W0 - P * (C + D) = A * W0 - P * C - H * E := by
      intro A B P C D H E W0 hpl
      have s1 : (A + B) * W0 - P * (C + D) = (A * W0 - P * C) + (W0 * B - P * D) := by
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((A + B) * W0 - P * (C + D)) - ((A * W0 - P * C) + (W0 * B - P * D))
               = (A * W0 - A * W0) + (W0 * B - W0 * B) + (P * C - P * C) + (P * D - P * D) := by qring
        rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
      have s2 : (P * D - H * E) - P * D = -(H * E) := by
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((P * D - H * E) - P * D) - (-(H * E)) = (P * D - P * D) + (H * E - H * E) := by qring
        rw [e, qsub_self, qsub_self, qadd_zero]
      rw [s1, hpl, s2, <- qsub_eq_add_neg]
    rw [hcore (det2 D_b d) (det2 b D_d) (det2 b d) (det2 D_c d) (det2 c D_d)
              (det2 c b) (det2 D_d d) (det2 c d) hplucker]
  have hQuotFrozen :
      subV (subV D_b (smulV (F - m) D_c)) (smulV (T - 1) D_d) = negV D_xi_Bstar ->
      1 + qdiv ((det2 D_b d + det2 b D_d) * W - det2 b d * (det2 D_c d + det2 c D_d)) (W * W) hW2_ne
      = 1 - qdiv (det2 D_xi_Bstar d) W hW_ne := by
    intro hFrozenB
    rw [hQuotPlucker, hFrozenB]
    have hn : negV D_xi_Bstar = smulV (-1) D_xi_Bstar := by
      apply Prod.ext <;> (dsimp only [negV, smulV]; rw [qneg_mul, qone_mul])
    rw [hn, det2_smul_left, qneg_mul, qone_mul]
    have hqneg : qdiv (-(det2 D_xi_Bstar d)) W hW_ne = -(qdiv (det2 D_xi_Bstar d) W hW_ne) := by
      unfold qdiv; rw [qneg_mul]
    rw [hqneg, <- qsub_eq_add_neg]
  refine And.intro hB0 (And.intro (And.intro hu hv) (And.intro hQuotPlucker (And.intro hQuotFrozen ?_)))
  intro hDF hDiffB hFrozenB
  have hSlope : F_m - xi * F_beta = 1 - qdiv (det2 D_xi_Bstar d) W hW_ne := by
    have hvec : negV D_xi_Bstar = addV (smulV (D_F - 1) c) (smulV D_T d) := by
      rw [<- hFrozenB, hDiffB]
      apply Prod.ext <;> dsimp only [subV, addV, smulV]
      . exact add_sub_sub_cancel _ _ _ _
      . exact add_sub_sub_cancel _ _ _ _
    have hdet : -(det2 D_xi_Bstar d) = (D_F - 1) * W := by
      have hn : negV D_xi_Bstar = smulV (-1) D_xi_Bstar := by
        apply Prod.ext <;> (dsimp only [negV, smulV]; rw [qneg_mul, qone_mul])
      have hd := congrArg (fun x => det2 x d) hvec
      dsimp only at hd
      rw [hn, det2_smul_left, qneg_mul, qone_mul,
          det2_add_left, det2_smul_left, det2_smul_left, det2_self, qmul_zero, qadd_zero] at hd
      exact hd
    rw [<- hDF]
    have hmul : (1 - qdiv (det2 D_xi_Bstar d) W hW_ne) * W = D_F * W := by
      rw [qsub_mul, qone_mul, qdiv_mul_cancel]
      have hd2 : W - det2 D_xi_Bstar d = W + (-(det2 D_xi_Bstar d)) := rfl
      rw [hd2, hdet]
      apply (qsub_eq_zero_iff _ _).mp
      have e : (W + (D_F - 1) * W) - D_F * W = (W - W) + (D_F * W - D_F * W) := by qring
      rw [e, qsub_self, qsub_self, qadd_zero]
    have hc := congrArg (fun t => t * qinv W hW_ne) hmul
    dsimp only at hc
    rw [qmul_assoc, qmul_qinv_cancel, qmul_one,
        qmul_assoc, qmul_qinv_cancel, qmul_one] at hc
    exact hc.symm
  have h15_45 : (1 : QRat) - mkQ 4 5 (by decide) = mkQ 1 5 (by decide) := by qnum
  refine And.intro hSlope (And.intro ?_ ?_)
  . rw [hSlope]
    constructor
    . intro hle
      have hdiv : qdiv (det2 D_xi_Bstar d) W hW_ne <= mkQ 1 5 (by decide) :=
        (qdiv_le_iff hW_pos).mpr hle
      rw [<- qsub_nonneg_iff]
      have eqd : (1 - qdiv (det2 D_xi_Bstar d) W hW_ne) - mkQ 4 5 (by decide)
               = mkQ 1 5 (by decide) - qdiv (det2 D_xi_Bstar d) W hW_ne := by
        rw [<- h15_45]
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((1 - qdiv (det2 D_xi_Bstar d) W hW_ne) - mkQ 4 5 (by decide))
                 - ((1 - mkQ 4 5 (by decide)) - qdiv (det2 D_xi_Bstar d) W hW_ne)
               = ((1 : QRat) - 1) + (mkQ 4 5 (by decide) - mkQ 4 5 (by decide))
                 + (qdiv (det2 D_xi_Bstar d) W hW_ne - qdiv (det2 D_xi_Bstar d) W hW_ne) := by qring
        rw [e, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero]
      rw [eqd, qsub_nonneg_iff]
      exact hdiv
    . intro hge
      rw [<- qdiv_le_iff hW_pos]
      have hnn : 0 <= (1 - qdiv (det2 D_xi_Bstar d) W hW_ne) - mkQ 4 5 (by decide) :=
        (qsub_nonneg_iff _ _).mpr hge
      have eqd : (1 - qdiv (det2 D_xi_Bstar d) W hW_ne) - mkQ 4 5 (by decide)
               = mkQ 1 5 (by decide) - qdiv (det2 D_xi_Bstar d) W hW_ne := by
        rw [<- h15_45]
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((1 - qdiv (det2 D_xi_Bstar d) W hW_ne) - mkQ 4 5 (by decide))
                 - ((1 - mkQ 4 5 (by decide)) - qdiv (det2 D_xi_Bstar d) W hW_ne)
               = ((1 : QRat) - 1) + (mkQ 4 5 (by decide) - mkQ 4 5 (by decide))
                 + (qdiv (det2 D_xi_Bstar d) W hW_ne - qdiv (det2 D_xi_Bstar d) W hW_ne) := by qring
        rw [e, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero]
      rw [eqd, qsub_nonneg_iff] at hnn
      exact hnn
  . rw [hSlope]
    constructor
    . intro hle0
      have hdiv0 : qdiv (det2 D_xi_Bstar d) W hW_ne <= 0 := by
        rw [qdiv_le_iff hW_pos, qzero_mul]; exact hle0
      rw [<- qsub_nonneg_iff]
      have eqd : (1 - qdiv (det2 D_xi_Bstar d) W hW_ne) - 1
               = 0 - qdiv (det2 D_xi_Bstar d) W hW_ne := by
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((1 - qdiv (det2 D_xi_Bstar d) W hW_ne) - 1)
                 - (0 - qdiv (det2 D_xi_Bstar d) W hW_ne)
               = ((1 : QRat) - 1)
                 + (qdiv (det2 D_xi_Bstar d) W hW_ne - qdiv (det2 D_xi_Bstar d) W hW_ne) := by qring
        rw [e, qsub_self, qsub_self, qadd_zero]
      rw [eqd, qsub_nonneg_iff]
      exact hdiv0
    . intro hge1
      have hnn : 0 <= (1 - qdiv (det2 D_xi_Bstar d) W hW_ne) - 1 :=
        (qsub_nonneg_iff _ _).mpr hge1
      have eqd : (1 - qdiv (det2 D_xi_Bstar d) W hW_ne) - 1
               = 0 - qdiv (det2 D_xi_Bstar d) W hW_ne := by
        apply (qsub_eq_zero_iff _ _).mp
        have e : ((1 - qdiv (det2 D_xi_Bstar d) W hW_ne) - 1)
                 - (0 - qdiv (det2 D_xi_Bstar d) W hW_ne)
               = ((1 : QRat) - 1)
                 + (qdiv (det2 D_xi_Bstar d) W hW_ne - qdiv (det2 D_xi_Bstar d) W hW_ne) := by qring
        rw [e, qsub_self, qsub_self, qadd_zero]
      rw [eqd, qsub_nonneg_iff, qdiv_le_iff hW_pos, qzero_mul] at hnn
      exact hnn

/-! ## Section 4: Orthogonal Current `T` Floor & One-Sided Integrated Sign Criterion -/

/-- Orthogonal current decomposition and same-root `T` regularity floor
    (`x2a_connected_ward_schur.md` Section 3, lines 76-81):
    for `T = 1 + (normE_sq - normB_sq)/g + (c1_norm/g)*F` with `g > 0, eta > 0`,
    `normB_sq - normE_sq <= (1 - eta)*g` implies `T >= eta > 0` at `F = 0` (and
    `T >= eta / 2 > 0` across any candidate root tube `|F| <= eps_F` with
    `|c1_norm| * eps_F <= (eta / 2) * g`). -/
theorem orthogonal_current_root_floor
    (normE_sq normB_sq c1_norm g F eta eps_F : QRat)
    (hg : 0 < g) (heta : 0 < eta)
    (hSector : normB_sq - normE_sq <= (1 - eta) * g) :
    let hg_ne := qne_of_gt hg
    let T := 1 + qdiv (normE_sq - normB_sq) g hg_ne + qdiv c1_norm g hg_ne * F
    (g = normE_sq + normB_sq ->
      1 + qdiv (normE_sq - normB_sq) g hg_ne = qdiv (2 * normE_sq) g hg_ne)
    /\ (F = 0 -> eta <= T /\ 0 < T /\ Ne T 0)
    /\ (absQ F <= eps_F ->
        absQ c1_norm * eps_F <= qdiv eta 2 (by qnum) * g ->
        qdiv eta 2 (by qnum) <= T /\ 0 < T /\ Ne T 0) := by
  dsimp only
  have hg_ne : Ne g 0 := qne_of_gt hg
  have hbase_ge : eta <= 1 + qdiv (normE_sq - normB_sq) g hg_ne := by
    have hrewrite : 1 + qdiv (normE_sq - normB_sq) g hg_ne
                  = qdiv (g - (normB_sq - normE_sq)) g hg_ne := by
      rw [eq_qdiv_iff _ _ _ hg_ne, qadd_mul, qone_mul, qdiv_mul_cancel]
      apply (qsub_eq_zero_iff _ _).mp
      have e : (g + (normE_sq - normB_sq)) - (g - (normB_sq - normE_sq))
             = (g - g) + (normE_sq - normE_sq) + (normB_sq - normB_sq) := by qring
      rw [e, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero]
    rw [hrewrite, le_qdiv_iff hg]
    have hnn : 0 <= (1 - eta) * g - (normB_sq - normE_sq) := (qsub_nonneg_iff _ _).mpr hSector
    have eqd : (g - (normB_sq - normE_sq)) - eta * g
             = (1 - eta) * g - (normB_sq - normE_sq) := by
      apply (qsub_eq_zero_iff _ _).mp
      have e : ((g - (normB_sq - normE_sq)) - eta * g)
               - ((1 - eta) * g - (normB_sq - normE_sq))
             = (g - g) + (eta * g - eta * g) + (normB_sq - normB_sq) + (normE_sq - normE_sq) := by
        qring
      rw [e, qsub_self, qsub_self, qsub_self, qsub_self, qadd_zero, qadd_zero, qadd_zero]
    rw [<- qsub_nonneg_iff, eqd]
    exact hnn
  refine And.intro ?_ (And.intro ?_ ?_)
  . intro hsum
    rw [eq_qdiv_iff _ _ _ hg_ne, qadd_mul, qone_mul, qdiv_mul_cancel]
    have h1 : g + (normE_sq - normB_sq) = (normE_sq + normB_sq) + (normE_sq - normB_sq) := by
      rw [hsum]
    rw [h1]
    apply (qsub_eq_zero_iff _ _).mp
    have htwo : (2 : QRat) = 1 + 1 := by qnum
    rw [htwo]
    have e : ((normE_sq + normB_sq) + (normE_sq - normB_sq)) - ((1 + 1) * normE_sq)
           = (normE_sq - normE_sq) + (normE_sq - normE_sq) + (normB_sq - normB_sq) := by qring
    rw [e, qsub_self, qsub_self, qadd_zero, qadd_zero]
  . intro hF0
    rw [hF0, qmul_zero, qadd_zero]
    have hTpos : 0 < 1 + qdiv (normE_sq - normB_sq) g hg_ne := qlt_of_lt_of_le heta hbase_ge
    exact And.intro hbase_ge (And.intro hTpos (qne_of_gt hTpos))
  . intro hF_abs hTube
    have hneg_le_neg : forall x y : QRat, x <= y -> -y <= -x := by
      intro x y hxy
      rw [<- qsub_nonneg_iff]
      have eqd : (-x) - (-y) = y - x := by
        rw [qsub_eq_add_neg, qneg_neg, qadd_comm, <- qsub_eq_add_neg]
      rw [eqd, qsub_nonneg_iff]
      exact hxy
    have h0abs : forall z : QRat, 0 <= absQ z := by
      intro z
      have hp := absQ_le_iff.mp (qle_refl (absQ z))
      have hle2 : -absQ z <= absQ z := qle_trans hp.1 hp.2
      have hnn2 : 0 <= absQ z - (-absQ z) := (qsub_nonneg_iff _ _).mpr hle2
      have e2 : absQ z - (-absQ z) = 2 * absQ z := by
        have htwo : (2 : QRat) = 1 + 1 := by qnum
        rw [htwo, qadd_mul, qone_mul, qsub_eq_add_neg, qneg_neg]
      rw [e2] at hnn2
      have hm := qmul_le_mul_of_nonneg_left hnn2 (qle_of_lt (by qnum : 0 < mkQ 1 2 (by decide)))
      have hp1 : mkQ 1 2 (by decide) * 2 = 1 := by qnum
      rw [<- qmul_assoc, hp1, qone_mul, qmul_zero] at hm
      exact hm
    have hlow_eps : -(absQ c1_norm * eps_F) <= c1_norm * F := by
      have hpF := absQ_le_iff.mp hF_abs
      by_cases hc : 0 <= c1_norm
      . have habs : absQ c1_norm = c1_norm := by unfold absQ; rw [if_pos hc]
        rw [habs]
        have hm := qmul_le_mul_of_nonneg_left hpF.1 hc
        rw [qmul_neg] at hm
        exact hm
      . have habs : absQ c1_norm = -c1_norm := by unfold absQ; rw [if_neg hc]
        have hnc : 0 <= -c1_norm := by rw [<- habs]; exact h0abs c1_norm
        have hm := qmul_le_mul_of_nonneg_left hpF.2 hnc
        rw [qneg_mul] at hm
        have hm2 := hneg_le_neg _ _ hm
        rw [qneg_neg, <- habs] at hm2
        exact hm2
    have hlow_cf : -(qdiv eta 2 (by qnum) * g) <= c1_norm * F :=
      qle_trans (hneg_le_neg _ _ hTube) hlow_eps
    have hlow_div : -(qdiv eta 2 (by qnum)) <= qdiv c1_norm g hg_ne * F := by
      have hm := qmul_le_mul_of_nonneg_right hlow_cf (qle_of_lt (qinv_pos hg))
      have eL : -(qdiv eta 2 (by qnum) * g) * qinv g hg_ne
              = -(qdiv eta 2 (by qnum) * (g * qinv g hg_ne)) := by qring
      have eR : c1_norm * F * qinv g hg_ne = qdiv c1_norm g hg_ne * F := by
        unfold qdiv; qring
      rw [eL, qmul_qinv_cancel, qmul_one, eR] at hm
      exact hm
    have hsum_ge := qadd_le_add hbase_ge hlow_div
    have heta_half : eta + (-(qdiv eta 2 (by qnum))) = qdiv eta 2 (by qnum) := by
      have h2_ne : Ne (2 : QRat) 0 := by qnum
      have hmul : (eta + (-(qdiv eta 2 h2_ne))) * 2 = qdiv eta 2 h2_ne * 2 := by
        rw [qadd_mul, qneg_mul, qdiv_mul_cancel]
        have htwo : (2 : QRat) = 1 + 1 := by qnum
        rw [htwo, qmul_add, qmul_one, qadd_assoc, qadd_neg_cancel, qadd_zero]
      have hc := congrArg (fun t => t * qinv 2 h2_ne) hmul
      dsimp only at hc
      rw [qmul_assoc, qmul_qinv_cancel, qmul_one,
          qmul_assoc, qmul_qinv_cancel, qmul_one] at hc
      exact hc
    rw [heta_half] at hsum_ge
    have heta2_pos : 0 < qdiv eta 2 (by qnum) := qdiv_pos heta (by qnum)
    have hTpos : 0 < 1 + qdiv (normE_sq - normB_sq) g hg_ne + qdiv c1_norm g hg_ne * F :=
      qlt_of_lt_of_le heta2_pos hsum_ge
    exact And.intro hsum_ge (And.intro hTpos (qne_of_gt hTpos))

def sumScalars : List QRat -> QRat
  | [] => 0
  | x :: xs => x + sumScalars xs

/-- Subinterval `(width dt, average C_SW value csw)` for piecewise-integrated Eq. (3). -/
abbrev CswPiece := Prod QRat QRat

def totalWidth (ps : List CswPiece) : QRat :=
  sumScalars (ps.map Prod.fst)

def integratedCsw (ps : List CswPiece) : QRat :=
  sumScalars (ps.map fun p => p.1 * p.2)

def integratedFDelta (ps : List CswPiece) : QRat :=
  sumScalars (ps.map fun p => -(p.1 * p.2))

private theorem integratedFDelta_eq_neg (ps : List CswPiece) :
    integratedFDelta ps = -(integratedCsw ps) := by
  induction ps with
  | nil =>
    simp only [integratedFDelta, integratedCsw, List.map, sumScalars, qneg_zero]
  | cons p ps ih =>
    simp only [integratedFDelta, integratedCsw, List.map, sumScalars]
    rw [qneg_add]
    change -(p.1 * p.2) + integratedFDelta ps = -(p.1 * p.2) + -(integratedCsw ps)
    rw [ih]

/-- One-sided integrated sign criterion (`x2a_connected_ward_schur.md` Section 3 Eq. (3),
    lines 49-56):
    1. Directly: `F(m_0 + r) - F(m_0) >= mu * r`, `F(m_0) - F(m_0 - r) >= mu * r`, and
       `|F(m_0)| < mu * r` imply `F(m_0 - r) < 0 < F(m_0 + r)` strictly;
    2. Across any finite partition where `F` telescopes by `-dt_i * csw_i` (`F' = -C_SW`),
       the one-sided average bounds `(1/r) * sum(dt_i * csw_i) <= -mu` on `[m_0 - r, m_0]`
       and `[m_0, m_0 + r]` imply `F(m_0 - r) < 0 < F(m_0 + r)` even when `C_SW` is
       non-monotone and positive on subintervals (verified on an explicit 2-piece witness
       `csw = [-3, +1/2]` where `F' = -1/2 < 0` on half the interval!). -/
theorem one_sided_integrated_sign_gate
    (F_minus F_0 F_plus mu r : QRat)
    (leftPieces rightPieces : List CswPiece)
    (hr : 0 < r) :
    ((mu * r <= F_plus - F_0 /\ mu * r <= F_0 - F_minus /\ absQ F_0 < mu * r) ->
      F_minus < 0 /\ 0 < F_plus)
    /\ ((totalWidth leftPieces = r
         /\ totalWidth rightPieces = r
         /\ F_0 - F_minus = integratedFDelta leftPieces
         /\ F_plus - F_0 = integratedFDelta rightPieces
         /\ qdiv (integratedCsw leftPieces) r (qne_of_gt hr) <= -mu
         /\ qdiv (integratedCsw rightPieces) r (qne_of_gt hr) <= -mu
         /\ absQ F_0 < mu * r) ->
        F_minus < 0 /\ 0 < F_plus)
    /\ (let witness : List CswPiece :=
          [(mkQ 1 2 (by decide), -3), (mkQ 1 2 (by decide), mkQ 1 2 (by decide))]
        0 < (mkQ 1 2 (by decide) : QRat)
        /\ totalWidth witness = 1
        /\ qdiv (integratedCsw witness) 1 (by qnum) <= -1
        /\ (1 : QRat) * 1 <= integratedFDelta witness) := by
  have hdirect :
      (mu * r <= F_plus - F_0 /\ mu * r <= F_0 - F_minus /\ absQ F_0 < mu * r) ->
      F_minus < 0 /\ 0 < F_plus := by
    intro h
    have hp := absQ_lt_iff.mp h.2.2
    constructor
    . have hle : F_minus + mu * r <= F_0 := by
        have hm := qadd_le_add_right h.2.1 F_minus
        have er : (F_0 - F_minus) + F_minus = F_0 := by
          rw [qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
        rw [er, qadd_comm] at hm; exact hm
      have hlt : F_minus + mu * r < mu * r := qlt_of_le_of_lt hle hp.2
      have hsub := qadd_lt_add_of_lt_of_le hlt (qle_refl (-(mu * r)))
      rw [qadd_assoc, qadd_neg_cancel, qadd_zero] at hsub
      exact hsub
    . have hge : F_0 + mu * r <= F_plus := by
        have hm := qadd_le_add_right h.1 F_0
        have er : (F_plus - F_0) + F_0 = F_plus := by
          rw [qsub_eq_add_neg, qadd_assoc, qneg_add_cancel, qadd_zero]
        rw [er, qadd_comm] at hm; exact hm
      have hgt : 0 < F_0 + mu * r := by
        have hm := qadd_lt_add_of_lt_of_le hp.1 (qle_refl (mu * r))
        rw [qneg_add_cancel] at hm; exact hm
      exact qlt_of_lt_of_le hgt hge
  refine And.intro hdirect (And.intro ?_ ?_)
  . intro hpart
    apply hdirect
    refine And.intro ?_ (And.intro ?_ hpart.2.2.2.2.2.2)
    . rw [hpart.2.2.2.1, integratedFDelta_eq_neg]
      have hle : integratedCsw rightPieces <= (-mu) * r :=
        (qdiv_le_iff hr).mp hpart.2.2.2.2.2.1
      rw [qneg_mul] at hle
      rw [<- qsub_nonneg_iff]
      have eqd : -(integratedCsw rightPieces) - mu * r
               = (-(mu * r)) - integratedCsw rightPieces := by
        rw [qsub_eq_add_neg, qsub_eq_add_neg, qadd_comm]
      rw [eqd, qsub_nonneg_iff]
      exact hle
    . rw [hpart.2.2.1, integratedFDelta_eq_neg]
      have hle : integratedCsw leftPieces <= (-mu) * r :=
        (qdiv_le_iff hr).mp hpart.2.2.2.2.1
      rw [qneg_mul] at hle
      rw [<- qsub_nonneg_iff]
      have eqd : -(integratedCsw leftPieces) - mu * r
               = (-(mu * r)) - integratedCsw leftPieces := by
        rw [qsub_eq_add_neg, qsub_eq_add_neg, qadd_comm]
      rw [eqd, qsub_nonneg_iff]
      exact hle
  . dsimp only [totalWidth, integratedCsw, integratedFDelta, List.map, sumScalars]
    refine And.intro (by qnum) (And.intro (by qnum) (And.intro ?_ (by qnum)))
    rw [qdiv_le_iff (by qnum : 0 < (1 : QRat))]
    qnum

#print axioms frozen_residual_zero_and_root
#print axioms connected_cumulant_vac_invariance
#print axioms schur_slope_projection_identity
#print axioms ward_sigma_contact_cancellation
#print axioms ward_sigma_missing_contact_shift
#print axioms ward_defect_compact_slope_gate
#print axioms orthogonal_current_root_floor
#print axioms one_sided_integrated_sign_gate

end ConnectedWardSchur

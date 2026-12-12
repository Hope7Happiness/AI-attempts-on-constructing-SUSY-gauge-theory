import Std

/-
  AllDepthCalendarInduction.lean
  Task: cliff40-17 (Issue #151) -- All-depth calendar induction and summability in physical units
  Route: wilson_majorana | Frozen gate: C17
  Standalone Lean 4.19.0 formalization (complete kernel proofs, zero custom axioms, 100% 7-bit ASCII)
  kernel-checking the 12 public inductive, multiplicative-to-additive source-radius, telescoping-majorant,
  N_RG-uniform QPos summability, non-tautological 3-knob contraction, quantifier-order, and
  calendar-slope obstruction theorems of Theorems 1--3 in `all_depth_calendar_induction.md`.
-/

namespace WilsonMajorana.Cliff40Task17

/-! ## Section 1: Exact Integer/Natural Helpers and Nonnegative Rational (`QPos`) Arithmetic -/

def iAbs (x : Int) : Int :=
  if 0 <= x then x else -x

private theorem le_of_iAbs_sub_le {a b r : Int} (h : iAbs (a - b) <= r) :
    b - r <= a /\ a <= b + r := by
  unfold iAbs at h
  split at h <;> omega

private theorem iAbs_add_le (x y : Int) : iAbs (x + y) <= iAbs x + iAbs y := by
  unfold iAbs
  split <;> split <;> split <;> omega

def rangeSum (f : Nat -> Int) : Nat -> Int
  | 0 => 0
  | n + 1 => rangeSum f n + f n

def natRangeSum (f : Nat -> Nat) : Nat -> Nat
  | 0 => 0
  | n + 1 => natRangeSum f n + f n

private theorem natRangeSum_mono_len (f : Nat -> Nat) {s N : Nat} (hs : s <= N) :
    natRangeSum f s <= natRangeSum f N := by
  induction N with
  | zero =>
    have hs0 : s = 0 := by omega
    rw [hs0]
    exact Nat.le_refl _
  | succ N ih =>
    if heq : s = N + 1 then
      rw [heq]
      exact Nat.le_refl _
    else
      have hs' : s <= N := by omega
      have prev := ih hs'
      simp only [natRangeSum]
      omega

private theorem rangeSum_nonneg (f : Nat -> Int) (n : Nat) (h : forall k, k < n -> 0 <= f k) :
    0 <= rangeSum f n := by
  induction n with
  | zero => simp [rangeSum]
  | succ n ih =>
    have ih' := ih (fun k hk => h k (Nat.lt_succ_of_lt hk))
    have hn := h n (Nat.lt_succ_self n)
    simp [rangeSum]
    omega

private theorem rangeSum_le_of_le (f : Nat -> Int) (k m : Nat) (hkm : k <= m)
    (hnn : forall j, k <= j -> j < m -> 0 <= f j) :
    rangeSum f k <= rangeSum f m := by
  induction m with
  | zero =>
    have hk0 : k = 0 := by omega
    rw [hk0]
    exact Int.le_refl _
  | succ m ihm =>
    if heq : k = m + 1 then
      rw [heq]
      exact Int.le_refl _
    else
      have hkm' : k <= m := by omega
      have prev := ihm hkm' (fun j hj1 hj2 => hnn j hj1 (Nat.lt_succ_of_lt hj2))
      have hm_nn : 0 <= f m := hnn m hkm' (Nat.lt_succ_self m)
      simp [rangeSum]
      omega

def natPow (base : Nat) : Nat -> Nat
  | 0 => 1
  | n + 1 => natPow base n * base

private theorem natPow_pos {base : Nat} (hb : 0 < base) (n : Nat) : 0 < natPow base n := by
  induction n with
  | zero => simp [natPow]
  | succ n ih =>
    simp [natPow]
    exact Nat.mul_pos ih hb

private theorem natPow_one (n : Nat) : natPow 1 n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [natPow, ih]

private theorem natPow_mono_base {a b : Nat} (hab : a <= b) (n : Nat) :
    natPow a n <= natPow b n := by
  induction n with
  | zero => simp [natPow]
  | succ n ih =>
    simp only [natPow]
    exact Nat.mul_le_mul ih hab

private theorem int_mul_le_mul_of_nonneg_right {a b c : Int} (hab : a <= b) (hc : 0 <= c) :
    a * c <= b * c := by
  have hdiff : 0 <= b - a := by omega
  have hprod : 0 <= (b - a) * c := Int.mul_nonneg hdiff hc
  have hexp : (b - a) * c = b * c - a * c := Int.sub_mul b a c
  omega

private theorem int_le_of_mul_le_mul_pos_left {d x y : Int} (hd : 0 < d) (h : d * x <= d * y) :
    x <= y := by
  if hxy : x <= y then
    exact hxy
  else
    have hgt : 0 < x - y := by omega
    have hp : 0 < d * (x - y) := Int.mul_pos hd hgt
    rw [Int.mul_sub] at hp
    omega

private theorem lt_toNat_succ (z : Int) (hz : 0 <= z) : z < ((z.toNat + 1 : Nat) : Int) := by
  cases z with
  | ofNat n =>
    simp [Int.toNat]
    omega
  | negSucc n =>
    omega

/-- Exact nonnegative rational `num / den` (`den > 0`) for exact telescoping sums and
    `N_RG`-uniform multiplicative/additive recurrences. -/
structure QPos where
  num : Nat
  den : Nat
  den_pos : 0 < den

def qZero : QPos :=
  { num := 0, den := 1, den_pos := by decide }

def qOne : QPos :=
  { num := 1, den := 1, den_pos := by decide }

def qOfNat (n : Nat) : QPos :=
  { num := n, den := 1, den_pos := by decide }

def qScale (c : Nat) (x : QPos) : QPos :=
  { num := c * x.num, den := x.den, den_pos := x.den_pos }

def qAdd (x y : QPos) : QPos :=
  { num := x.num * y.den + y.num * x.den
    den := x.den * y.den
    den_pos := Nat.mul_pos x.den_pos y.den_pos }

def qMul (x y : QPos) : QPos :=
  { num := x.num * y.num
    den := x.den * y.den
    den_pos := Nat.mul_pos x.den_pos y.den_pos }

def qLe (x y : QPos) : Prop :=
  x.num * y.den <= y.num * x.den

def qLt (x y : QPos) : Prop :=
  x.num * y.den < y.num * x.den

def qEq (x y : QPos) : Prop :=
  x.num * y.den = y.num * x.den

private theorem qLe_refl (x : QPos) : qLe x x := by
  unfold qLe
  exact Nat.le_refl _

private theorem qLe_of_qEq {x y : QPos} (h : qEq x y) : qLe x y := by
  unfold qLe
  unfold qEq at h
  omega

private theorem qLe_of_qEq_symm {x y : QPos} (h : qEq x y) : qLe y x := by
  unfold qLe
  unfold qEq at h
  omega

private theorem qLe_trans {x y z : QPos} (hxy : qLe x y) (hyz : qLe y z) : qLe x z := by
  unfold qLe at *
  have h1 : (x.num * y.den) * z.den <= (y.num * x.den) * z.den :=
    Nat.mul_le_mul_right z.den hxy
  have h2 : (y.num * z.den) * x.den <= (z.num * y.den) * x.den :=
    Nat.mul_le_mul_right x.den hyz
  have e1 : (x.num * y.den) * z.den = (x.num * z.den) * y.den := by ac_rfl
  have e2 : (y.num * x.den) * z.den = (y.num * z.den) * x.den := by ac_rfl
  have e3 : (z.num * y.den) * x.den = (z.num * x.den) * y.den := by ac_rfl
  have h13 : (x.num * z.den) * y.den <= (z.num * x.den) * y.den := by omega
  exact Nat.le_of_mul_le_mul_right h13 y.den_pos

private theorem qScale_le_qScale (c : Nat) {x y : QPos} (h : qLe x y) :
    qLe (qScale c x) (qScale c y) := by
  unfold qLe qScale at *
  dsimp
  rw [Nat.mul_assoc, Nat.mul_assoc]
  exact Nat.mul_le_mul_left c h

private theorem qAdd_le_qAdd {a b c d : QPos} (hab : qLe a b) (hcd : qLe c d) :
    qLe (qAdd a c) (qAdd b d) := by
  unfold qLe qAdd at *
  dsimp
  have p1 : (a.num * b.den) * (c.den * d.den) <= (b.num * a.den) * (c.den * d.den) :=
    Nat.mul_le_mul_right (c.den * d.den) hab
  have p2 : (c.num * d.den) * (a.den * b.den) <= (d.num * c.den) * (a.den * b.den) :=
    Nat.mul_le_mul_right (a.den * b.den) hcd
  have id1 : (a.num * c.den + c.num * a.den) * (b.den * d.den) =
      (a.num * b.den) * (c.den * d.den) + (c.num * d.den) * (a.den * b.den) := by
    simp only [Nat.add_mul]
    ac_rfl
  have id2 : (b.num * d.den + d.num * b.den) * (a.den * c.den) =
      (b.num * a.den) * (c.den * d.den) + (d.num * c.den) * (a.den * b.den) := by
    simp only [Nat.add_mul]
    ac_rfl
  rw [id1, id2]
  exact Nat.add_le_add p1 p2

private theorem qMul_le_qMul {a b c d : QPos} (hab : qLe a b) (hcd : qLe c d) :
    qLe (qMul a c) (qMul b d) := by
  unfold qLe qMul at *
  dsimp
  have p := Nat.mul_le_mul hab hcd
  have idL : (a.num * c.num) * (b.den * d.den) = (a.num * b.den) * (c.num * d.den) := by ac_rfl
  have idR : (b.num * d.num) * (a.den * c.den) = (b.num * a.den) * (d.num * c.den) := by ac_rfl
  rw [idL, idR]
  exact p

private theorem qLe_cancel_add_right {a b c : QPos} (h : qLe (qAdd a c) (qAdd b c)) :
    qLe a b := by
  unfold qLe qAdd at *
  dsimp at h
  have idL : (a.num * c.den + c.num * a.den) * (b.den * c.den) =
      (a.num * b.den) * (c.den * c.den) + (c.num * a.den * b.den) * c.den := by
    simp only [Nat.add_mul]
    ac_rfl
  have idR : (b.num * c.den + c.num * b.den) * (a.den * c.den) =
      (b.num * a.den) * (c.den * c.den) + (c.num * a.den * b.den) * c.den := by
    simp only [Nat.add_mul]
    ac_rfl
  rw [idL, idR] at h
  have h1 : (a.num * b.den) * (c.den * c.den) <= (b.num * a.den) * (c.den * c.den) := by omega
  exact Nat.le_of_mul_le_mul_right h1 (Nat.mul_pos c.den_pos c.den_pos)

private theorem qAdd_qZero_right (x : QPos) : qEq (qAdd x qZero) x := by
  unfold qEq qAdd qZero
  dsimp
  simp

private theorem qMul_qZero_right (x : QPos) : qEq (qMul x qZero) qZero := by
  unfold qEq qMul qZero
  dsimp
  simp

private theorem qMul_qOne_left (x : QPos) : qEq (qMul qOne x) x := by
  unfold qEq qMul qOne
  dsimp
  simp

private theorem qScale_two_eq_add (x : QPos) : qEq (qScale 2 x) (qAdd x x) := by
  unfold qEq qScale qAdd
  dsimp
  have htwo : 2 * x.num = x.num + x.num := by omega
  rw [htwo]
  simp only [Nat.add_mul]
  ac_rfl

private theorem qAdd_assoc_eq (a b c : QPos) : qEq (qAdd (qAdd a b) c) (qAdd a (qAdd b c)) := by
  unfold qEq qAdd
  dsimp
  simp only [Nat.add_mul]
  ac_rfl

private theorem qMul_comm_eq (a b : QPos) : qEq (qMul a b) (qMul b a) := by
  unfold qEq qMul
  dsimp
  ac_rfl

private theorem qMul_qAdd_left_eq (a b c : QPos) :
    qEq (qMul (qAdd a b) c) (qAdd (qMul a c) (qMul b c)) := by
  unfold qEq qMul qAdd
  dsimp
  simp only [Nat.add_mul]
  ac_rfl

private theorem qMul_qAdd_right_eq (c a b : QPos) :
    qEq (qMul c (qAdd a b)) (qAdd (qMul c a) (qMul c b)) := by
  unfold qEq qMul qAdd
  dsimp
  simp only [Nat.mul_add, Nat.add_mul]
  ac_rfl

def qSum (f : Nat -> QPos) : Nat -> QPos
  | 0 => qZero
  | n + 1 => qAdd (qSum f n) (f n)

private theorem qSum_qOfNat (f : Nat -> Nat) (N : Nat) :
    qEq (qSum (fun k => qOfNat (f k)) N) (qOfNat (natRangeSum f N)) := by
  induction N with
  | zero =>
    unfold qEq qSum qZero qOfNat natRangeSum
    dsimp
  | succ N ih =>
    let S := qSum (fun k => qOfNat (f k)) N
    have hih : S.num = natRangeSum f N * S.den := by
      change S.num * 1 = natRangeSum f N * S.den at ih
      rw [Nat.mul_one] at ih
      exact ih
    change (S.num * 1 + f N * S.den) * 1 = (natRangeSum f N + f N) * (S.den * 1)
    simp only [Nat.mul_one]
    rw [hih, Nat.add_mul]

private theorem qSum_qScale (c : Nat) (g : Nat -> QPos) (N : Nat) :
    qEq (qSum (fun k => qScale c (g k)) N) (qScale c (qSum g N)) := by
  induction N with
  | zero =>
    unfold qEq qSum qZero qScale
    dsimp
  | succ N ih =>
    unfold qEq at ih
    unfold qEq qSum qAdd qScale
    dsimp at ih |-
    let S := qSum g N
    let L := qSum (fun k => qScale c (g k)) N
    have hih : L.num * S.den = c * S.num * L.den := ih
    change (L.num * (g N).den + c * (g N).num * L.den) * (S.den * (g N).den) =
      c * (S.num * (g N).den + (g N).num * S.den) * (L.den * (g N).den)
    simp only [Nat.add_mul, Nat.mul_add]
    have t1 : L.num * (g N).den * (S.den * (g N).den) =
        (L.num * S.den) * ((g N).den * (g N).den) := by ac_rfl
    have t2 : c * (S.num * (g N).den) * (L.den * (g N).den) =
        (c * S.num * L.den) * ((g N).den * (g N).den) := by ac_rfl
    have t3 : c * (g N).num * L.den * (S.den * (g N).den) =
        c * ((g N).num * S.den) * (L.den * (g N).den) := by ac_rfl
    rw [t1, hih, t2, t3]

private theorem qSum_qMul_const (c : QPos) (g : Nat -> QPos) (N : Nat) :
    qEq (qSum (fun k => qMul c (g k)) N) (qMul c (qSum g N)) := by
  induction N with
  | zero =>
    unfold qEq qSum qZero qMul
    dsimp
    simp
  | succ N ih =>
    unfold qEq at ih
    unfold qEq qSum qAdd qMul
    dsimp at ih |-
    let S := qSum g N
    let L := qSum (fun k => qMul c (g k)) N
    have hih : L.num * (c.den * S.den) = c.num * S.num * L.den := ih
    change (L.num * (c.den * (g N).den) + c.num * (g N).num * L.den) * (c.den * (S.den * (g N).den)) =
      c.num * (S.num * (g N).den + (g N).num * S.den) * (L.den * (c.den * (g N).den))
    simp only [Nat.add_mul, Nat.mul_add]
    have t1 : L.num * (c.den * (g N).den) * (c.den * (S.den * (g N).den)) =
        (L.num * (c.den * S.den)) * (c.den * (g N).den * (g N).den) := by ac_rfl
    have t2 : c.num * (S.num * (g N).den) * (L.den * (c.den * (g N).den)) =
        (c.num * S.num * L.den) * (c.den * (g N).den * (g N).den) := by ac_rfl
    have t3 : c.num * (g N).num * L.den * (c.den * (S.den * (g N).den)) =
        c.num * ((g N).num * S.den) * (L.den * (c.den * (g N).den)) := by ac_rfl
    rw [t1, hih, t2, t3]

/-! ## Section 2: Nine-Component All-Depth State Box Invariance (Theorem 1) -/

/-- Public Theorem 1 (Multiplicative-to-Additive Source-Radius Step Inequality):
    Equation (9)'s multiplicative step law `r_s >= r_{s+1} / (1 + num / den)`
    (written `(den + num) * rSrcCur >= den * rSrcNext`) together with `rSrcCur <= rSrcNext <= rSrcUV`
    and `den * lossSrc >= rSrcUV * num` implies both
    `den * rSrcCur >= den * rSrcNext - rSrcUV * num` and `rSrcNext - lossSrc <= rSrcCur`. -/
theorem multiplicative_sourceRadius_step_loss
    (den num rSrcCur rSrcNext rSrcUV lossSrc : Int)
    (hden : 0 < den)
    (hnum : 0 <= num)
    (hmono : rSrcCur <= rSrcNext)
    (huv : rSrcNext <= rSrcUV)
    (hmult : (den + num) * rSrcCur >= den * rSrcNext)
    (hloss : den * lossSrc >= rSrcUV * num) :
    den * rSrcCur >= den * rSrcNext - rSrcUV * num /\
    rSrcNext - lossSrc <= rSrcCur := by
  have hcur_uv : rSrcCur <= rSrcUV := by omega
  have hprod : rSrcCur * num <= rSrcUV * num := int_mul_le_mul_of_nonneg_right hcur_uv hnum
  have hexp : (den + num) * rSrcCur = den * rSrcCur + rSrcCur * num := by
    rw [Int.add_mul, Int.mul_comm num rSrcCur]
  have h1 : den * rSrcNext - rSrcUV * num <= den * rSrcCur := by omega
  have h2_mul : den * (rSrcNext - lossSrc) <= den * rSrcCur := by
    rw [Int.mul_sub]
    omega
  exact And.intro h1 (int_le_of_mul_le_mul_pos_left hden h2_mul)

/-- Nine-component scale state at height `s`:
  1. `bVal`, `bDev`: coupling and two-loop center deviation,
  2. `zDev`: log fermion wavefunction deviation,
  3. `muAbs`: subtracted relevant gluino mass magnitude,
  4. `opDev`, `gap`: `(N_RG - s)`-step reference operator deviation and fluctuation gap,
  5. `eps`: connected `Rep` polymer activity norm,
  6. `hRes`: cumulative Lie-jet analyticity reserve,
  7. `rCollar`: small-field curvature collar,
  8. `rSrc`: physically rescaled source-radius margin,
  9. `remForce`, `remIrr`, `remCT`, `remLF`: accumulated physical-unit remainders. -/
structure CalendarState where
  bVal : Int
  bDev : Int
  zDev : Int
  muAbs : Int
  opDev : Int
  gap : Int
  eps : Int
  hRes : Int
  rCollar : Int
  rSrc : Int
  remForce : Int
  remIrr : Int
  remCT : Int
  remLF : Int

/-- Level-only box specification independent of UV depth `N_RG`, including both the
    one-loop guide `hatB` and the deterministic two-loop center `barB`. -/
structure BoxSpec where
  hatB : Nat -> Int
  barB : Nat -> Int
  rB : Int
  rZ : Int
  rMu : Int
  opMax : Int
  cOpMu : Int
  opCouplingBudget : Int
  gammaRef : Int
  gammaFloor : Int
  epsMax : Int
  hFloor : Int
  hUV : Int
  rCollarCap : Int
  rSrcFloor : Int
  rSrcUV : Int
  mForce : Int
  mIrr : Int
  mCT : Int
  mLF : Int

/-- Admitted 9-component state box `B_s(beta_ref)` (Equation (8) + remainder majorants (18)). -/
structure AdmittedState (B : BoxSpec) (s : Nat) (st : CalendarState) : Prop where
  b_band_lo : 3 * B.hatB s <= 4 * st.bVal
  b_band_hi : 4 * st.bVal <= 5 * B.hatB s
  b_dev : iAbs (st.bVal - B.barB s) <= st.bDev /\ st.bDev <= B.rB
  z_dev : 0 <= st.zDev /\ st.zDev <= B.rZ
  mu_box : 0 <= st.muAbs /\ st.muAbs <= B.rMu
  op_dev : 0 <= st.opDev /\ st.opDev <= B.opMax
  gap_ok : B.gammaFloor <= st.gap
  eps_box : 0 <= st.eps /\ st.eps <= B.epsMax
  h_box : B.hFloor <= st.hRes /\ st.hRes <= B.hUV
  collar_box : 0 <= st.rCollar /\ st.rCollar <= B.rCollarCap
  src_box : B.rSrcFloor <= st.rSrc /\ st.rSrc <= B.rSrcUV
  rem_bounds :
    0 <= st.remForce /\ st.remForce <= B.mForce /\
    0 <= st.remIrr /\ st.remIrr <= B.mIrr /\
    0 <= st.remCT /\ st.remCT <= B.mCT /\
    0 <= st.remLF /\ st.remLF <= B.mLF

/-- Conditional one-step downward RG transition contract (`s + 1 -> s`):
    - `b_band` is DERIVED at every scale from `|bVal - barB s| <= bDev <= rB` and `center_band`;
    - `rCollar <= rCollarCap` is PROPAGATED inductively across scales from the single IR entrance
      bound `(traj 0).rCollar <= B.rCollarCap` and monotonicity `(traj (s+1)).rCollar <= (traj s).rCollar`
      (matching `d/db(b^{-1/2}(log b)^2) < 0` for `b >= 64`);
    - `rSrc` uses the MULTIPLICATIVE recurrence `(srcDen + srcNum) * rSrc_s >= srcDen * rSrc_{s+1}`,
      using the inductive bound `(traj (s+1)).rSrc <= B.rSrcUV` via `multiplicative_sourceRadius_step_loss`. -/
structure StepContract (B : BoxSpec) (N_RG : Nat) (traj : Nat -> CalendarState)
    (srcNum srcDen lossJet lossSrc dForce dIrr dCT dLF : Nat -> Int) : Prop where
  margins :
    2 * B.gammaFloor <= B.gammaRef /\
    B.opMax + B.rCollarCap + B.rMu <= B.gammaRef - B.gammaFloor /\
    0 <= B.opMax /\ 0 <= B.cOpMu /\ 0 <= B.opCouplingBudget /\
    B.opCouplingBudget + 5 * B.cOpMu * B.rMu <= 2 * B.opMax /\
    0 <= B.epsMax /\
    B.hUV - B.hFloor >= rangeSum lossJet N_RG /\
    B.rSrcUV - B.rSrcFloor >= rangeSum lossSrc N_RG /\
    rangeSum dForce N_RG <= B.mForce /\
    rangeSum dIrr N_RG <= B.mIrr /\
    rangeSum dCT N_RG <= B.mCT /\
    rangeSum dLF N_RG <= B.mLF
  center_band : forall s, s <= N_RG ->
    4 * B.rB <= B.hatB s /\
    B.hatB s <= B.barB s /\
    4 * (B.barB s + B.rB) <= 5 * B.hatB s
  collar_ir :
    0 <= (traj 0).rCollar /\ (traj 0).rCollar <= B.rCollarCap
  collar_mono : forall s, s < N_RG ->
    0 <= (traj (s + 1)).rCollar /\ (traj (s + 1)).rCollar <= (traj s).rCollar
  uv_base :
    iAbs ((traj N_RG).bVal - B.barB N_RG) <= (traj N_RG).bDev /\
    (traj N_RG).bDev <= B.rB /\
    0 <= (traj N_RG).zDev /\ (traj N_RG).zDev <= B.rZ /\
    0 <= (traj N_RG).muAbs /\ (traj N_RG).muAbs <= B.rMu /\
    0 <= (traj N_RG).opDev /\ (traj N_RG).opDev <= B.opMax /\
    (traj N_RG).gap >= B.gammaRef - (traj N_RG).opDev - (traj N_RG).rCollar - (traj N_RG).muAbs /\
    (traj N_RG).eps = 0 /\
    (traj N_RG).hRes = B.hUV /\
    (traj N_RG).rSrc = B.rSrcUV /\
    (traj N_RG).remForce = 0 /\ (traj N_RG).remIrr = 0 /\
    (traj N_RG).remCT = 0 /\ (traj N_RG).remLF = 0
  step_nonneg : forall k, k < N_RG ->
    0 < srcDen k /\ 0 <= srcNum k /\
    srcDen k * lossSrc k >= B.rSrcUV * srcNum k /\
    0 <= lossJet k /\ 0 <= lossSrc k /\
    0 <= dForce k /\ 0 <= dIrr k /\ 0 <= dCT k /\ 0 <= dLF k
  downward_step : forall s, s < N_RG ->
    (iAbs ((traj s).bVal - B.barB s) <= (traj s).bDev /\ (traj s).bDev <= B.rB) /\
    (0 <= (traj s).zDev /\ (traj s).zDev <= B.rZ) /\
    (0 <= (traj s).muAbs /\ (traj s).muAbs <= B.rMu) /\
    (0 <= (traj s).opDev /\
      5 * (traj s).opDev <=
        3 * (traj (s + 1)).opDev + B.opCouplingBudget + 5 * B.cOpMu * (traj (s + 1)).muAbs) /\
    ((traj s).gap >= B.gammaRef - (traj s).opDev - (traj s).rCollar - (traj s).muAbs) /\
    (0 <= (traj s).eps /\ 3 * (traj s).eps <= (traj (s + 1)).eps + 2 * B.epsMax) /\
    ((traj (s + 1)).hRes - lossJet (N_RG - 1 - s) <= (traj s).hRes /\ (traj s).hRes <= (traj (s + 1)).hRes) /\
    (((srcDen (N_RG - 1 - s) + srcNum (N_RG - 1 - s)) * (traj s).rSrc >=
        srcDen (N_RG - 1 - s) * (traj (s + 1)).rSrc) /\
      (traj s).rSrc <= (traj (s + 1)).rSrc) /\
    ((traj s).remForce = (traj (s + 1)).remForce + dForce (N_RG - 1 - s)) /\
    ((traj s).remIrr = (traj (s + 1)).remIrr + dIrr (N_RG - 1 - s)) /\
    ((traj s).remCT = (traj (s + 1)).remCT + dCT (N_RG - 1 - s)) /\
    ((traj s).remLF = (traj (s + 1)).remLF + dLF (N_RG - 1 - s))

private theorem collar_propagated (B : BoxSpec) (N_RG : Nat) (traj : Nat -> CalendarState)
    (srcNum srcDen lossJet lossSrc dForce dIrr dCT dLF : Nat -> Int)
    (H : StepContract B N_RG traj srcNum srcDen lossJet lossSrc dForce dIrr dCT dLF) :
    forall s, s <= N_RG -> 0 <= (traj s).rCollar /\ (traj s).rCollar <= B.rCollarCap := by
  intro s hs
  induction s with
  | zero => exact H.collar_ir
  | succ s ih =>
    have hs_lt : s < N_RG := Nat.lt_of_succ_le hs
    have prev := ih (Nat.le_of_lt hs_lt)
    have hm := H.collar_mono s hs_lt
    omega

private theorem bBand_from_center (B : BoxSpec) (s : Nat) (st : CalendarState)
    (hcb : 4 * B.rB <= B.hatB s /\ B.hatB s <= B.barB s /\ 4 * (B.barB s + B.rB) <= 5 * B.hatB s)
    (hdev : iAbs (st.bVal - B.barB s) <= st.bDev /\ st.bDev <= B.rB) :
    3 * B.hatB s <= 4 * st.bVal /\ 4 * st.bVal <= 5 * B.hatB s := by
  have habs : iAbs (st.bVal - B.barB s) <= B.rB := by omega
  have hlu := le_of_iAbs_sub_le habs
  omega

private theorem downward_aux (B : BoxSpec) (N_RG : Nat) (traj : Nat -> CalendarState)
    (srcNum srcDen lossJet lossSrc dForce dIrr dCT dLF : Nat -> Int)
    (H : StepContract B N_RG traj srcNum srcDen lossJet lossSrc dForce dIrr dCT dLF) :
    forall k, k <= N_RG ->
      AdmittedState B (N_RG - k) (traj (N_RG - k)) /\
      B.hUV - rangeSum lossJet k <= (traj (N_RG - k)).hRes /\
      B.rSrcUV - rangeSum lossSrc k <= (traj (N_RG - k)).rSrc /\
      (traj (N_RG - k)).remForce = rangeSum dForce k /\
      (traj (N_RG - k)).remIrr = rangeSum dIrr k /\
      (traj (N_RG - k)).remCT = rangeSum dCT k /\
      (traj (N_RG - k)).remLF = rangeSum dLF k := by
  intro k hk
  have hjN : 0 <= rangeSum lossJet N_RG :=
    rangeSum_nonneg lossJet N_RG (fun j hj => (H.step_nonneg j hj).2.2.2.1)
  have hsN : 0 <= rangeSum lossSrc N_RG :=
    rangeSum_nonneg lossSrc N_RG (fun j hj => (H.step_nonneg j hj).2.2.2.2.1)
  have hfN : 0 <= rangeSum dForce N_RG :=
    rangeSum_nonneg dForce N_RG (fun j hj => (H.step_nonneg j hj).2.2.2.2.2.1)
  have hiN : 0 <= rangeSum dIrr N_RG :=
    rangeSum_nonneg dIrr N_RG (fun j hj => (H.step_nonneg j hj).2.2.2.2.2.2.1)
  have hcN : 0 <= rangeSum dCT N_RG :=
    rangeSum_nonneg dCT N_RG (fun j hj => (H.step_nonneg j hj).2.2.2.2.2.2.2.1)
  have hlN : 0 <= rangeSum dLF N_RG :=
    rangeSum_nonneg dLF N_RG (fun j hj => (H.step_nonneg j hj).2.2.2.2.2.2.2.2)
  induction k with
  | zero =>
    simp only [Nat.sub_zero, rangeSum]
    have hm := H.margins
    have hu := H.uv_base
    have hcol := collar_propagated B N_RG traj srcNum srcDen lossJet lossSrc dForce dIrr dCT dLF H N_RG (Nat.le_refl N_RG)
    have hband := bBand_from_center B N_RG (traj N_RG) (H.center_band N_RG (Nat.le_refl N_RG)) (And.intro hu.1 hu.2.1)
    refine And.intro ?_ ?_
    . exact {
        b_band_lo := hband.1
        b_band_hi := hband.2
        b_dev := And.intro hu.1 hu.2.1
        z_dev := by omega
        mu_box := by omega
        op_dev := by omega
        gap_ok := by omega
        eps_box := by omega
        h_box := by omega
        collar_box := hcol
        src_box := by omega
        rem_bounds := by omega
      }
    . omega
  | succ k ih =>
    have hk_lt : k < N_RG := Nat.lt_of_succ_le hk
    have prev := ih (Nat.le_of_lt hk_lt)
    let s := N_RG - (k + 1)
    have hs_lt : s < N_RG := by omega
    have hs_le : s <= N_RG := Nat.le_of_lt hs_lt
    have hs_def : N_RG - (k + 1) = s := rfl
    have hs_succ : N_RG - k = s + 1 := by omega
    have hidx : N_RG - 1 - s = k := by omega
    rw [hs_succ] at prev
    rw [hs_def]
    have hstep := H.downward_step s hs_lt
    rw [hidx] at hstep
    have hnn := H.step_nonneg k hk_lt
    have hm := H.margins
    have hcol := collar_propagated B N_RG traj srcNum srcDen lossJet lossSrc dForce dIrr dCT dLF H s hs_le
    have hband := bBand_from_center B s (traj s) (H.center_band s hs_le) hstep.1
    have hsrc_step := multiplicative_sourceRadius_step_loss
      (srcDen k) (srcNum k) (traj s).rSrc (traj (s + 1)).rSrc B.rSrcUV (lossSrc k)
      hnn.1 hnn.2.1 hstep.2.2.2.2.2.2.2.1.2 prev.1.src_box.2 hstep.2.2.2.2.2.2.2.1.1 hnn.2.2.1
    have hremF_nn : 0 <= rangeSum dForce (k + 1) :=
      rangeSum_nonneg dForce (k + 1) (fun j hj => (H.step_nonneg j (Nat.lt_of_lt_of_le hj hk)).2.2.2.2.2.1)
    have hremI_nn : 0 <= rangeSum dIrr (k + 1) :=
      rangeSum_nonneg dIrr (k + 1) (fun j hj => (H.step_nonneg j (Nat.lt_of_lt_of_le hj hk)).2.2.2.2.2.2.1)
    have hremC_nn : 0 <= rangeSum dCT (k + 1) :=
      rangeSum_nonneg dCT (k + 1) (fun j hj => (H.step_nonneg j (Nat.lt_of_lt_of_le hj hk)).2.2.2.2.2.2.2.1)
    have hremL_nn : 0 <= rangeSum dLF (k + 1) :=
      rangeSum_nonneg dLF (k + 1) (fun j hj => (H.step_nonneg j (Nat.lt_of_lt_of_le hj hk)).2.2.2.2.2.2.2.2)
    have hremF_le : rangeSum dForce (k + 1) <= rangeSum dForce N_RG :=
      rangeSum_le_of_le dForce (k + 1) N_RG hk (fun j _ hj => (H.step_nonneg j hj).2.2.2.2.2.1)
    have hremI_le : rangeSum dIrr (k + 1) <= rangeSum dIrr N_RG :=
      rangeSum_le_of_le dIrr (k + 1) N_RG hk (fun j _ hj => (H.step_nonneg j hj).2.2.2.2.2.2.1)
    have hremC_le : rangeSum dCT (k + 1) <= rangeSum dCT N_RG :=
      rangeSum_le_of_le dCT (k + 1) N_RG hk (fun j _ hj => (H.step_nonneg j hj).2.2.2.2.2.2.2.1)
    have hremL_le : rangeSum dLF (k + 1) <= rangeSum dLF N_RG :=
      rangeSum_le_of_le dLF (k + 1) N_RG hk (fun j _ hj => (H.step_nonneg j hj).2.2.2.2.2.2.2.2)
    have hjet_le : rangeSum lossJet (k + 1) <= rangeSum lossJet N_RG :=
      rangeSum_le_of_le lossJet (k + 1) N_RG hk (fun j _ hj => (H.step_nonneg j hj).2.2.2.1)
    have hsrc_le : rangeSum lossSrc (k + 1) <= rangeSum lossSrc N_RG :=
      rangeSum_le_of_le lossSrc (k + 1) N_RG hk (fun j _ hj => (H.step_nonneg j hj).2.2.2.2.1)
    have hop_prev := prev.1.op_dev
    have hmu_prev := prev.1.mu_box
    have hmu_force : 5 * B.cOpMu * (traj (s + 1)).muAbs <= 5 * B.cOpMu * B.rMu :=
      Int.mul_le_mul_of_nonneg_left hmu_prev.2 (by omega)
    have heps_prev := prev.1.eps_box
    have hh_prev := prev.1.h_box
    have hsrc_prev := prev.1.src_box
    simp only [rangeSum] at hjet_le hsrc_le hremF_nn hremI_nn hremC_nn hremL_nn hremF_le hremI_le hremC_le hremL_le |-
    refine And.intro ?_ ?_
    . exact {
        b_band_lo := hband.1
        b_band_hi := hband.2
        b_dev := hstep.1
        z_dev := hstep.2.1
        mu_box := hstep.2.2.1
        op_dev := by omega
        gap_ok := by omega
        eps_box := by omega
        h_box := by omega
        collar_box := hcol
        src_box := by omega
        rem_bounds := by omega
      }
    . omega

/-- Public Theorem 2 (Core 9-Component Invariance): Under `StepContract`, EVERY intermediate scale
    `0 <= s <= N_RG` belongs to the `N_RG`-independent admitted state box `AdmittedState B s (traj s)`. -/
theorem allDepth_stateBox_invariance
    (B : BoxSpec) (N_RG : Nat) (traj : Nat -> CalendarState)
    (srcNum srcDen lossJet lossSrc dForce dIrr dCT dLF : Nat -> Int)
    (H : StepContract B N_RG traj srcNum srcDen lossJet lossSrc dForce dIrr dCT dLF) :
    forall s, s <= N_RG -> AdmittedState B s (traj s) := by
  intro s hs
  have hk : N_RG - s <= N_RG := by omega
  have haux := (downward_aux B N_RG traj srcNum srcDen lossJet lossSrc dForce dIrr dCT dLF H (N_RG - s) hk).1
  have heq : N_RG - (N_RG - s) = s := by omega
  rw [heq] at haux
  exact haux

/-! ## Section 3: Convergent Telescoping, `N_RG`-Uniform `QPos` Summability, and Geometric Majorants -/

def invSqTerm (B0 : Nat) (k : Nat) : QPos :=
  { num := 1
    den := (B0 + k + 1) * (B0 + k + 1)
    den_pos := Nat.mul_pos (by omega) (by omega) }

def invRectTerm (B0 : Nat) (hB0 : 0 < B0) (k : Nat) : QPos :=
  { num := 1
    den := (B0 + k) * (B0 + k + 1)
    den_pos := Nat.mul_pos (by omega) (by omega) }

def teleClosedForm (B0 : Nat) (hB0 : 0 < B0) (N : Nat) : QPos :=
  { num := N
    den := B0 * (B0 + N)
    den_pos := Nat.mul_pos hB0 (by omega) }

def oneOverB0 (B0 : Nat) (hB0 : 0 < B0) : QPos :=
  { num := 1, den := B0, den_pos := hB0 }

private theorem invSq_le_invRect (B0 : Nat) (hB0 : 0 < B0) (k : Nat) :
    qLe (invSqTerm B0 k) (invRectTerm B0 hB0 k) := by
  unfold qLe invSqTerm invRectTerm
  dsimp
  rw [Nat.one_mul, Nat.one_mul]
  exact Nat.mul_le_mul_right (B0 + k + 1) (by omega)

private theorem invRect_sum_closed (B0 : Nat) (hB0 : 0 < B0) (N : Nat) :
    qEq (qSum (invRectTerm B0 hB0) N) (teleClosedForm B0 hB0 N) := by
  induction N with
  | zero =>
    unfold qEq qSum qZero teleClosedForm
    dsimp
    simp
  | succ N ih =>
    unfold qEq at ih
    unfold qEq qSum qAdd invRectTerm teleClosedForm
    dsimp
    let S := qSum (invRectTerm B0 hB0) N
    have hih : S.num * (B0 * (B0 + N)) = N * S.den := ih
    rw [Nat.one_mul]
    have lhs_eq :
        (S.num * ((B0 + N) * (B0 + N + 1)) + S.den) * (B0 * (B0 + (N + 1))) =
        (S.num * (B0 * (B0 + N))) * ((B0 + N + 1) * (B0 + N + 1)) + S.den * (B0 * (B0 + N + 1)) := by
      have add1 : B0 + (N + 1) = B0 + N + 1 := by omega
      rw [add1, Nat.add_mul]
      have m1 : (S.num * ((B0 + N) * (B0 + N + 1))) * (B0 * (B0 + N + 1)) =
          (S.num * (B0 * (B0 + N))) * ((B0 + N + 1) * (B0 + N + 1)) := by
        ac_rfl
      rw [m1]
    have rhs_eq :
        (N + 1) * (S.den * ((B0 + N) * (B0 + N + 1))) =
        (N * S.den) * ((B0 + N + 1) * (B0 + N + 1)) + S.den * (B0 * (B0 + N + 1)) := by
      have fac : (N + 1) * (B0 + N) = N * (B0 + N + 1) + B0 := by
        rw [Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_one]
        omega
      have step2 : (N + 1) * ((B0 + N) * (B0 + N + 1)) =
          N * ((B0 + N + 1) * (B0 + N + 1)) + B0 * (B0 + N + 1) := by
        rw [<- Nat.mul_assoc, fac, Nat.add_mul, Nat.mul_assoc]
      rw [<- Nat.mul_assoc (N + 1) S.den, Nat.mul_comm (N + 1) S.den, Nat.mul_assoc S.den,
          step2, Nat.mul_add, <- Nat.mul_assoc S.den N, Nat.mul_comm S.den N]
    change (S.num * ((B0 + N) * (B0 + N + 1)) + S.den) * (B0 * (B0 + (N + 1))) =
      (N + 1) * (S.den * ((B0 + N) * (B0 + N + 1)))
    rw [lhs_eq, hih, rhs_eq]

/-- Public Theorem 3 (Exact Telescoping Majorant, integer `p_* = 2` case of Lemma 2.1(1)):
    For every `B0 >= 1` and UV depth `N_RG`,
    `sum_{s=1}^{N_RG} 1 / (B0 + s)^2 <= sum_{s=0}^{N_RG - 1} 1 / ((B0 + s)(B0 + s + 1))`
    `= N_RG / (B0 * (B0 + N_RG)) < 1 / B0`. -/
theorem inverseSquare_telescope_bound (B0 : Nat) (hB0 : 0 < B0) (N_RG : Nat) :
    qLe (qSum (invSqTerm B0) N_RG) (teleClosedForm B0 hB0 N_RG) /\
    qEq (qSum (invRectTerm B0 hB0) N_RG) (teleClosedForm B0 hB0 N_RG) /\
    qLt (teleClosedForm B0 hB0 N_RG) (oneOverB0 B0 hB0) := by
  have hsum_le : qLe (qSum (invSqTerm B0) N_RG) (qSum (invRectTerm B0 hB0) N_RG) := by
    induction N_RG with
    | zero =>
      unfold qLe qSum qZero
      omega
    | succ n ih =>
      exact qAdd_le_qAdd ih (invSq_le_invRect B0 hB0 n)
  have heq := invRect_sum_closed B0 hB0 N_RG
  refine And.intro (qLe_trans hsum_le (qLe_of_qEq heq)) (And.intro heq ?_)
  unfold qLt teleClosedForm oneOverB0
  dsimp
  rw [Nat.one_mul, Nat.mul_add, Nat.mul_comm B0 N_RG]
  have hb0_sq : 0 < B0 * B0 := Nat.mul_pos hB0 hB0
  omega

private theorem qSum_bounded_by_invSq (B0 C N : Nat) (hB0 : 0 < B0) (g : Nat -> QPos)
    (hg : forall k, k < N -> qLe (g k) (qScale C (invSqTerm B0 k))) :
    qLe (qSum g N) (qScale C (oneOverB0 B0 hB0)) := by
  have hpoint : qLe (qSum g N) (qSum (fun k => qScale C (invSqTerm B0 k)) N) := by
    induction N with
    | zero =>
      unfold qLe qSum qZero
      omega
    | succ n ih =>
      exact qAdd_le_qAdd
        (ih (fun k hk => hg k (Nat.lt_succ_of_lt hk)))
        (hg n (Nat.lt_succ_self n))
  have hsc := qLe_of_qEq (qSum_qScale C (invSqTerm B0) N)
  have htele := inverseSquare_telescope_bound B0 hB0 N
  have hlt_le : qLe (teleClosedForm B0 hB0 N) (oneOverB0 B0 hB0) := by
    unfold qLe
    have hlt := htele.2.2
    unfold qLt at hlt
    omega
  have h1 : qLe (qSum (invSqTerm B0) N) (oneOverB0 B0 hB0) := qLe_trans htele.1 hlt_le
  have h2 : qLe (qScale C (qSum (invSqTerm B0) N)) (qScale C (oneOverB0 B0 hB0)) :=
    qScale_le_qScale C h1
  exact qLe_trans hpoint (qLe_trans hsc h2)

private theorem natInvSq_scaled_sum_le (B0 C N : Nat) (hB0 : 0 < B0) (f : Nat -> Nat)
    (hf : forall k, k < N -> f k * ((B0 + k + 1) * (B0 + k + 1)) <= C) :
    natRangeSum f N * B0 <= C := by
  have hg : forall k, k < N -> qLe (qOfNat (f k)) (qScale C (invSqTerm B0 k)) := by
    intro k hk
    unfold qLe qOfNat qScale invSqTerm
    dsimp
    rw [Nat.mul_one, Nat.mul_one]
    exact hf k hk
  have hq := qSum_bounded_by_invSq B0 C N hB0 (fun k => qOfNat (f k)) hg
  have hsum := qLe_trans (qLe_of_qEq_symm (qSum_qOfNat f N)) hq
  unfold qLe qOfNat qScale oneOverB0 at hsum
  dsimp at hsum
  omega

/-- Public Theorem 4 (`N_RG`-Uniform `QPos` Summability & Multiplicative Source-Radius Master Theorem):
    Composes `inverseSquare_telescope_bound` directly with the exact rational multiplicative
    source-radius recurrence `(1 + deltaSrc_k) * rSrc_s >= rSrc_{s+1}`, additive Lie-jet reserve
    recurrence `hRes_s >= hRes_{s+1} - lossJet_k`, and forcing sum `qSum dForce N_RG`, proving
    bounds completely independent of `N_RG` from level-only thresholds `2 * cJet <= B0` and
    `2 * cSrc <= B0`. -/
theorem uniform_allDepth_qPos_summability
    (B0 cJet cSrc cAct : Nat) (hB0 : 0 < B0)
    (hStar rSrcStar : QPos)
    (hcJet : 2 * cJet <= B0)
    (hcSrc : 2 * cSrc <= B0)
    (N_RG : Nat)
    (hRes rSrc lossJet deltaSrc dForce : Nat -> QPos)
    (hUV_jet : qEq (hRes N_RG) (qScale 2 hStar))
    (hUV_src : qEq (rSrc N_RG) (qScale 2 rSrcStar))
    (hJet_step_bd : forall k, k < N_RG -> qLe (lossJet k) (qMul hStar (qScale cJet (invSqTerm B0 k))))
    (hSrc_step_bd : forall k, k < N_RG -> qLe (deltaSrc k) (qScale cSrc (invSqTerm B0 k)))
    (hForce_step_bd : forall k, k < N_RG -> qLe (dForce k) (qScale cAct (invSqTerm B0 k)))
    (hJet_rec : forall s, s < N_RG ->
      qLe (hRes s) (hRes (s + 1)) /\
      qLe (hRes (s + 1)) (qAdd (hRes s) (lossJet (N_RG - 1 - s))))
    (hSrc_rec : forall s, s < N_RG ->
      qLe (rSrc s) (rSrc (s + 1)) /\
      qLe (rSrc (s + 1)) (qMul (qAdd qOne (deltaSrc (N_RG - 1 - s))) (rSrc s))) :
    qLe (qSum dForce N_RG) (qScale cAct (oneOverB0 B0 hB0)) /\
    (forall s, s <= N_RG ->
      qLe hStar (hRes s) /\ qLe (hRes s) (qScale 2 hStar) /\
      qLe rSrcStar (rSrc s) /\ qLe (rSrc s) (qScale 2 rSrcStar)) := by
  have hForce_sum := qSum_bounded_by_invSq B0 cAct N_RG hB0 dForce hForce_step_bd
  have hInd : forall k, k <= N_RG ->
      qLe (hRes (N_RG - k)) (qScale 2 hStar) /\
      qLe (qScale 2 hStar) (qAdd (hRes (N_RG - k)) (qSum lossJet k)) /\
      qLe (rSrc (N_RG - k)) (qScale 2 rSrcStar) /\
      qLe (qScale 2 rSrcStar)
        (qAdd (rSrc (N_RG - k)) (qMul (qScale 2 rSrcStar) (qSum deltaSrc k))) := by
    intro k hk
    induction k with
    | zero =>
      simp only [Nat.sub_zero, qSum]
      have hj_hi : qLe (hRes N_RG) (qScale 2 hStar) := qLe_of_qEq hUV_jet
      have hj_lo : qLe (qScale 2 hStar) (qAdd (hRes N_RG) qZero) :=
        qLe_trans (qLe_of_qEq_symm hUV_jet) (qLe_of_qEq_symm (qAdd_qZero_right (hRes N_RG)))
      have hs_hi : qLe (rSrc N_RG) (qScale 2 rSrcStar) := qLe_of_qEq hUV_src
      have hs_z : qEq (qAdd (rSrc N_RG) (qMul (qScale 2 rSrcStar) qZero)) (rSrc N_RG) := by
        have mz := qMul_qZero_right (qScale 2 rSrcStar)
        have a1 : qLe (rSrc N_RG) (qAdd (rSrc N_RG) (qMul (qScale 2 rSrcStar) qZero)) := by
          have z1 := qLe_of_qEq_symm (qAdd_qZero_right (rSrc N_RG))
          exact qLe_trans z1 (qAdd_le_qAdd (qLe_refl _) (qLe_of_qEq_symm mz))
        have a2 : qLe (qAdd (rSrc N_RG) (qMul (qScale 2 rSrcStar) qZero)) (rSrc N_RG) := by
          exact qLe_trans (qAdd_le_qAdd (qLe_refl _) (qLe_of_qEq mz)) (qLe_of_qEq (qAdd_qZero_right _))
        unfold qEq
        unfold qLe at a1 a2
        omega
      have hs_lo : qLe (qScale 2 rSrcStar) (qAdd (rSrc N_RG) (qMul (qScale 2 rSrcStar) qZero)) :=
        qLe_trans (qLe_of_qEq_symm hUV_src) (qLe_of_qEq_symm hs_z)
      exact And.intro hj_hi (And.intro hj_lo (And.intro hs_hi hs_lo))
    | succ k ih =>
      have hk_lt : k < N_RG := Nat.lt_of_succ_le hk
      have prev := ih (Nat.le_of_lt hk_lt)
      let s := N_RG - (k + 1)
      have hs_lt : s < N_RG := by omega
      have hs_def : N_RG - (k + 1) = s := rfl
      have hs_succ : N_RG - k = s + 1 := by omega
      have hidx : N_RG - 1 - s = k := by omega
      rw [hs_succ] at prev
      rw [hs_def]
      have hjr := hJet_rec s hs_lt
      have hsr := hSrc_rec s hs_lt
      rw [hidx] at hjr hsr
      simp only [qSum]
      -- 1) hRes upper & lower telescoping:
      have hj_hi : qLe (hRes s) (qScale 2 hStar) := qLe_trans hjr.1 prev.1
      have hj_lo : qLe (qScale 2 hStar) (qAdd (hRes s) (qAdd (qSum lossJet k) (lossJet k))) := by
        have s1 : qLe (qScale 2 hStar) (qAdd (qAdd (hRes s) (lossJet k)) (qSum lossJet k)) :=
          qLe_trans prev.2.1 (qAdd_le_qAdd hjr.2 (qLe_refl _))
        have eq_re : qEq (qAdd (qAdd (hRes s) (lossJet k)) (qSum lossJet k))
            (qAdd (hRes s) (qAdd (qSum lossJet k) (lossJet k))) := by
          unfold qEq qAdd
          dsimp
          simp only [Nat.add_mul]
          ac_rfl
        exact qLe_trans s1 (qLe_of_qEq eq_re)
      -- 2) rSrc upper & multiplicative-to-additive telescoping:
      have hs_hi : qLe (rSrc s) (qScale 2 rSrcStar) := qLe_trans hsr.1 prev.2.2.1
      have hs_step_add : qLe (rSrc (s + 1))
          (qAdd (rSrc s) (qMul (qScale 2 rSrcStar) (deltaSrc k))) := by
        have d1 := qLe_trans hsr.2 (qLe_of_qEq (qMul_qAdd_left_eq qOne (deltaSrc k) (rSrc s)))
        have d2 : qLe (qMul qOne (rSrc s)) (rSrc s) := qLe_of_qEq (qMul_qOne_left (rSrc s))
        have d3 : qLe (qMul (deltaSrc k) (rSrc s)) (qMul (qScale 2 rSrcStar) (deltaSrc k)) := by
          have c1 := qLe_of_qEq (qMul_comm_eq (deltaSrc k) (rSrc s))
          have c2 := qMul_le_qMul hs_hi (qLe_refl (deltaSrc k))
          exact qLe_trans c1 c2
        exact qLe_trans d1 (qAdd_le_qAdd d2 d3)
      have hs_lo : qLe (qScale 2 rSrcStar)
          (qAdd (rSrc s) (qMul (qScale 2 rSrcStar) (qAdd (qSum deltaSrc k) (deltaSrc k)))) := by
        have p1 : qLe (qScale 2 rSrcStar)
            (qAdd (qAdd (rSrc s) (qMul (qScale 2 rSrcStar) (deltaSrc k)))
                  (qMul (qScale 2 rSrcStar) (qSum deltaSrc k))) :=
          qLe_trans prev.2.2.2 (qAdd_le_qAdd hs_step_add (qLe_refl _))
        have p2 : qEq
            (qAdd (qAdd (rSrc s) (qMul (qScale 2 rSrcStar) (deltaSrc k)))
                  (qMul (qScale 2 rSrcStar) (qSum deltaSrc k)))
            (qAdd (rSrc s)
                  (qAdd (qMul (qScale 2 rSrcStar) (qSum deltaSrc k))
                        (qMul (qScale 2 rSrcStar) (deltaSrc k)))) := by
          unfold qEq qAdd
          dsimp
          simp only [Nat.add_mul]
          ac_rfl
        have p3 := qLe_of_qEq_symm
          (qMul_qAdd_right_eq (qScale 2 rSrcStar) (qSum deltaSrc k) (deltaSrc k))
        exact qLe_trans (qLe_trans p1 (qLe_of_qEq p2)) (qAdd_le_qAdd (qLe_refl _) p3)
      exact And.intro hj_hi (And.intro hj_lo (And.intro hs_hi hs_lo))
  refine And.intro hForce_sum ?_
  intro s hs
  let k := N_RG - s
  have hk : k <= N_RG := by omega
  have hAt := hInd k hk
  have heq : N_RG - k = s := by omega
  rw [heq] at hAt
  -- Bound qSum lossJet k <= hStar:
  have hJet_k : qLe (qSum lossJet k) hStar := by
    have p1_all : forall n, n <= N_RG ->
        qLe (qSum lossJet n) (qSum (fun j => qMul hStar (qScale cJet (invSqTerm B0 j))) n) := by
      intro n hn
      induction n with
      | zero => unfold qLe qSum qZero; omega
      | succ m ihm =>
        have hm_lt : m < N_RG := Nat.lt_of_succ_le hn
        exact qAdd_le_qAdd (ihm (Nat.le_of_lt hm_lt)) (hJet_step_bd m hm_lt)
    have p1 := p1_all k hk
    have p2 := qLe_of_qEq (qSum_qMul_const hStar (fun j => qScale cJet (invSqTerm B0 j)) k)
    have p3 := qSum_bounded_by_invSq B0 cJet k hB0
      (fun j => qScale cJet (invSqTerm B0 j)) (fun _ _ => qLe_refl _)
    have p4 : qLe (qMul hStar (qScale cJet (oneOverB0 B0 hB0))) hStar := by
      unfold qLe qMul qScale oneOverB0
      dsimp
      have hsub : cJet * 1 <= B0 := by omega
      have hm1 := Nat.mul_le_mul_left hStar.num hsub
      have hm2 := Nat.mul_le_mul_right hStar.den hm1
      have idL : hStar.num * (cJet * 1) * hStar.den = (hStar.num * (cJet * 1)) * hStar.den := rfl
      have idR : hStar.num * (hStar.den * B0) = (hStar.num * B0) * hStar.den := by ac_rfl
      rw [idR]
      exact hm2
    exact qLe_trans p1 (qLe_trans p2 (qLe_trans (qMul_le_qMul (qLe_refl _) p3) p4))
  have hh_floor : qLe hStar (hRes s) := by
    have two_eq := qLe_of_qEq_symm (qScale_two_eq_add hStar)
    have chain := qLe_trans two_eq (qLe_trans hAt.2.1 (qAdd_le_qAdd (qLe_refl _) hJet_k))
    exact qLe_cancel_add_right chain
  -- Bound (2 * rSrcStar) * qSum deltaSrc k <= rSrcStar using 2 * cSrc <= B0:
  have hSrc_k : qLe (qMul (qScale 2 rSrcStar) (qSum deltaSrc k)) rSrcStar := by
    have p1 := qSum_bounded_by_invSq B0 cSrc k hB0 deltaSrc
      (fun j hj => hSrc_step_bd j (Nat.lt_of_lt_of_le hj hk))
    have p2 := qMul_le_qMul (qLe_refl (qScale 2 rSrcStar)) p1
    have p3 : qLe (qMul (qScale 2 rSrcStar) (qScale cSrc (oneOverB0 B0 hB0))) rSrcStar := by
      unfold qLe qMul qScale oneOverB0
      dsimp
      have h2c : 2 * cSrc <= B0 := hcSrc
      have hm := Nat.mul_le_mul_left (rSrcStar.num * rSrcStar.den) h2c
      have idL : 2 * rSrcStar.num * (cSrc * 1) * rSrcStar.den =
          (rSrcStar.num * rSrcStar.den) * (2 * cSrc) := by
        rw [Nat.mul_one]
        ac_rfl
      have idR : rSrcStar.num * (rSrcStar.den * B0) =
          (rSrcStar.num * rSrcStar.den) * B0 := by ac_rfl
      rw [idL, idR]
      exact hm
    exact qLe_trans p2 p3
  have hsrc_floor : qLe rSrcStar (rSrc s) := by
    have two_eq := qLe_of_qEq_symm (qScale_two_eq_add rSrcStar)
    have chain := qLe_trans two_eq (qLe_trans hAt.2.2.2 (qAdd_le_qAdd (qLe_refl _) hSrc_k))
    exact qLe_cancel_add_right chain
  exact And.intro hh_floor (And.intro hAt.1 (And.intro hsrc_floor hAt.2.2.1))

/-- Public Theorem 5 (Lemma 2.1(2) Contracting Linear Recurrence Sum and Maximum):
    If `0 <= thetaNum < thetaDen` and `thetaDen * eps(s) <= thetaNum * eps(s+1) + thetaDen * F(s)`
    for `0 <= s < N_RG` with `0 <= eps(s)` and `0 <= F(s) <= Fmax`, then
    `(thetaDen - thetaNum) * sum_{s=0}^{N_RG} eps(s) <= thetaDen * (eps(N_RG) + sum_{s=0}^{N_RG - 1} F(s))`
    and `(thetaDen - thetaNum) * eps(s) <= thetaDen * Fmax` for all `s <= N_RG`. -/
theorem contractingRecurrence_sum_and_max
    (thetaNum thetaDen Fmax : Int) (N_RG : Nat) (eps F : Nat -> Int)
    (htheta : 0 <= thetaNum /\ thetaNum < thetaDen)
    (heps_nn : forall s, s <= N_RG -> 0 <= eps s)
    (hF_bds : forall s, s < N_RG -> 0 <= F s /\ F s <= Fmax)
    (hrec : forall s, s < N_RG -> thetaDen * eps s <= thetaNum * eps (s + 1) + thetaDen * F s)
    (hbase_max : (thetaDen - thetaNum) * eps N_RG <= thetaDen * Fmax) :
    (thetaDen - thetaNum) * rangeSum eps (N_RG + 1) <= thetaDen * (eps N_RG + rangeSum F N_RG) /\
    (forall s, s <= N_RG -> (thetaDen - thetaNum) * eps s <= thetaDen * Fmax) := by
  have hsum_step : forall n, n <= N_RG ->
      thetaDen * rangeSum eps n <= thetaNum * (rangeSum eps (n + 1) - eps 0) + thetaDen * rangeSum F n := by
    intro n hn
    induction n with
    | zero =>
      simp [rangeSum]
    | succ n ih =>
      have hn_lt : n < N_RG := Nat.lt_of_succ_le hn
      have prev := ih (Nat.le_of_lt hn_lt)
      have step_n := hrec n hn_lt
      simp only [rangeSum] at prev |-
      have sub_eq : rangeSum eps n + eps n + eps (n + 1) - eps 0 =
          (rangeSum eps n + eps n - eps 0) + eps (n + 1) := by omega
      rw [sub_eq, Int.mul_add thetaNum, Int.mul_add thetaDen (rangeSum eps n) (eps n),
          Int.mul_add thetaDen (rangeSum F n) (F n)]
      omega
  have hN := hsum_step N_RG (Nat.le_refl N_RG)
  have he0 : 0 <= thetaNum * eps 0 := Int.mul_nonneg htheta.1 (heps_nn 0 (Nat.zero_le N_RG))
  have hpart1 : (thetaDen - thetaNum) * rangeSum eps (N_RG + 1) <= thetaDen * (eps N_RG + rangeSum F N_RG) := by
    simp only [rangeSum] at hN |-
    rw [Int.sub_mul, Int.mul_add thetaDen (rangeSum eps N_RG) (eps N_RG),
        Int.mul_add thetaNum (rangeSum eps N_RG) (eps N_RG), Int.mul_add thetaDen (eps N_RG) (rangeSum F N_RG)]
    have exp_num : thetaNum * (rangeSum eps N_RG + eps N_RG - eps 0) =
        thetaNum * rangeSum eps N_RG + thetaNum * eps N_RG - thetaNum * eps 0 := by
      rw [Int.mul_sub, Int.mul_add]
    omega
  have hmax_aux : forall k, k <= N_RG -> (thetaDen - thetaNum) * eps (N_RG - k) <= thetaDen * Fmax := by
    intro k hk
    induction k with
    | zero => simpa using hbase_max
    | succ k ih =>
      let s := N_RG - (k + 1)
      have hs_lt : s < N_RG := by omega
      have hs_succ : N_RG - k = s + 1 := by omega
      have prev := ih (Nat.le_of_lt (Nat.lt_of_succ_le hk))
      rw [hs_succ] at prev
      change (thetaDen - thetaNum) * eps s <= thetaDen * Fmax
      have step_s := hrec s hs_lt
      have hFs := (hF_bds s hs_lt).2
      have td_pos : 0 < thetaDen := by omega
      have m1 : (thetaDen - thetaNum) * (thetaDen * eps s) <=
          (thetaDen - thetaNum) * (thetaNum * eps (s + 1) + thetaDen * F s) := by
        have t := int_mul_le_mul_of_nonneg_right step_s (by omega : 0 <= thetaDen - thetaNum)
        rw [Int.mul_comm (thetaDen * eps s), Int.mul_comm (thetaNum * eps (s + 1) + thetaDen * F s)] at t
        exact t
      have m2 : thetaNum * ((thetaDen - thetaNum) * eps (s + 1)) <= thetaNum * (thetaDen * Fmax) := by
        have t := int_mul_le_mul_of_nonneg_right prev htheta.1
        rw [Int.mul_comm _ thetaNum, Int.mul_comm (thetaDen * Fmax) thetaNum] at t
        exact t
      have m3 : (thetaDen - thetaNum) * (thetaDen * F s) <= (thetaDen - thetaNum) * (thetaDen * Fmax) := by
        have hF_td : thetaDen * F s <= thetaDen * Fmax := by
          have t := int_mul_le_mul_of_nonneg_right hFs (by omega : 0 <= thetaDen)
          rw [Int.mul_comm (F s), Int.mul_comm Fmax] at t
          exact t
        have t := int_mul_le_mul_of_nonneg_right hF_td (by omega : 0 <= thetaDen - thetaNum)
        rw [Int.mul_comm (thetaDen * F s), Int.mul_comm (thetaDen * Fmax)] at t
        exact t
      have rearrange1 : (thetaDen - thetaNum) * (thetaNum * eps (s + 1) + thetaDen * F s) =
          thetaNum * ((thetaDen - thetaNum) * eps (s + 1)) + (thetaDen - thetaNum) * (thetaDen * F s) := by
        rw [Int.mul_add, <- Int.mul_assoc, Int.mul_comm (thetaDen - thetaNum) thetaNum, Int.mul_assoc]
      have rearrange2 : thetaNum * (thetaDen * Fmax) + (thetaDen - thetaNum) * (thetaDen * Fmax) =
          thetaDen * (thetaDen * Fmax) := by
        rw [<- Int.add_mul]
        have hsum : thetaNum + (thetaDen - thetaNum) = thetaDen := by omega
        rw [hsum]
      have lhs_re : thetaDen * ((thetaDen - thetaNum) * eps s) = (thetaDen - thetaNum) * (thetaDen * eps s) := by
        rw [<- Int.mul_assoc, Int.mul_comm thetaDen (thetaDen - thetaNum), Int.mul_assoc]
      exact int_le_of_mul_le_mul_pos_left td_pos (by omega)
  refine And.intro hpart1 ?_
  intro s hs
  have h := hmax_aux (N_RG - s) (by omega)
  have heq : N_RG - (N_RG - s) = s := by omega
  rw [heq] at h
  exact h

def geomCrossSum (a b : Nat) : Nat -> Nat
  | 0 => 0
  | n + 1 => geomCrossSum a b n * b + natPow a n

private theorem geomCross_identity (a b : Nat) (hab : a <= b) (n : Nat) :
    (b - a) * geomCrossSum a b n + natPow a n = natPow b n := by
  induction n with
  | zero =>
    simp [geomCrossSum, natPow]
  | succ n ih =>
    simp only [geomCrossSum, natPow]
    rw [Nat.mul_add]
    have h1 : (b - a) * (geomCrossSum a b n * b) = ((b - a) * geomCrossSum a b n) * b := by
      rw [Nat.mul_assoc]
    have h2 : (b - a) * natPow a n + natPow a n * a = natPow a n * b := by
      rw [Nat.mul_comm (b - a) (natPow a n), <- Nat.mul_add]
      have hba : b - a + a = b := Nat.sub_add_cancel hab
      rw [hba]
    rw [h1, Nat.add_assoc, h2, <- Nat.add_mul, ih]

private theorem geomCross5_12_step (s : Nat) :
    5 * geomCrossSum 5 12 s + natPow 12 s = geomCrossSum 5 12 (s + 1) := by
  have id_s := geomCross_identity 5 12 (by decide) s
  have id_succ := geomCross_identity 5 12 (by decide) (s + 1)
  have hsub : 12 - 5 = 7 := by decide
  rw [hsub] at id_s id_succ
  simp only [natPow] at id_succ
  omega

private theorem upward_mass_recurrence_bound (N_RG dStep : Nat) (u : Nat -> Nat)
    (hu0 : u 0 = 0)
    (hstep : forall j, j < N_RG -> 12 * u (j + 1) <= 5 * u j + 12 * dStep) :
    forall s, s <= N_RG ->
      natPow 12 s * u s <= 12 * geomCrossSum 5 12 s * dStep /\
      7 * u s <= 12 * dStep := by
  have haux : forall s, s <= N_RG -> natPow 12 s * u s <= 12 * geomCrossSum 5 12 s * dStep := by
    intro s hs
    induction s with
    | zero =>
      simp [hu0, geomCrossSum, natPow]
    | succ s ih =>
      have hs_lt : s < N_RG := Nat.lt_of_succ_le hs
      have prev := ih (Nat.le_of_lt hs_lt)
      have st := hstep s hs_lt
      have mul_st : natPow 12 s * (12 * u (s + 1)) <= natPow 12 s * (5 * u s + 12 * dStep) :=
        Nat.mul_le_mul_left (natPow 12 s) st
      have lhs_eq : natPow 12 (s + 1) * u (s + 1) = natPow 12 s * (12 * u (s + 1)) := by
        simp only [natPow]
        ac_rfl
      have rhs_le : natPow 12 s * (5 * u s + 12 * dStep) <=
          12 * geomCrossSum 5 12 (s + 1) * dStep := by
        rw [Nat.mul_add]
        have m5 : natPow 12 s * (5 * u s) <= 5 * (12 * geomCrossSum 5 12 s * dStep) := by
          have r1 : natPow 12 s * (5 * u s) = 5 * (natPow 12 s * u s) := by ac_rfl
          rw [r1]
          exact Nat.mul_le_mul_left 5 prev
        have gstep := geomCross5_12_step s
        have eq_comb : 5 * (12 * geomCrossSum 5 12 s * dStep) + natPow 12 s * (12 * dStep) =
            12 * (5 * geomCrossSum 5 12 s + natPow 12 s) * dStep := by
          simp only [Nat.add_mul, Nat.mul_add]
          ac_rfl
        rw [gstep] at eq_comb
        omega
      rw [lhs_eq]
      exact Nat.le_trans mul_st rhs_le
  intro s hs
  have h1 := haux s hs
  refine And.intro h1 ?_
  have id512 := geomCross_identity 5 12 (by decide) s
  have hsub : 12 - 5 = 7 := by decide
  rw [hsub] at id512
  have p12_pos : 0 < natPow 12 s := natPow_pos (by decide) s
  have m7 : (7 * u s) * natPow 12 s <= (12 * dStep) * natPow 12 s := by
    have l1 : (7 * u s) * natPow 12 s = 7 * (natPow 12 s * u s) := by ac_rfl
    have l2 : 7 * (natPow 12 s * u s) <= 7 * (12 * geomCrossSum 5 12 s * dStep) :=
      Nat.mul_le_mul_left 7 h1
    have l3 : 7 * (12 * geomCrossSum 5 12 s * dStep) =
        (7 * geomCrossSum 5 12 s) * (12 * dStep) := by ac_rfl
    have l4 : (7 * geomCrossSum 5 12 s) * (12 * dStep) <= natPow 12 s * (12 * dStep) :=
      Nat.mul_le_mul_right (12 * dStep) (by omega : 7 * geomCrossSum 5 12 s <= natPow 12 s)
    have l5 : natPow 12 s * (12 * dStep) = (12 * dStep) * natPow 12 s := by ac_rfl
    omega
  exact Nat.le_of_mul_le_mul_right m7 p12_pos

/-- Public Theorem 6 (Lemma 2.1(3) Irrelevant Contraction `3^{-1/2} < 3/5` and Source Contact `< 1/2`). -/
theorem irrelevant_and_sourceContact_majorants (N : Nat) :
    5 * 5 < 3 * (3 * 3) /\
    2 * geomCrossSum 3 5 (N + 1) + natPow 3 (N + 1) = natPow 5 (N + 1) /\
    2 * geomCrossSum 3 5 (N + 1) < 5 * natPow 5 N /\
    2 * geomCrossSum 1 3 N + 1 = natPow 3 N /\
    2 * geomCrossSum 1 3 N < natPow 3 N := by
  have h25_27 : 5 * 5 < 3 * (3 * 3) := by decide
  have id35 := geomCross_identity 3 5 (by decide) (N + 1)
  have hsub35 : 5 - 3 = 2 := by decide
  rw [hsub35] at id35
  have p3_pos : 0 < natPow 3 (N + 1) := natPow_pos (by decide) (N + 1)
  have p5_eq : natPow 5 (N + 1) = 5 * natPow 5 N := by
    simp [natPow, Nat.mul_comm]
  have id13 := geomCross_identity 1 3 (by decide) N
  have hsub13 : 3 - 1 = 2 := by decide
  have p1_eq : natPow 1 N = 1 := natPow_one N
  rw [hsub13, p1_eq] at id13
  refine And.intro h25_27 (And.intro id35 (And.intro ?_ (And.intro id13 ?_)))
  . omega
  . omega

/-- Public Theorem 7 (Theorem 1(1) Backward Relevant Mass Contraction `A_{j:s}^{-1} <= (5/12)^{s-j}`):
    Proves `7 * geomCrossSum 5 12 s < 12^s` AND uses that exact `12/7` geometric-sum bound to
    drive the cross-multiplied scale-`s` mass-shooting bound
    `12^s * |muDiff| <= 5^s * |eMu| + 12 * geomCrossSum 5 12 s * dMu -> 4 * |muDiff| <= rMu`
    and `2 * |barMu + muDiff| <= rMu <= 2 * rMu`, alongside the asymptotic `12/7` budget
    `2 * (7 * |barMu| + 7 * |eMu| + 12 * dMu) <= 7 * rMu`. -/
theorem backwardMass_contraction_bound
    (s : Nat) (barMu eMu muDiff dMu rMu : Int)
    (hbar : 4 * iAbs barMu <= rMu)
    (he : 8 * iAbs eMu <= rMu)
    (hd : 0 <= dMu /\ 96 * dMu <= 7 * rMu)
    (hmuStep :
      (natPow 12 s : Int) * iAbs muDiff <=
        (natPow 5 s : Int) * iAbs eMu + 12 * (geomCrossSum 5 12 s : Int) * dMu) :
    7 * geomCrossSum 5 12 s < natPow 12 s /\
    4 * iAbs muDiff <= rMu /\
    2 * iAbs (barMu + muDiff) <= rMu /\
    2 * (7 * iAbs barMu + 7 * iAbs eMu + 12 * dMu) <= 7 * rMu := by
  have id512 := geomCross_identity 5 12 (by decide) s
  have hsub : 12 - 5 = 7 := by decide
  rw [hsub] at id512
  have p5_pos : 0 < natPow 5 s := natPow_pos (by decide) s
  have p12_pos : 0 < natPow 12 s := natPow_pos (by decide) s
  have hgeom_lt : 7 * geomCrossSum 5 12 s < natPow 12 s := by omega
  have hp5_le_p12 : (natPow 5 s : Int) <= (natPow 12 s : Int) := by
    exact Int.ofNat_le.mpr (natPow_mono_base (by decide : 5 <= 12) s)
  have hgeom_int : 7 * (geomCrossSum 5 12 s : Int) <= (natPow 12 s : Int) := by omega
  have he_nn : 0 <= iAbs eMu := by unfold iAbs; split <;> omega
  have hbar_nn : 0 <= iAbs barMu := by unfold iAbs; split <;> omega
  have hr_nn : 0 <= rMu := by omega
  -- Multiply hmuStep by 56 = 8 * 7:
  have hm56 :
      56 * ((natPow 12 s : Int) * iAbs muDiff) <=
      56 * ((natPow 5 s : Int) * iAbs eMu + 12 * (geomCrossSum 5 12 s : Int) * dMu) := by
    have t := int_mul_le_mul_of_nonneg_right hmuStep (by decide : (0 : Int) <= 56)
    rw [Int.mul_comm _ 56, Int.mul_comm _ 56] at t
    exact t
  have t_e : 56 * ((natPow 5 s : Int) * iAbs eMu) <= 7 * (natPow 12 s : Int) * rMu := by
    have a1 : (natPow 5 s : Int) * (8 * iAbs eMu) <= (natPow 5 s : Int) * rMu := by
      have u := int_mul_le_mul_of_nonneg_right he (by omega : (0 : Int) <= (natPow 5 s : Int))
      rw [Int.mul_comm (8 * iAbs eMu), Int.mul_comm rMu] at u
      exact u
    have a2 : (natPow 5 s : Int) * rMu <= (natPow 12 s : Int) * rMu :=
      int_mul_le_mul_of_nonneg_right hp5_le_p12 hr_nn
    have rL : 56 * ((natPow 5 s : Int) * iAbs eMu) = 7 * ((natPow 5 s : Int) * (8 * iAbs eMu)) := by
      have c56 : (56 : Int) = 7 * 8 := by decide
      rw [c56]
      ac_rfl
    rw [rL]
    have u := int_mul_le_mul_of_nonneg_right (Int.le_trans a1 a2) (by decide : (0 : Int) <= 7)
    rw [Int.mul_comm _ 7, Int.mul_comm _ 7] at u
    have rR : 7 * ((natPow 12 s : Int) * rMu) = 7 * (natPow 12 s : Int) * rMu := by ac_rfl
    rw [<- rR]
    exact u
  have t_g : 56 * (12 * (geomCrossSum 5 12 s : Int) * dMu) <= 7 * (natPow 12 s : Int) * rMu := by
    have g_nn : 0 <= 7 * (geomCrossSum 5 12 s : Int) := by omega
    have b1 : (7 * (geomCrossSum 5 12 s : Int)) * (96 * dMu) <=
        (7 * (geomCrossSum 5 12 s : Int)) * (7 * rMu) := by
      have u := int_mul_le_mul_of_nonneg_right hd.2 g_nn
      rw [Int.mul_comm (96 * dMu), Int.mul_comm (7 * rMu)] at u
      exact u
    have b2 : (7 * (geomCrossSum 5 12 s : Int)) * (7 * rMu) <=
        (natPow 12 s : Int) * (7 * rMu) :=
      int_mul_le_mul_of_nonneg_right hgeom_int (by omega : 0 <= 7 * rMu)
    have rL : 56 * (12 * (geomCrossSum 5 12 s : Int) * dMu) =
        (7 * (geomCrossSum 5 12 s : Int)) * (96 * dMu) := by
      have c1 : (56 : Int) * 12 = 7 * 96 := by decide
      rw [<- Int.mul_assoc 56, <- Int.mul_assoc 56 12, c1,
          Int.mul_assoc 7 96, Int.mul_comm 96 (geomCrossSum 5 12 s : Int),
          <- Int.mul_assoc 7, Int.mul_assoc (7 * (geomCrossSum 5 12 s : Int))]
    have rR : (natPow 12 s : Int) * (7 * rMu) = 7 * (natPow 12 s : Int) * rMu := by
      rw [<- Int.mul_assoc, Int.mul_comm (natPow 12 s : Int) 7]
    rw [rL, <- rR]
    exact Int.le_trans b1 b2
  have h14_mul : (14 * (natPow 12 s : Int)) * (4 * iAbs muDiff) <=
      (14 * (natPow 12 s : Int)) * rMu := by
    rw [Int.mul_add] at hm56
    have eqL : (14 * (natPow 12 s : Int)) * (4 * iAbs muDiff) =
        56 * ((natPow 12 s : Int) * iAbs muDiff) := by
      have c1 : (14 : Int) * 4 = 56 := by decide
      rw [Int.mul_assoc 14, <- Int.mul_assoc (natPow 12 s : Int) 4,
          Int.mul_comm (natPow 12 s : Int) 4, Int.mul_assoc 4, <- Int.mul_assoc 14 4, c1]
    have eqR : (14 * (natPow 12 s : Int)) * rMu =
        7 * (natPow 12 s : Int) * rMu + 7 * (natPow 12 s : Int) * rMu := by
      have c2 : (14 : Int) = 7 + 7 := by decide
      rw [c2, Int.add_mul, Int.add_mul]
    omega
  have h4mu : 4 * iAbs muDiff <= rMu :=
    int_le_of_mul_le_mul_pos_left (by omega : 0 < 14 * (natPow 12 s : Int)) h14_mul
  have htri : iAbs (barMu + muDiff) <= iAbs barMu + iAbs muDiff := iAbs_add_le barMu muDiff
  refine And.intro hgeom_lt (And.intro h4mu (And.intro (by omega) (by omega)))

/-- Public Theorem 8 (Theorem 1(1) Non-Tautological `N_RG`-Indexed Three-Knob Contraction & Self-Mapping):
    Derives BOTH `3/8`-interior box self-mapping AND strict contraction `Q <= 1/4`
    (`4 * distOut <= r * distIn` across all 3 coordinates at EVERY `0 <= s <= N_RG`)
    non-tautologically from per-step inverse-square bounds (`inverseSquare_telescope_bound`)
    and per-step `5/12` backward-mass contraction (`geomCrossSum 5 12 s`). -/
theorem threeKnob_contraction_fixedPoint_margin
    (N_RG B0 cB cZ cMu rB rZ rMuHalf distIn : Nat)
    (eB eZ eMu : Int)
    (dbStep dzStep dmuRem : Nat -> Nat) (dGammaMax : Nat)
    (dbDiff dzDiff dmuOut : Nat -> Nat) (dGammaDiff : Nat)
    (hB0 : 0 < B0)
    (hr : 0 < rB /\ 0 < rZ /\ 0 < rMuHalf)
    (hthresh : 4 * cB <= B0 * rB /\ 4 * cZ <= B0 * rZ /\ 48 * cMu <= 7 * B0 * rMuHalf)
    (he : 8 * iAbs eB <= (rB : Int) /\ 8 * iAbs eZ <= (rZ : Int) /\ 8 * iAbs eMu <= (rMuHalf : Int))
    (hdbStep : forall j, j < N_RG -> dbStep j * ((B0 + j + 1) * (B0 + j + 1)) <= cB)
    (hdzStep : forall j, j < N_RG -> dzStep j * ((B0 + j + 1) * (B0 + j + 1)) <= cZ)
    (hdGammaMax : dGammaMax * B0 <= cMu)
    (hdmuRem0 : dmuRem 0 = 0)
    (hdmuRemStep : forall j, j < N_RG -> 12 * dmuRem (j + 1) <= 5 * dmuRem j + 12 * dGammaMax)
    (hdbDiff : forall j, j < N_RG -> dbDiff j * ((B0 + j + 1) * (B0 + j + 1)) <= cB * distIn)
    (hdzDiff : forall j, j < N_RG -> dzDiff j * ((B0 + j + 1) * (B0 + j + 1)) <= cZ * distIn)
    (hdGammaDiff : dGammaDiff * B0 <= cMu * distIn)
    (hdmuOut0 : dmuOut 0 = 0)
    (hdmuOutStep : forall j, j < N_RG -> 12 * dmuOut (j + 1) <= 5 * dmuOut j + 12 * dGammaDiff) :
    forall s, s <= N_RG ->
      4 * natRangeSum dbStep s <= rB /\
      4 * natRangeSum dzStep s <= rZ /\
      4 * dmuRem s <= rMuHalf /\
      8 * (iAbs eB + (natRangeSum dbStep s : Int)) <= 3 * (rB : Int) /\
      8 * (iAbs eZ + (natRangeSum dzStep s : Int)) <= 3 * (rZ : Int) /\
      8 * (iAbs eMu + (dmuRem s : Int)) <= 3 * (rMuHalf : Int) /\
      2 * (iAbs eB + (natRangeSum dbStep s : Int)) < (rB : Int) /\
      2 * (iAbs eZ + (natRangeSum dzStep s : Int)) < (rZ : Int) /\
      2 * (iAbs eMu + (dmuRem s : Int)) < (rMuHalf : Int) /\
      4 * natRangeSum dbDiff s <= rB * distIn /\
      4 * natRangeSum dzDiff s <= rZ * distIn /\
      4 * dmuOut s <= rMuHalf * distIn := by
  intro s hs
  -- 1) Sum single-trajectory step errors over j < s via inverseSquare_telescope_bound:
  have hb_s := natInvSq_scaled_sum_le B0 cB s hB0 dbStep
    (fun j hj => hdbStep j (Nat.lt_of_lt_of_le hj hs))
  have hz_s := natInvSq_scaled_sum_le B0 cZ s hB0 dzStep
    (fun j hj => hdzStep j (Nat.lt_of_lt_of_le hj hs))
  have hb_self : 4 * natRangeSum dbStep s <= rB := by
    have m : (4 * natRangeSum dbStep s) * B0 <= rB * B0 := by
      have e1 : (4 * natRangeSum dbStep s) * B0 = 4 * (natRangeSum dbStep s * B0) := by ac_rfl
      have e2 : rB * B0 = B0 * rB := Nat.mul_comm rB B0
      rw [e1, e2]
      exact Nat.le_trans (Nat.mul_le_mul_left 4 hb_s) hthresh.1
    exact Nat.le_of_mul_le_mul_right m hB0
  have hz_self : 4 * natRangeSum dzStep s <= rZ := by
    have m : (4 * natRangeSum dzStep s) * B0 <= rZ * B0 := by
      have e1 : (4 * natRangeSum dzStep s) * B0 = 4 * (natRangeSum dzStep s * B0) := by ac_rfl
      have e2 : rZ * B0 = B0 * rZ := Nat.mul_comm rZ B0
      rw [e1, e2]
      exact Nat.le_trans (Nat.mul_le_mul_left 4 hz_s) hthresh.2.1
    exact Nat.le_of_mul_le_mul_right m hB0
  -- 2) Sum single-trajectory backward mass error via geomCrossSum 5 12 s:
  have hmu_rec := (upward_mass_recurrence_bound N_RG dGammaMax dmuRem hdmuRem0 hdmuRemStep s hs).2
  have hmu_self : 4 * dmuRem s <= rMuHalf := by
    have m : (4 * dmuRem s) * (7 * B0) <= rMuHalf * (7 * B0) := by
      have e1 : (4 * dmuRem s) * (7 * B0) = 4 * B0 * (7 * dmuRem s) := by ac_rfl
      have i1 : 4 * B0 * (7 * dmuRem s) <= 4 * B0 * (12 * dGammaMax) :=
        Nat.mul_le_mul_left (4 * B0) hmu_rec
      have e2 : 4 * B0 * (12 * dGammaMax) = 48 * (dGammaMax * B0) := by ac_rfl
      have i2 : 48 * (dGammaMax * B0) <= 48 * cMu := Nat.mul_le_mul_left 48 hdGammaMax
      have e3 : rMuHalf * (7 * B0) = 7 * B0 * rMuHalf := by ac_rfl
      rw [e1, e3]
      exact Nat.le_trans i1 (Nat.le_trans (by rw [e2]; exact i2) hthresh.2.2)
    exact Nat.le_of_mul_le_mul_right m (Nat.mul_pos (by decide) hB0)
  -- 3) Sum two-trajectory Lipschitz differences over j < s via inverseSquare_telescope_bound:
  have hbd_s := natInvSq_scaled_sum_le B0 (cB * distIn) s hB0 dbDiff
    (fun j hj => hdbDiff j (Nat.lt_of_lt_of_le hj hs))
  have hzd_s := natInvSq_scaled_sum_le B0 (cZ * distIn) s hB0 dzDiff
    (fun j hj => hdzDiff j (Nat.lt_of_lt_of_le hj hs))
  have hb_lip : 4 * natRangeSum dbDiff s <= rB * distIn := by
    have m : (4 * natRangeSum dbDiff s) * B0 <= (rB * distIn) * B0 := by
      have e1 : (4 * natRangeSum dbDiff s) * B0 = 4 * (natRangeSum dbDiff s * B0) := by ac_rfl
      have i1 : 4 * (natRangeSum dbDiff s * B0) <= 4 * (cB * distIn) :=
        Nat.mul_le_mul_left 4 hbd_s
      have e2 : 4 * (cB * distIn) = (4 * cB) * distIn := by ac_rfl
      have i2 : (4 * cB) * distIn <= (B0 * rB) * distIn :=
        Nat.mul_le_mul_right distIn hthresh.1
      have e3 : (B0 * rB) * distIn = (rB * distIn) * B0 := by ac_rfl
      omega
    exact Nat.le_of_mul_le_mul_right m hB0
  have hz_lip : 4 * natRangeSum dzDiff s <= rZ * distIn := by
    have m : (4 * natRangeSum dzDiff s) * B0 <= (rZ * distIn) * B0 := by
      have e1 : (4 * natRangeSum dzDiff s) * B0 = 4 * (natRangeSum dzDiff s * B0) := by ac_rfl
      have i1 : 4 * (natRangeSum dzDiff s * B0) <= 4 * (cZ * distIn) :=
        Nat.mul_le_mul_left 4 hzd_s
      have e2 : 4 * (cZ * distIn) = (4 * cZ) * distIn := by ac_rfl
      have i2 : (4 * cZ) * distIn <= (B0 * rZ) * distIn :=
        Nat.mul_le_mul_right distIn hthresh.2.1
      have e3 : (B0 * rZ) * distIn = (rZ * distIn) * B0 := by ac_rfl
      omega
    exact Nat.le_of_mul_le_mul_right m hB0
  -- 4) Sum two-trajectory backward mass Lipschitz difference via geomCrossSum 5 12 s:
  have hmud_rec := (upward_mass_recurrence_bound N_RG dGammaDiff dmuOut hdmuOut0 hdmuOutStep s hs).2
  have hmu_lip : 4 * dmuOut s <= rMuHalf * distIn := by
    have m : (4 * dmuOut s) * (7 * B0) <= (rMuHalf * distIn) * (7 * B0) := by
      have e1 : (4 * dmuOut s) * (7 * B0) = 4 * B0 * (7 * dmuOut s) := by ac_rfl
      have i1 : 4 * B0 * (7 * dmuOut s) <= 4 * B0 * (12 * dGammaDiff) :=
        Nat.mul_le_mul_left (4 * B0) hmud_rec
      have e2 : 4 * B0 * (12 * dGammaDiff) = 48 * (dGammaDiff * B0) := by ac_rfl
      have i2 : 48 * (dGammaDiff * B0) <= 48 * (cMu * distIn) :=
        Nat.mul_le_mul_left 48 hdGammaDiff
      have e3 : 48 * (cMu * distIn) = (48 * cMu) * distIn := by ac_rfl
      have i3 : (48 * cMu) * distIn <= (7 * B0 * rMuHalf) * distIn :=
        Nat.mul_le_mul_right distIn hthresh.2.2
      have e4 : (7 * B0 * rMuHalf) * distIn = (rMuHalf * distIn) * (7 * B0) := by ac_rfl
      omega
    exact Nat.le_of_mul_le_mul_right m (Nat.mul_pos (by decide) hB0)
  have hr1 := hr.1
  have hr2 := hr.2.1
  have hr3 := hr.2.2
  refine And.intro hb_self (And.intro hz_self (And.intro hmu_self ?_))
  refine And.intro (by omega) (And.intro (by omega) (And.intro (by omega) ?_))
  refine And.intro (by omega) (And.intro (by omega) (And.intro (by omega) ?_))
  exact And.intro hb_lip (And.intro hz_lip hmu_lip)

/-! ## Section 4: Quantifier Order vs Per-Observable Tuning (`NC4`, Theorem 2) -/

/-- Public Theorem 9 (Theorem 2): Common pre-observable parameter choice preserves all linear Ward combinations. -/
theorem quantifierOrder_wardLinearity_preserved
    (Param : Type) (pStar : Param)
    (evalObs : Param -> (Nat -> Int) -> Int)
    (hlin : forall p (c1 c2 : Int) (W1 W2 : Nat -> Int),
      evalObs p (fun i => c1 * W1 i + c2 * W2 i) = c1 * evalObs p W1 + c2 * evalObs p W2)
    (c1 c2 : Int) (W1 W2 : Nat -> Int) :
    evalObs pStar (fun i => c1 * W1 i + c2 * W2 i) - c1 * evalObs pStar W1 - c2 * evalObs pStar W2 = 0 := by
  rw [hlin pStar c1 c2 W1 W2]
  omega

/-- Public Theorem 10 (Negative Control `NC4`): Observable-dependent parameter tuning violates linearity. -/
theorem swappedQuantifier_breaks_wardLinearity :
    let evalPair : Int -> Prod Int Int -> Int := fun mu w => w.1 + w.2 * mu
    let W1 : Prod Int Int := (0, 1)
    let W2 : Prod Int Int := (0, 2)
    let Wsum : Prod Int Int := (W1.1 + W2.1, W1.2 + W2.2)
    let mu1 : Int := 1
    let mu2 : Int := -1
    let muSum : Int := 0
    (forall mu c1 c2 (u v : Prod Int Int),
      evalPair mu (c1 * u.1 + c2 * v.1, c1 * u.2 + c2 * v.2) =
      c1 * evalPair mu u + c2 * evalPair mu v) /\
    Not (evalPair muSum Wsum = evalPair mu1 W1 + evalPair mu2 W2) := by
  refine And.intro ?_ ?_
  . intro mu c1 c2 u v
    dsimp
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_assoc c1 u.2 mu, Int.mul_assoc c2 v.2 mu]
    omega
  . decide

/-! ## Section 5: Calendar-Slope Compatibility Audit & `4 log N` Obstruction (Theorem 3) -/

/-- Public Theorem 11 (Lemma 4.1 `archimedes_sym_slope_enclosure`). -/
theorem archimedes_sym_slope_enclosure :
    223 * 223 = 49729 /\
    71 * 71 = 5041 /\
    3 * 5041 * 1000 < 305 * 49729 /\
    305 * 100 < 31 * 1000 /\
    4 * 1000 - 305 = 3695 /\
    369 * 10 < 3695 /\
    4 * 49729 > 13 * 3 * 5041 := by
  decide

/-- Public Theorem 12 (Theorem 3 `calendar_slope_4logN_obstruction`):
    Unshifted UV bare `b k = 4 * k * L_step` at fixed physical period forces
    `1000 * b 0 >= 3695 * k * L_step - 1000 * C_rem -> +infty`. -/
theorem calendar_slope_4logN_obstruction
    (L_step C_rem : Int) (hL : 0 < L_step) (hC : 0 <= C_rem) :
    (forall (k : Nat) (b delta : Nat -> Int),
      b k = 4 * ((k : Int) * L_step) ->
      rangeSum delta k <= C_rem ->
      (forall s, s < k -> 1000 * (b (s + 1) - b s) <= 305 * L_step + 1000 * delta s) ->
      3695 * ((k : Int) * L_step) - 1000 * C_rem <= 1000 * b 0) /\
    (forall M : Int, 0 <= M ->
      exists k : Nat, forall (b delta : Nat -> Int),
        b k = 4 * ((k : Int) * L_step) ->
        rangeSum delta k <= C_rem ->
        (forall s, s < k -> 1000 * (b (s + 1) - b s) <= 305 * L_step + 1000 * delta s) ->
        M < b 0) := by
  have htele : forall (k : Nat) (b delta : Nat -> Int),
      (forall s, s < k -> 1000 * (b (s + 1) - b s) <= 305 * L_step + 1000 * delta s) ->
      1000 * (b k - b 0) <= 305 * ((k : Int) * L_step) + 1000 * rangeSum delta k := by
    intro k b delta hstep
    induction k with
    | zero =>
      simp [rangeSum]
    | succ k ih =>
      have prev := ih (fun s hs => hstep s (Nat.lt_succ_of_lt hs))
      have hk := hstep k (Nat.lt_succ_self k)
      simp only [rangeSum]
      have hcast : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by omega
      rw [hcast]
      have split_b : 1000 * (b (k + 1) - b 0) = 1000 * (b k - b 0) + 1000 * (b (k + 1) - b k) := by
        rw [<- Int.mul_add]
        omega
      have split_k : 305 * (((k : Int) + 1) * L_step) = 305 * ((k : Int) * L_step) + 305 * L_step := by
        rw [Int.add_mul, Int.one_mul, Int.mul_add]
      have split_d : 1000 * (rangeSum delta k + delta k) = 1000 * rangeSum delta k + 1000 * delta k :=
        Int.mul_add 1000 _ _
      omega
  have diff_id : forall (k : Nat),
      1000 * (4 * ((k : Int) * L_step)) - 305 * ((k : Int) * L_step) =
      3695 * ((k : Int) * L_step) := by
    intro k
    have f1 : 1000 * (4 * ((k : Int) * L_step)) = 4000 * ((k : Int) * L_step) := by
      rw [<- Int.mul_assoc 1000 4]
      rfl
    rw [f1, <- Int.sub_mul]
    rfl
  refine And.intro ?_ ?_
  . intro k b delta hbk hrem hstep
    have ht := htele k b delta hstep
    rw [hbk, Int.mul_sub] at ht
    have hd := diff_id k
    omega
  . intro M hM
    let zTarget : Int := 1000 * (M + C_rem + 1)
    have hz_nn : 0 <= zTarget := by omega
    let k : Nat := zTarget.toNat + 1
    have hk_gt : zTarget < (k : Int) := lt_toNat_succ zTarget hz_nn
    refine Exists.intro k ?_
    intro b delta hbk hrem hstep
    have ht := htele k b delta hstep
    rw [hbk, Int.mul_sub] at ht
    have hd := diff_id k
    have hkL : (k : Int) <= (k : Int) * L_step := by
      have h1 : (k : Int) * 1 <= (k : Int) * L_step :=
        Int.mul_le_mul_of_nonneg_left (by omega : (1 : Int) <= L_step) (by omega)
      simpa using h1
    have h3695 : 3695 * (k : Int) <= 3695 * ((k : Int) * L_step) :=
      Int.mul_le_mul_of_nonneg_left hkL (by decide)
    omega

/-! ## Section 6: Axiom Audit (`#print axioms` on Every Public Theorem) -/

#print axioms multiplicative_sourceRadius_step_loss
#print axioms allDepth_stateBox_invariance
#print axioms inverseSquare_telescope_bound
#print axioms uniform_allDepth_qPos_summability
#print axioms contractingRecurrence_sum_and_max
#print axioms irrelevant_and_sourceContact_majorants
#print axioms backwardMass_contraction_bound
#print axioms threeKnob_contraction_fixedPoint_margin
#print axioms quantifierOrder_wardLinearity_preserved
#print axioms swappedQuantifier_breaks_wardLinearity
#print axioms archimedes_sym_slope_enclosure
#print axioms calendar_slope_4logN_obstruction

end WilsonMajorana.Cliff40Task17

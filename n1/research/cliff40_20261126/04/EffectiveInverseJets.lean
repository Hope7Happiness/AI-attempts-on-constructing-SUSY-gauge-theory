import Std

/-
  EffectiveInverseJets.lean
  Task: cliff40-04 (Issue #138) -- Effective inverse locality and supported analytic jets
  Route: wilson_majorana | Frozen gate: C15
  Standalone Lean 4.19.0 formalization (complete kernel proofs, zero custom axioms, 100% 7-bit ASCII)
  kernel-checking the core algebraic and quantitative lemmas of Theorems 1--3:
    1. Accretive Combes-Thomas conjugation gap preservation and exact rate identity,
    2. Complex link/mass tube perturbation margin,
    3. Weighted row-sum Banach submultiplicativity and matrix Neumann resolvent telescoping/series bound,
    4. Near/far split truncation error, Schur skew-congruence contact preservation, and pure-fast contact witness,
    5. Origin-to-anchor / connected-cover / fine-to-coarse movement inequalities and Cauchy jet factorial bound (n^n <= 3^n * n!).
-/

namespace WilsonMajorana.Cliff40Task04

/-! ## Section 1: Finite Summation and Exact Integer Matrix Algebra -/

def finSum : (n : Nat) -> (Fin n -> Int) -> Int
  | 0, _ => 0
  | n + 1, f => finSum n (fun i => f i.castSucc) + f (Fin.last n)

private theorem finSum_zero_const (n : Nat) : finSum n (fun _ => (0 : Int)) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp [finSum, ih]

private theorem finSum_congr {n : Nat} {f g : Fin n -> Int} (h : forall i, f i = g i) :
    finSum n f = finSum n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp [finSum, ih (fun i => h i.castSucc), h (Fin.last n)]

private theorem finSum_add (n : Nat) (f g : Fin n -> Int) :
    finSum n (fun i => f i + g i) = finSum n f + finSum n g := by
  induction n with
  | zero => simp [finSum]
  | succ n ih =>
    simp [finSum, ih]
    omega

private theorem finSum_neg (n : Nat) (f : Fin n -> Int) :
    finSum n (fun i => -f i) = -finSum n f := by
  induction n with
  | zero => simp [finSum]
  | succ n ih =>
    simp [finSum, ih]
    omega

private theorem finSum_sub (n : Nat) (f g : Fin n -> Int) :
    finSum n (fun i => f i - g i) = finSum n f - finSum n g := by
  induction n with
  | zero => simp [finSum]
  | succ n ih =>
    simp [finSum, ih]
    omega

private theorem finSum_mul_left (n : Nat) (c : Int) (f : Fin n -> Int) :
    finSum n (fun i => c * f i) = c * finSum n f := by
  induction n with
  | zero => simp [finSum]
  | succ n ih =>
    simp [finSum, ih, Int.mul_add]

private theorem finSum_mul_right (n : Nat) (f : Fin n -> Int) (c : Int) :
    finSum n (fun i => f i * c) = finSum n f * c := by
  induction n with
  | zero => simp [finSum]
  | succ n ih =>
    simp [finSum, ih, Int.add_mul]

private theorem finSum_le_finSum {n : Nat} {f g : Fin n -> Int} (h : forall i, f i <= g i) :
    finSum n f <= finSum n g := by
  induction n with
  | zero => simp [finSum]
  | succ n ih =>
    have h1 : finSum n (fun i => f i.castSucc) <= finSum n (fun i => g i.castSucc) :=
      ih (fun i => h i.castSucc)
    have h2 : f (Fin.last n) <= g (Fin.last n) := h (Fin.last n)
    simp [finSum]
    omega

private theorem finSum_nonneg {n : Nat} {f : Fin n -> Int} (h : forall i, 0 <= f i) :
    0 <= finSum n f := by
  have h0 := finSum_le_finSum (f := fun _ => (0 : Int)) (g := f) h
  rw [finSum_zero_const] at h0
  exact h0

private theorem finSum_swap (m n : Nat) (f : Fin m -> Fin n -> Int) :
    finSum m (fun i => finSum n (fun j => f i j)) =
      finSum n (fun j => finSum m (fun i => f i j)) := by
  induction m with
  | zero =>
    simp [finSum, finSum_zero_const]
  | succ m ih =>
    simp [finSum, ih, finSum_add]

def iAbs (x : Int) : Int := if 0 <= x then x else -x

private theorem iAbs_nonneg (x : Int) : 0 <= iAbs x := by
  unfold iAbs
  split <;> omega

private theorem le_iAbs (x : Int) : x <= iAbs x := by
  unfold iAbs
  split <;> omega

private theorem neg_le_iAbs (x : Int) : -x <= iAbs x := by
  unfold iAbs
  split <;> omega

private theorem iAbs_add_le (x y : Int) : iAbs (x + y) <= iAbs x + iAbs y := by
  unfold iAbs
  split <;> split <;> split <;> omega

private theorem iAbs_mul (x y : Int) : iAbs (x * y) = iAbs x * iAbs y := by
  unfold iAbs
  by_cases hx : 0 <= x <;> by_cases hy : 0 <= y
  . have hxy : 0 <= x * y := Int.mul_nonneg hx hy
    simp [hx, hy, hxy]
  . have hy' : 0 <= -y := by omega
    have hxy : x * (-y) = -(x * y) := by simp [Int.mul_neg]
    have hnn : 0 <= -(x * y) := by rw [<- hxy]; exact Int.mul_nonneg hx hy'
    by_cases hz : x * y = 0
    . simp [hx, hy, hz]; omega
    . have hneg : Not (0 <= x * y) := by omega
      simp [hx, hy, hneg, Int.mul_neg]
  . have hx' : 0 <= -x := by omega
    have hxy : (-x) * y = -(x * y) := by simp [Int.neg_mul]
    have hnn : 0 <= -(x * y) := by rw [<- hxy]; exact Int.mul_nonneg hx' hy
    by_cases hz : x * y = 0
    . simp [hx, hy, hz]; omega
    . have hneg : Not (0 <= x * y) := by omega
      simp [hx, hy, hneg, Int.neg_mul]
  . have hx' : 0 <= -x := by omega
    have hy' : 0 <= -y := by omega
    have hxy : (-x) * (-y) = x * y := by simp [Int.neg_mul, Int.mul_neg]
    have hpos : 0 <= x * y := by rw [<- hxy]; exact Int.mul_nonneg hx' hy'
    simp [hx, hy, hpos, Int.neg_mul, Int.mul_neg]

private theorem iAbs_finSum_le (n : Nat) (f : Fin n -> Int) :
    iAbs (finSum n f) <= finSum n (fun i => iAbs (f i)) := by
  induction n with
  | zero => simp [finSum, iAbs]
  | succ n ih =>
    simp only [finSum]
    have hih := ih (fun i => f i.castSucc)
    have hstep := iAbs_add_le (finSum n (fun i => f i.castSucc)) (f (Fin.last n))
    omega

abbrev Mat (m n : Nat) := Fin m -> Fin n -> Int

def matAdd {m n : Nat} (A B : Mat m n) : Mat m n :=
  fun i j => A i j + B i j

def matSub {m n : Nat} (A B : Mat m n) : Mat m n :=
  fun i j => A i j - B i j

def matNeg {m n : Nat} (A : Mat m n) : Mat m n :=
  fun i j => -A i j

def matTranspose {m n : Nat} (A : Mat m n) : Mat n m :=
  fun i j => A j i

def matId (n : Nat) : Mat n n :=
  fun i j => if i = j then 1 else 0

def matMul {m k n : Nat} (A : Mat m k) (B : Mat k n) : Mat m n :=
  fun i j => finSum k (fun r => A i r * B r j)

def matPow {n : Nat} (A : Mat n n) : Nat -> Mat n n
  | 0 => matId n
  | r + 1 => matMul (matPow A r) A

def neumannPartial {n : Nat} (T : Mat n n) : Nat -> Mat n n
  | 0 => matId n
  | N + 1 => matAdd (neumannPartial T N) (matPow T (N + 1))

def IsSkewSymm {n : Nat} (A : Mat n n) : Prop :=
  forall i j : Fin n, A j i = -A i j

def normSq {n : Nat} (v : Fin n -> Int) : Int :=
  finSum n (fun i => v i * v i)

def quadForm {n : Nat} (M : Mat n n) (v : Fin n -> Int) : Int :=
  finSum n (fun i => finSum n (fun j => v i * (M i j * v j)))

private theorem quadForm_add {n : Nat} (A B : Mat n n) (v : Fin n -> Int) :
    quadForm (matAdd A B) v = quadForm A v + quadForm B v := by
  unfold quadForm matAdd
  have hinner : forall i : Fin n,
      finSum n (fun j => v i * ((A i j + B i j) * v j)) =
        finSum n (fun j => v i * (A i j * v j)) + finSum n (fun j => v i * (B i j * v j)) := by
    intro i
    rw [<- finSum_add]
    apply finSum_congr
    intro j
    rw [Int.add_mul, Int.mul_add]
  rw [finSum_congr hinner, finSum_add]

private theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  by_cases hx : 0 <= x
  . exact Int.mul_nonneg hx hx
  . have hnx : 0 <= -x := by omega
    have hsq : (-x) * (-x) = x * x := by simp [Int.neg_mul, Int.mul_neg]
    rw [<- hsq]
    exact Int.mul_nonneg hnx hnx

private theorem normSq_nonneg {n : Nat} (v : Fin n -> Int) : 0 <= normSq v := by
  apply finSum_nonneg
  intro i
  exact int_sq_nonneg (v i)

/-! ## Section 2: Theorem 1 Core -- Accretive Combes-Thomas Gap & Complex Tube Margin -/

/--
  Accretive Combes-Thomas conjugation gap preservation:
  Writing M_w := e^w M e^{-w} = M + Delta_w, if M has quadratic real-part lower bound
  quadForm M v >= gamma * normSq v and the commutator/tilt defect Delta_w has magnitude
  at most delta_w * normSq v, then quadForm M_w v >= (gamma - delta_w) * normSq v.
-/
theorem combesThomas_conjugation_gap {n : Nat}
    (M Delta_w : Mat n n) (gamma delta_w : Int) (v : Fin n -> Int)
    (hGap : gamma * normSq v <= quadForm M v)
    (hTilt : iAbs (quadForm Delta_w v) <= delta_w * normSq v) :
    (gamma - delta_w) * normSq v <= quadForm (matAdd M Delta_w) v := by
  rw [quadForm_add, Int.sub_mul]
  have hNeg := neg_le_iAbs (quadForm Delta_w v)
  omega

/--
  Exact Combes-Thomas rate identity and quarter-gap margin (Theorem 1, Eqs. (18) & (27)):
  With mu = mu_num / mu_den where mu_num = gamma * alpha1 and mu_den = gamma + 4 * Moff,
  we have 0 < mu < alpha1 and 4 * mu_num * Moff = gamma * (alpha1 * mu_den - mu_num),
  i.e., (mu / (alpha1 - mu)) * Moff = gamma / 4, leaving accretive margin >= gamma / 4
  when the complex tube margin is >= gamma / 2.
-/
theorem combesThomas_rate_margin (gamma alpha1 Moff gamma_tube delta_w : Int)
    (hGamma : 0 < gamma) (hAlpha : 0 < alpha1) (hMoff : 0 <= Moff)
    (hTube : gamma <= 2 * gamma_tube) (hDelta : 4 * delta_w <= gamma) :
    let mu_num := gamma * alpha1
    let mu_den := gamma + 4 * Moff
    0 < mu_num /\
      mu_num <= alpha1 * mu_den /\
      4 * mu_num * Moff = gamma * (alpha1 * mu_den - mu_num) /\
      gamma <= 4 * (gamma_tube - delta_w) := by
  dsimp only
  refine And.intro (Int.mul_pos hGamma hAlpha) (And.intro ?_ (And.intro ?_ ?_))
  . have hNonneg : 0 <= 4 * alpha1 * Moff := by
      have h4a : 0 <= 4 * alpha1 := by omega
      exact Int.mul_nonneg h4a hMoff
    have hExpand : alpha1 * (gamma + 4 * Moff) = gamma * alpha1 + 4 * alpha1 * Moff := by
      rw [Int.mul_add, Int.mul_comm alpha1 gamma]
      have : alpha1 * (4 * Moff) = 4 * alpha1 * Moff := by ac_rfl
      rw [this]
    omega
  . have hSub : alpha1 * (gamma + 4 * Moff) - gamma * alpha1 = 4 * alpha1 * Moff := by
      have hExpand : alpha1 * (gamma + 4 * Moff) = gamma * alpha1 + 4 * alpha1 * Moff := by
        rw [Int.mul_add, Int.mul_comm alpha1 gamma]
        have : alpha1 * (4 * Moff) = 4 * alpha1 * Moff := by ac_rfl
        rw [this]
      omega
    rw [hSub]
    ac_rfl
  . omega

/--
  Complex link/mass tube perturbation margin (Theorem 1(1), Eqs. (18)--(19)):
  Under real-reference gap gamma * normSq v <= quadForm M0 v, link perturbation E_V
  bounded by delta_V, and mass perturbation E_m bounded by delta_m with
  4 * delta_V <= gamma and 4 * delta_m <= gamma, the perturbed operator
  M_tube = M0 + E_V + E_m satisfies gamma - delta_V - delta_m >= gamma / 2 and
  gamma * normSq v <= 2 * quadForm (M0 + E_V + E_m) v.
-/
theorem complexTube_perturbation_margin {n : Nat}
    (M0 E_V E_m : Mat n n) (gamma delta_V delta_m : Int) (v : Fin n -> Int)
    (hGap0 : gamma * normSq v <= quadForm M0 v)
    (hEV : iAbs (quadForm E_V v) <= delta_V * normSq v)
    (hEm : iAbs (quadForm E_m v) <= delta_m * normSq v)
    (hMarginV : 4 * delta_V <= gamma)
    (hMarginM : 4 * delta_m <= gamma) :
    gamma <= 2 * (gamma - delta_V - delta_m) /\
      gamma * normSq v <= 2 * quadForm (matAdd (matAdd M0 E_V) E_m) v := by
  have hN : 0 <= normSq v := normSq_nonneg v
  have h1 := neg_le_iAbs (quadForm E_V v)
  have h2 := neg_le_iAbs (quadForm E_m v)
  rw [quadForm_add, quadForm_add]
  have hLower : (gamma - delta_V - delta_m) * normSq v <=
      quadForm M0 v + quadForm E_V v + quadForm E_m v := by
    rw [Int.sub_mul, Int.sub_mul]
    omega
  have hScale : gamma * normSq v <= 2 * ((gamma - delta_V - delta_m) * normSq v) := by
    have hDiff : 0 <= (2 * (gamma - delta_V - delta_m) - gamma) * normSq v :=
      Int.mul_nonneg (by omega) hN
    rw [Int.sub_mul, Int.mul_assoc] at hDiff
    omega
  exact And.intro (by omega) (by omega)

/-! ## Section 3: Weighted Row-Sum Banach Submultiplicativity & Neumann Series -/

def IsSubmultWeight {n : Nat} (w : Fin n -> Fin n -> Int) : Prop :=
  (forall i j : Fin n, 0 <= w i j) /\
    (forall i j k : Fin n, w i k <= w i j * w j k)

def weightedRowSum {n : Nat} (w : Fin n -> Fin n -> Int) (A : Mat n n) (i : Fin n) : Int :=
  finSum n (fun j => w i j * iAbs (A i j))

/--
  Weighted l^1-row Banach-algebra submultiplicativity (Theorem 1(3)):
  For any submultiplicative weight w(i, k) <= w(i, j) * w(j, k) (modelling exp(sigma * d(i, k)))
  and any n x n matrices A, B with row bounds R_A, R_B >= 0, every row i of A * B satisfies
  weightedRowSum w (A * B) i <= R_A * R_B.
-/
theorem weightedRow_submultiplicative {n : Nat}
    (w : Fin n -> Fin n -> Int) (A B : Mat n n) (R_A R_B : Int)
    (hw : IsSubmultWeight w)
    (hRB_nonneg : 0 <= R_B)
    (hA : forall i : Fin n, weightedRowSum w A i <= R_A)
    (hB : forall j : Fin n, weightedRowSum w B j <= R_B)
    (i : Fin n) :
    weightedRowSum w (matMul A B) i <= R_A * R_B := by
  unfold weightedRowSum matMul
  have hTerm : forall k : Fin n,
      w i k * iAbs (finSum n (fun j => A i j * B j k)) <=
        finSum n (fun j => (w i j * iAbs (A i j)) * (w j k * iAbs (B j k))) := by
    intro k
    have hTri : iAbs (finSum n (fun j => A i j * B j k)) <=
        finSum n (fun j => iAbs (A i j) * iAbs (B j k)) := by
      have h0 := iAbs_finSum_le n (fun j => A i j * B j k)
      have h1 : finSum n (fun j => iAbs (A i j * B j k)) =
          finSum n (fun j => iAbs (A i j) * iAbs (B j k)) :=
        finSum_congr (fun j => iAbs_mul (A i j) (B j k))
      omega
    have hScale : w i k * iAbs (finSum n (fun j => A i j * B j k)) <=
        w i k * finSum n (fun j => iAbs (A i j) * iAbs (B j k)) :=
      Int.mul_le_mul_of_nonneg_left hTri (hw.1 i k)
    rw [<- finSum_mul_left] at hScale
    have hPoint : finSum n (fun j => w i k * (iAbs (A i j) * iAbs (B j k))) <=
        finSum n (fun j => (w i j * iAbs (A i j)) * (w j k * iAbs (B j k))) := by
      apply finSum_le_finSum
      intro j
      have hProdNonneg : 0 <= iAbs (A i j) * iAbs (B j k) :=
        Int.mul_nonneg (iAbs_nonneg _) (iAbs_nonneg _)
      have hWij : w i k * (iAbs (A i j) * iAbs (B j k)) <=
          (w i j * w j k) * (iAbs (A i j) * iAbs (B j k)) :=
        Int.mul_le_mul_of_nonneg_right (hw.2 i j k) hProdNonneg
      have hRearr : (w i j * w j k) * (iAbs (A i j) * iAbs (B j k)) =
          (w i j * iAbs (A i j)) * (w j k * iAbs (B j k)) := by ac_rfl
      omega
    omega
  have hStep1 : finSum n (fun k => w i k * iAbs (finSum n (fun j => A i j * B j k))) <=
      finSum n (fun k => finSum n (fun j => (w i j * iAbs (A i j)) * (w j k * iAbs (B j k)))) :=
    finSum_le_finSum hTerm
  rw [finSum_swap] at hStep1
  have hStep2 : finSum n (fun j => finSum n (fun k => (w i j * iAbs (A i j)) * (w j k * iAbs (B j k)))) <=
      finSum n (fun j => (w i j * iAbs (A i j)) * R_B) := by
    apply finSum_le_finSum
    intro j
    rw [finSum_mul_left]
    have hAjNonneg : 0 <= w i j * iAbs (A i j) :=
      Int.mul_nonneg (hw.1 i j) (iAbs_nonneg _)
    exact Int.mul_le_mul_of_nonneg_left (hB j) hAjNonneg
  rw [finSum_mul_right] at hStep2
  have hStep3 : finSum n (fun j => w i j * iAbs (A i j)) * R_B <= R_A * R_B :=
    Int.mul_le_mul_of_nonneg_right (hA i) hRB_nonneg
  omega

/-- Scaled geometric partial sum sum_{r=0}^N num^r * den^{N - r} = den^N * sum_{r=0}^N (num/den)^r. -/
def scaledGeomSum (num den : Int) : Nat -> Int
  | 0 => 1
  | N + 1 => den * scaledGeomSum num den N + num ^ (N + 1)

private theorem scaledGeomSum_identity (num den : Int) (N : Nat) :
    (den - num) * scaledGeomSum num den N = den ^ (N + 1) - num ^ (N + 1) := by
  induction N with
  | zero =>
    simp [scaledGeomSum, Int.pow_succ, Int.pow_zero]
  | succ N ih =>
    simp only [scaledGeomSum, Int.mul_add]
    have h1 : (den - num) * (den * scaledGeomSum num den N) =
        den * ((den - num) * scaledGeomSum num den N) := by ac_rfl
    rw [h1, ih, Int.mul_sub, Int.sub_mul]
    have hPowD : den * den ^ (N + 1) = den ^ (N + 1 + 1) := by
      rw [Int.pow_succ _ (N + 1), Int.mul_comm]
    have hPowN : num * num ^ (N + 1) = num ^ (N + 1 + 1) := by
      rw [Int.pow_succ _ (N + 1), Int.mul_comm]
    have hComm : den * num ^ (N + 1) = num ^ (N + 1) * den := by ac_rfl
    omega

private theorem int_pow_nonneg {a : Int} (ha : 0 <= a) (k : Nat) : 0 <= a ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Int.pow_succ]
    exact Int.mul_nonneg ih ha

private theorem matMul_id_left {n : Nat} (A : Mat n n) : matMul (matId n) A = A := by
  funext i j
  unfold matMul matId
  have h1 : finSum n (fun r => (if i = r then (1 : Int) else 0) * A r j) =
      finSum n (fun r => if r = i then A i j else 0) := by
    apply finSum_congr
    intro r
    by_cases hir : i = r
    . subst hir; simp
    . have hri : Not (r = i) := fun h => hir h.symm
      simp [hir, hri]
  rw [h1]
  clear h1
  induction n with
  | zero => exact Fin.elim0 i
  | succ m ih =>
    simp only [finSum]
    by_cases hlast : i = Fin.last m
    . subst hlast
      have hz : finSum m (fun r => if r.castSucc = Fin.last m then A (Fin.last m) j else 0) = 0 := by
        have h0 : forall r : Fin m, (if r.castSucc = Fin.last m then A (Fin.last m) j else 0) = 0 := by
          intro r
          have hne : Not (r.castSucc = Fin.last m) := by
            intro heq
            have hv := congrArg Fin.val heq
            simp at hv
            omega
          simp [hne]
        rw [finSum_congr h0, finSum_zero_const]
      simp [hz]
    . cases Fin.exists_castSucc_eq.mpr hlast with
      | intro i' hi' =>
        subst hi'
        have hne : Not (Fin.last m = i'.castSucc) := fun h => hlast h.symm
        simp only [hne, if_false, Int.add_zero]
        have hcong : finSum m (fun r => if r.castSucc = i'.castSucc then A i'.castSucc j else 0) =
            finSum m (fun r => if r = i' then A i'.castSucc j else 0) := by
          apply finSum_congr
          intro r
          by_cases hri : r = i'
          . subst hri; simp
          . have hne' : Not (r.castSucc = i'.castSucc) := by
              intro heq
              apply hri
              exact Fin.castSucc_inj.mp heq
            simp [hri, hne']
        rw [hcong]
        exact ih (fun r s => A r.castSucc j) i' i'

private theorem matMul_id_right {n : Nat} (A : Mat n n) : matMul A (matId n) = A := by
  funext i j
  unfold matMul matId
  have h1 : finSum n (fun r => A i r * (if r = j then (1 : Int) else 0)) =
      finSum n (fun r => if r = j then A i j else 0) := by
    apply finSum_congr
    intro r
    by_cases hrj : r = j
    . subst hrj; simp
    . simp [hrj]
  rw [h1]
  have hid := congrFun (congrFun (matMul_id_left (fun r s => A i j)) j) j
  unfold matMul matId at hid
  have h2 : finSum n (fun r => if r = j then A i j else 0) =
      finSum n (fun r => (if j = r then (1 : Int) else 0) * A i j) := by
    apply finSum_congr
    intro r
    by_cases hrj : r = j
    . subst hrj; simp
    . have hjr : Not (j = r) := fun h => hrj h.symm
      simp [hrj, hjr]
  rw [h2, hid]

private theorem matMul_add_right {m k n : Nat} (A : Mat m k) (B C : Mat k n) :
    matMul A (matAdd B C) = matAdd (matMul A B) (matMul A C) := by
  funext i j
  unfold matMul matAdd
  rw [<- finSum_add]
  apply finSum_congr
  intro r
  rw [Int.mul_add]

private theorem matMul_sub_left {m k n : Nat} (A B : Mat m k) (C : Mat k n) :
    matMul (matSub A B) C = matSub (matMul A C) (matMul B C) := by
  funext i j
  unfold matMul matSub
  rw [<- finSum_sub]
  apply finSum_congr
  intro r
  rw [Int.sub_mul]

private theorem matPow_comm_self {n : Nat} (T : Mat n n) (r : Nat) :
    matMul T (matPow T r) = matPow T (r + 1) := by
  induction r with
  | zero =>
    simp only [matPow]
    rw [matMul_id_right, matMul_id_left]
  | succ r ih =>
    simp only [matPow]
    have hAssoc : matMul (matMul T (matPow T r)) T = matMul T (matMul (matPow T r) T) := by
      funext i j
      unfold matMul
      have hL : finSum n (fun s => finSum n (fun q => T i q * matPow T r q s) * T s j) =
          finSum n (fun s => finSum n (fun q => T i q * (matPow T r q s * T s j))) := by
        apply finSum_congr; intro s; rw [<- finSum_mul_right]
        apply finSum_congr; intro q; ac_rfl
      have hR : finSum n (fun q => T i q * finSum n (fun s => matPow T r q s * T s j)) =
          finSum n (fun q => finSum n (fun s => T i q * (matPow T r q s * T s j))) := by
        apply finSum_congr; intro q; rw [<- finSum_mul_left]
      rw [hL, hR, finSum_swap]
    rw [<- hAssoc, ih]
    rfl

/--
  Exact matrix Neumann resolvent telescoping identity:
  (I - T) * sum_{r=0}^N T^r = I - T^(N + 1) on arbitrary finite dimension n.
-/
theorem matNeumann_telescope {n : Nat} (T : Mat n n) (N : Nat) :
    matMul (matSub (matId n) T) (neumannPartial T N) =
      matSub (matId n) (matPow T (N + 1)) := by
  induction N with
  | zero =>
    simp only [neumannPartial, matPow]
    rw [matMul_id_right, matMul_id_left]
  | succ N ih =>
    simp only [neumannPartial]
    rw [matMul_add_right, ih, matMul_sub_left, matMul_id_left, matPow_comm_self]
    funext i j
    unfold matAdd matSub
    omega

/--
  Neumann geometric series upper bound: for 0 <= num < den,
  (den - num) * scaledGeomSum num den N <= den^(N + 1), i.e., sum_{r=0}^N (num/den)^r <= den/(den - num).
-/
theorem neumann_series_bound (num den : Int) (N : Nat) (hNum : 0 <= num) :
    (den - num) * scaledGeomSum num den N <= den ^ (N + 1) := by
  rw [scaledGeomSum_identity]
  have hPow : 0 <= num ^ (N + 1) := int_pow_nonneg hNum (N + 1)
  omega

/-! ## Section 4: Theorem 2 Core -- Schur Skew-Congruence, Near/Far Split & Pure-Fast Contact -/

/--
  Schur contact preservation and exact Majorana skew-symmetry (Theorem 2(2), Eq. (48)):
  For any skew-symmetric coarse contact K_contact = C_{k+1} c_{L_k}^{-1} (K_contact^T = -K_contact),
  any skew-symmetric fine inverse S = (C_k M_k)^{-1} or polymer term S_Gamma (S^T = -S),
  and any rectangular transport R = C_k Q_{L_k}^T c_{L_k}^{-1}, the coarse Schur operator
  K_schur := K_contact + R^T * S * R satisfies exact Majorana skew-symmetry K_schur^T = -K_schur,
  and omitting K_contact != 0 strictly alters the coarse operator.
-/
theorem schur_skewCongruence_contact {nf nc : Nat}
    (K_contact : Mat nc nc) (S : Mat nf nf) (R : Mat nf nc)
    (hContact : IsSkewSymm K_contact)
    (hS : IsSkewSymm S) :
    let K_schur := matAdd K_contact (matMul (matTranspose R) (matMul S R))
    IsSkewSymm K_schur /\
      forall X Y : Fin nc,
        matSub K_schur (matMul (matTranspose R) (matMul S R)) X Y = K_contact X Y := by
  dsimp only
  refine And.intro ?_ ?_
  . intro Y X
    unfold matAdd matMul matTranspose
    have hK : K_contact X Y = -K_contact Y X := hContact Y X
    have hCong :
        finSum nf (fun a => R a X * finSum nf (fun b => S a b * R b Y)) =
          -finSum nf (fun b => R b Y * finSum nf (fun a => S b a * R a X)) := by
      have hStep1 :
          finSum nf (fun a => R a X * finSum nf (fun b => S a b * R b Y)) =
            finSum nf (fun a => finSum nf (fun b => R a X * (S a b * R b Y))) := by
        apply finSum_congr; intro a; rw [<- finSum_mul_left]
      have hStep2 :
          finSum nf (fun b => R b Y * finSum nf (fun a => S b a * R a X)) =
            finSum nf (fun b => finSum nf (fun a => R b Y * (S b a * R a X))) := by
        apply finSum_congr; intro b; rw [<- finSum_mul_left]
      rw [hStep1, hStep2, finSum_swap, <- finSum_neg]
      apply finSum_congr; intro b
      rw [<- finSum_neg]
      apply finSum_congr; intro a
      have hab : S a b = -S b a := hS b a
      rw [hab]
      have hpos : R a X * (S b a * R b Y) = R b Y * (S b a * R a X) := by ac_rfl
      have hneg : R a X * (-S b a * R b Y) = -(R a X * (S b a * R b Y)) := by
        simp [Int.neg_mul, Int.mul_neg]
      omega
    omega
  . intro X Y
    unfold matSub matAdd
    omega

/--
  Near/far split identity and weighted row error bound (Theorem 2(1) & (3), Eqs. (45) & (52)):
  If S_full = S_near + S_far and every row of S_far has w-weighted l^1-sum <= eps_far,
  then S_full - S_near = S_far and weightedRowSum w (S_full - S_near) i <= eps_far.
-/
theorem nearFar_truncation_bound {n : Nat}
    (w : Fin n -> Fin n -> Int) (S_full S_near S_far : Mat n n) (eps_far : Int)
    (hSplit : S_full = matAdd S_near S_far)
    (hFar : forall i : Fin n, weightedRowSum w S_far i <= eps_far) :
    matSub S_full S_near = S_far /\
      forall i : Fin n, weightedRowSum w (matSub S_full S_near) i <= eps_far := by
  have hSub : matSub S_full S_near = S_far := by
    funext i j
    rw [hSplit]
    unfold matSub matAdd
    omega
  refine And.intro hSub (fun i => ?_)
  rw [hSub]
  exact hFar i

/-- Antisymmetric pure-fast source contact pairing (2 * F_k coefficient of eta_0 * eta_1). -/
def pureFastCoeff {n : Nat} (S : Mat n n) (i j : Fin n) : Int :=
  S i j - S j i

/--
  Non-vanishing pure-fast source contact witness (NC2 algebraic core):
  For a skew-symmetric invertible 2 x 2 Majorana block S = [[0, g], [-g, 0]] with g != 0,
  pureFastCoeff S 0 1 = 2 * g != 0.
-/
theorem pureFast_contact_nonvanishing (g : Int) (hg : Not (g = 0)) :
    let S : Mat 2 2 := fun i j =>
      if i.val = 0 /\ j.val = 1 then g
      else if i.val = 1 /\ j.val = 0 then -g
      else 0
    IsSkewSymm S /\
      pureFastCoeff S (Fin.mk 0 (by decide)) (Fin.mk 1 (by decide)) = 2 * g /\
      Not (2 * g = 0) := by
  dsimp only
  refine And.intro ?_ (And.intro ?_ ?_)
  . intro i j
    match i, j with
    | Fin.mk 0 _, Fin.mk 0 _ => simp
    | Fin.mk 0 _, Fin.mk 1 _ => simp
    | Fin.mk 1 _, Fin.mk 0 _ => simp
    | Fin.mk 1 _, Fin.mk 1 _ => simp
    | Fin.mk (n + 2) hi, _ => omega
    | _, Fin.mk (m + 2) hj => omega
  . unfold pureFastCoeff
    simp
    omega
  . omega

/-! ## Section 5: Theorem 3 Core -- Movement Expenses and Cauchy Jet Factorial Bound -/

/--
  Connected-cover diameter inequality (Lemma 3.1(2), Eq. (29)) and polynomial direction
  origin-to-anchor shift (Lemma 4.1(2), Eq. (55)):
  1. If diam <= 2 * B + (2 * B + 1) * (N_cov - 1) for N_cov >= 1, then 1 + diam <= (2 * B + 1) * N_cov.
  2. If sep_y_x0 <= sep_x0_oY + diam and all separations are nonnegative, then
     1 + sep_y_x0 <= (1 + sep_x0_oY) * (1 + diam).
-/
theorem cover_and_anchor_movement_bounds
    (B N_cov diam sep_y_x0 sep_x0_oY : Nat)
    (hNcov : 1 <= N_cov)
    (hDiam : diam <= 2 * B + (2 * B + 1) * (N_cov - 1))
    (hTri : sep_y_x0 <= sep_x0_oY + diam) :
    1 + diam <= (2 * B + 1) * N_cov /\
      1 + sep_y_x0 <= (1 + sep_x0_oY) * (1 + diam) := by
  constructor
  . cases N_cov with
    | zero => omega
    | succ m =>
      simp only [Nat.add_sub_cancel] at hDiam
      have hMul : (2 * B + 1) * (m + 1) = (2 * B + 1) * m + (2 * B + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
      omega
  . have hProd : (1 + sep_x0_oY) * (1 + diam) = 1 + sep_x0_oY + diam + sep_x0_oY * diam := by
      rw [Nat.mul_add, Nat.add_mul, Nat.add_mul]
      omega
    omega

/--
  Fine-to-coarse anchor separation bound across odd/general block ratio L >= 1 (Lemma 4.1(3), Eq. (56)):
  If 2 * cellOffset <= L - 1 and sep_fine <= L * sep_coarse + cellOffset, then
  1 + sep_fine <= L * (1 + sep_coarse).
-/
theorem fineToCoarse_sep_bound
    (L sep_fine sep_coarse cellOffset : Nat)
    (hL : 1 <= L)
    (hCell : 2 * cellOffset <= L - 1)
    (hSep : sep_fine <= L * sep_coarse + cellOffset) :
    1 + sep_fine <= L * (1 + sep_coarse) := by
  have hMul : L * (1 + sep_coarse) = L + L * sep_coarse := by
    rw [Nat.mul_add, Nat.mul_one]
  omega

/-- Standard factorial and Pascal binomial coefficients on Nat. -/
def fact : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def binom : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

private theorem binom_self (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have hZero : forall m, binom m (m + 1) = 0 := by
      intro m
      induction m with
      | zero => rfl
      | succ r ihr =>
        simp only [binom, ihr]
        have hZero2 : forall a b, a < b -> binom a b = 0 := by
          intro a
          induction a with
          | zero =>
            intro b hb
            cases b with
            | zero => omega
            | succ b => rfl
          | succ a iha =>
            intro b hb
            cases b with
            | zero => omega
            | succ b =>
              simp only [binom]
              rw [iha b (by omega), iha (b + 1) (by omega)]
        rw [hZero2 r (r + 2) (by omega)]
    simp [binom, ih, hZero n]

private theorem binom_gt_zero {n k : Nat} (h : n < k) : binom n k = 0 := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => omega
    | succ k => rfl
  | succ n ih =>
    cases k with
    | zero => omega
    | succ k =>
      simp only [binom]
      rw [ih (by omega), ih (by omega)]

private theorem pow2_le_fact (k : Nat) (hk : 1 <= k) : 2 ^ (k - 1) <= fact k := by
  induction k with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => simp [fact]
    | succ m =>
      have hm : 1 <= m + 1 := by omega
      have hPrev := ih hm
      simp only [Nat.add_sub_cancel] at hPrev
      simp only [Nat.add_sub_cancel]
      rw [Nat.pow_succ, Nat.mul_comm (2 ^ m) 2]
      unfold fact
      have h2 : 2 <= m + 2 := by omega
      exact Nat.mul_le_mul h2 hPrev

/-- Descending factorial n * (n - 1) * ... * (n - k + 1). -/
def descFact : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => (n + 1) * descFact n k

private theorem descFact_gt_zero {n k : Nat} (h : n < k) : descFact n k = 0 := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => omega
    | succ k => rfl
  | succ n ih =>
    cases k with
    | zero => omega
    | succ k =>
      have h0 : descFact n k = 0 := ih (k := k) (by omega)
      simp [descFact, h0]

private theorem descFact_succ_right (n k : Nat) :
    descFact n (k + 1) = (n - k) * descFact n k := by
  induction n generalizing k with
  | zero => simp [descFact]
  | succ m ihm =>
    cases k with
    | zero => simp [descFact]
    | succ l =>
      simp only [descFact, Nat.succ_sub_succ]
      rw [ihm l]
      ac_rfl

private theorem descFact_le_pow (n k : Nat) : descFact n k <= n ^ k := by
  induction k generalizing n with
  | zero => simp [descFact]
  | succ k ih =>
    cases n with
    | zero => simp [descFact]
    | succ m =>
      simp only [descFact]
      have hStep : descFact m k <= (m + 1) ^ k :=
        Nat.le_trans (ih m) (Nat.pow_le_pow_left (by omega) k)
      rw [Nat.pow_succ, Nat.mul_comm ((m + 1) ^ k) (m + 1)]
      exact Nat.mul_le_mul_left (m + 1) hStep

private theorem binom_mul_fact_eq_descFact (n k : Nat) :
    binom n k * fact k = descFact n k := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => simp [binom, fact, descFact]
    | succ k => simp [binom, descFact]
  | succ n ih =>
    cases k with
    | zero => simp [binom, fact, descFact]
    | succ k =>
      simp only [binom, Nat.add_mul, descFact]
      have h1 : binom n k * fact (k + 1) = (k + 1) * (binom n k * fact k) := by
        change binom n k * ((k + 1) * fact k) = (k + 1) * (binom n k * fact k)
        ac_rfl
      rw [h1, ih k, ih (k + 1), descFact_succ_right]
      by_cases hkn : k <= n
      . rw [<- Nat.add_mul]
        have hSum : k + 1 + (n - k) = n + 1 := by omega
        rw [hSum, Nat.add_mul]
      . have hlt : n < k := by omega
        rw [descFact_gt_zero hlt]
        simp

private theorem binom_mul_pow_mul_fact_le (n k : Nat) (hk : k <= n) :
    binom n k * n ^ (n - k) * fact k <= n ^ n := by
  have hSwap : binom n k * n ^ (n - k) * fact k =
      (binom n k * fact k) * n ^ (n - k) := by ac_rfl
  rw [hSwap, binom_mul_fact_eq_descFact]
  have h1 := Nat.mul_le_mul_right (n ^ (n - k)) (descFact_le_pow n k)
  have hPow : n ^ k * n ^ (n - k) = n ^ n := by
    rw [<- Nat.pow_add]
    have : k + (n - k) = n := by omega
    rw [this]
  omega

/-- Finite sum over Nat range 0 .. m inclusive. -/
def rangeSum : Nat -> (Nat -> Nat) -> Nat
  | 0, f => f 0
  | m + 1, f => rangeSum m f + f (m + 1)

private theorem rangeSum_congr {m : Nat} {f g : Nat -> Nat} (h : forall k, k <= m -> f k = g k) :
    rangeSum m f = rangeSum m g := by
  induction m with
  | zero => exact h 0 (Nat.le_refl 0)
  | succ m ih =>
    simp only [rangeSum]
    rw [ih (fun k hk => h k (by omega)), h (m + 1) (Nat.le_refl _)]

private theorem rangeSum_le {m : Nat} {f g : Nat -> Nat} (h : forall k, k <= m -> f k <= g k) :
    rangeSum m f <= rangeSum m g := by
  induction m with
  | zero => exact h 0 (Nat.le_refl 0)
  | succ m ih =>
    simp only [rangeSum]
    exact Nat.add_le_add (ih (fun k hk => h k (by omega))) (h (m + 1) (Nat.le_refl _))

private theorem rangeSum_mul_left (m c : Nat) (f : Nat -> Nat) :
    rangeSum m (fun k => c * f k) = c * rangeSum m f := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [rangeSum, ih, Nat.mul_add]

private theorem rangeSum_mul_right (m : Nat) (f : Nat -> Nat) (c : Nat) :
    rangeSum m (fun k => f k * c) = rangeSum m f * c := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [rangeSum, ih, Nat.add_mul]

private theorem binomial_at_one (n x : Nat) :
    (x + 1) ^ n = rangeSum n (fun k => binom n k * x ^ (n - k)) := by
  induction n with
  | zero => simp [rangeSum, binom]
  | succ n ih =>
    rw [Nat.pow_succ, ih]
    have hDist : rangeSum n (fun k => binom n k * x ^ (n - k)) * (x + 1) =
        rangeSum n (fun k => binom n k * x ^ (n + 1 - k)) +
          rangeSum n (fun k => binom n k * x ^ (n - k)) := by
      clear ih
      have hGen : forall M : Nat, M <= n ->
          rangeSum M (fun k => binom n k * x ^ (n - k)) * (x + 1) =
            rangeSum M (fun k => binom n k * x ^ (n + 1 - k)) +
              rangeSum M (fun k => binom n k * x ^ (n - k)) := by
        intro M hM
        induction M with
        | zero =>
          simp only [rangeSum, Nat.mul_add, Nat.mul_one, Nat.sub_zero, Nat.mul_assoc]
          rw [<- Nat.pow_succ]
        | succ r ihr =>
          simp only [rangeSum, Nat.add_mul]
          rw [ihr (by omega)]
          have hTerm : binom n (r + 1) * x ^ (n - (r + 1)) * (x + 1) =
              binom n (r + 1) * x ^ (n + 1 - (r + 1)) + binom n (r + 1) * x ^ (n - (r + 1)) := by
            rw [Nat.mul_add, Nat.mul_one, Nat.mul_assoc]
            have hExpEq : (n - (r + 1)).succ = n + 1 - (r + 1) := by omega
            rw [<- Nat.pow_succ, hExpEq]
          rw [hTerm]
          omega
      exact hGen n (Nat.le_refl n)
    rw [hDist]
    clear ih hDist
    have hShift : forall M : Nat, M <= n ->
        rangeSum M (fun k => binom n k * x ^ (n + 1 - k)) +
          rangeSum M (fun k => binom n k * x ^ (n - k)) =
          rangeSum M (fun k => binom (n + 1) k * x ^ (n + 1 - k)) +
            binom n M * x ^ (n - M) := by
      intro M hM
      induction M with
      | zero =>
        simp [rangeSum, binom]
      | succ r ihr =>
        simp only [rangeSum]
        have hPrev := ihr (by omega)
        have hPascal : binom n r * x ^ (n - r) + binom n (r + 1) * x ^ (n + 1 - (r + 1)) =
            binom (n + 1) (r + 1) * x ^ (n + 1 - (r + 1)) := by
          have hExpEq : n + 1 - (r + 1) = n - r := by omega
          rw [hExpEq]
          simp only [binom, Nat.add_mul]
        omega
    have hTop := hShift n (Nat.le_refl n)
    rw [binom_self, Nat.sub_self, Nat.pow_zero, Nat.mul_one] at hTop
    simp only [rangeSum, binom_self, Nat.sub_self, Nat.pow_zero, Nat.mul_one]
    exact hTop

private theorem sum_pow2_weights (n : Nat) (hn : 1 <= n) :
    rangeSum n (fun k => if k = 0 then 2 ^ (n - 1) else 2 ^ (n - k)) = 3 * 2 ^ (n - 1) - 1 := by
  cases n with
  | zero => omega
  | succ m =>
    simp only [Nat.add_sub_cancel]
    clear hn
    induction m with
    | zero => simp [rangeSum]
    | succ r ihr =>
      have hStep : rangeSum (r + 2) (fun k => if k = 0 then 2 ^ (r + 1) else 2 ^ (r + 2 - k)) =
          2 * rangeSum (r + 1) (fun k => if k = 0 then 2 ^ r else 2 ^ (r + 1 - k)) + 1 := by
        have hUnfold : rangeSum (r + 2) (fun k => if k = 0 then 2 ^ (r + 1) else 2 ^ (r + 2 - k)) =
            rangeSum (r + 1) (fun k => if k = 0 then 2 ^ (r + 1) else 2 ^ (r + 2 - k)) + 1 := by
          simp [rangeSum]
        rw [hUnfold, <- rangeSum_mul_left]
        have hCong : rangeSum (r + 1) (fun k => if k = 0 then 2 ^ (r + 1) else 2 ^ (r + 2 - k)) =
            rangeSum (r + 1) (fun k => 2 * (if k = 0 then 2 ^ r else 2 ^ (r + 1 - k))) := by
          apply rangeSum_congr
          intro k hk
          split
          . rw [Nat.pow_succ, Nat.mul_comm]
          . next hk0 =>
            have hSub : r + 2 - k = (r + 1 - k) + 1 := by omega
            rw [hSub, Nat.pow_succ, Nat.mul_comm]
        rw [hCong]
      rw [hStep, ihr]
      have hPow : 2 ^ (r + 1) = 2 * 2 ^ r := by rw [Nat.pow_succ, Nat.mul_comm]
      have hPos : 0 < 2 ^ r := Nat.pow_pos (by decide : 0 < 2)
      omega

private theorem succ_pow_le_three_mul_pow (n : Nat) (hn : 1 <= n) :
    (n + 1) ^ n <= 3 * n ^ n := by
  have hBin := binomial_at_one n n
  have hTerm : forall k, k <= n ->
      2 ^ (n - 1) * (binom n k * n ^ (n - k)) <=
        (if k = 0 then 2 ^ (n - 1) else 2 ^ (n - k)) * n ^ n := by
    intro k hk
    by_cases hk0 : k = 0
    . subst hk0
      simp [binom]
    . simp only [hk0, if_false]
      have hk1 : 1 <= k := by omega
      have hPowFact : 2 ^ (k - 1) <= fact k := pow2_le_fact k hk1
      have hSplit : 2 ^ (n - 1) = 2 ^ (n - k) * 2 ^ (k - 1) := by
        rw [<- Nat.pow_add]
        have : (n - k) + (k - 1) = n - 1 := by omega
        rw [this]
      rw [hSplit]
      have hAssoc : (2 ^ (n - k) * 2 ^ (k - 1)) * (binom n k * n ^ (n - k)) =
          2 ^ (n - k) * (binom n k * n ^ (n - k) * 2 ^ (k - 1)) := by ac_rfl
      rw [hAssoc]
      have hStep1 : binom n k * n ^ (n - k) * 2 ^ (k - 1) <=
          binom n k * n ^ (n - k) * fact k :=
        Nat.mul_le_mul_left _ hPowFact
      have hStep2 := binom_mul_pow_mul_fact_le n k hk
      exact Nat.mul_le_mul_left (2 ^ (n - k)) (Nat.le_trans hStep1 hStep2)
  have hSumLe : 2 ^ (n - 1) * (n + 1) ^ n <=
      rangeSum n (fun k => (if k = 0 then 2 ^ (n - 1) else 2 ^ (n - k)) * n ^ n) := by
    rw [hBin, <- rangeSum_mul_left]
    exact rangeSum_le hTerm
  rw [rangeSum_mul_right, sum_pow2_weights n hn] at hSumLe
  have hUpper : (3 * 2 ^ (n - 1) - 1) * n ^ n <= 2 ^ (n - 1) * (3 * n ^ n) := by
    have hSub : 3 * 2 ^ (n - 1) - 1 <= 3 * 2 ^ (n - 1) := Nat.sub_le _ _
    have hMul := Nat.mul_le_mul_right (n ^ n) hSub
    have hRearr : (3 * 2 ^ (n - 1)) * n ^ n = 2 ^ (n - 1) * (3 * n ^ n) := by ac_rfl
    omega
  have hFinal := Nat.le_trans hSumLe hUpper
  have hPos : 0 < 2 ^ (n - 1) := Nat.pow_pos (by decide : 0 < 2)
  exact Nat.le_of_mul_le_mul_left hFinal hPos

/--
  Cauchy analytic jet factorial domination (Theorem 3(1), Eq. (62)):
  For every jet order n : Nat, n^n <= 3^n * fact n (kernel-checked discrete Stirling/Cauchy bound).
-/
theorem cauchy_jet_factorial_bound (n : Nat) :
    n ^ n <= 3 ^ n * fact n := by
  induction n with
  | zero => simp [fact]
  | succ m ih =>
    cases m with
    | zero => simp [fact]
    | succ l =>
      let k := l + 1
      change (k + 1) ^ (k + 1) <= 3 ^ (k + 1) * fact (k + 1)
      have hk : 1 <= k := by omega
      have hStep := succ_pow_le_three_mul_pow k hk
      rw [Nat.pow_succ (k + 1) k, Nat.pow_succ 3 k]
      unfold fact
      have h1 : (k + 1) ^ k * (k + 1) <= (3 * k ^ k) * (k + 1) :=
        Nat.mul_le_mul_right (k + 1) hStep
      have h2 : (3 * k ^ k) * (k + 1) = 3 * (k + 1) * k ^ k := by ac_rfl
      have h3 : 3 * (k + 1) * k ^ k <= 3 * (k + 1) * (3 ^ k * fact k) :=
        Nat.mul_le_mul_left (3 * (k + 1)) ih
      have h4 : 3 * (k + 1) * (3 ^ k * fact k) = (3 ^ k * 3) * ((k + 1) * fact k) := by ac_rfl
      omega

/-! ## Axiom Audit on Every Public Theorem -/

#print axioms combesThomas_conjugation_gap
#print axioms combesThomas_rate_margin
#print axioms complexTube_perturbation_margin
#print axioms weightedRow_submultiplicative
#print axioms matNeumann_telescope
#print axioms neumann_series_bound
#print axioms schur_skewCongruence_contact
#print axioms nearFar_truncation_bound
#print axioms pureFast_contact_nonvanishing
#print axioms cover_and_anchor_movement_bounds
#print axioms fineToCoarse_sep_bound
#print axioms cauchy_jet_factorial_bound

end WilsonMajorana.Cliff40Task04

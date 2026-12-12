import Lean

/-!
# November Chiral SU(5), Adjoint SU(2) Majorana, and Massive-QCD Ray Algebra

Kernel-checked representation, trace, anomaly, beta-coefficient, and mass-ray
identities bridging the November `OpenAI-chiral-20261115` (`986dd35e`) and
`OpenAI-QCD-20261104` (`53f81ca`) archives to `N = 1` `SU(2)` Wilson-Majorana SYM
(`n1/research/openai_november_reproduction_20261201/chiral/MAJORANA_SOURCE_BRIDGE.md` Section 1,
`n1/research/openai_november_reproduction_20261201/qcd/MASS_BRIDGE.md` at `91029a50`):

1. General-`n` exterior-square representation `dwedge X` on the exact
   `n*(n-1)/2`-dimensional strictly ordered basis `WedgeIdx n` and the
   `V tensor V` antisymmetrizer `I - Flip` (`YM/CF/Matter/Indices.lean:11-50`):
   - `current X` intertwines `dwedge X` through the antisymmetric embedding `qMat n`,
     with `qMat^T * qMat = 2 * I` and `qMat * qMat^T = I - Flip`;
   - `dwedge [X, Y] = [dwedge X, dwedge Y]` (Lie homomorphism for all `n` and all
     noncommuting `n x n` integer matrices `X, Y`);
   - `tr(J_-) = (n - 1) * tr X`,
     `tr(J_-^2) = (n - 2) * tr(X^2) + (tr X)^2`,
     `tr(J_-^3) = (n - 4) * tr(X^3) + 3 * (tr X) * tr(X^2)`
     proven for ALL `n : Nat` and ALL noncommuting `n x n` integer matrices `X`.
2. Three-generation chiral `SU(5)` (`3 * (10 + bar 5)`, `YM/CF/Matter/Anomaly.lean:96-111`):
   - `dim Lambda^2(C^5) = 10`, anti-fundamental tangent `antiFund X = -X^T` trace rules,
     exact linear and cubic gauge anomaly cancellation (`(5 - 4) + (-1) = 0`),
     polarized 3-generator symmetric cubic anomaly vanishing for arbitrary traceless
     noncommuting `5 x 5` matrices `X, Y, Z`, quadratic trace `12 * tr(X^2)`,
     total Weyl Dynkin index `T = 6`, and one-loop coefficient `55/3 - 4 = 43/3`.
3. Real `SU(2)` adjoint action `ad(X)(Y) = X Y - Y X` on traceless `2 x 2` matrices:
   - `3 x 3` matrix representation & Lie homomorphism on `(e_+, e_-, h)`;
   - `tr_ad(ad X * ad Y) = 4 * tr_2(X * Y)` (`T(ad) = 2`),
     `tr_ad((ad X)^3) = 0` and polarized 3-generator cubic anomaly vanishing;
   - One-Majorana = one-Weyl one-loop coefficient `22/3 - 4/3 = 6`, strictly
     distinguished from the unrooted Dirac-doubled `22/3 - 8/3 = 14/3`.
4. Massive-QCD 6-flavor splitting ray `r = (-5, -3, -1, 1, 3, 5)`
   (`YM/Massive/Kindred/Studio.lean:89-92`, `YM/Massive/Aperture/Mass.lean:71-77`):
   - `sum r_i = 0`, `sum r_i^3 = 0`, `sum r_i^2 = 70`, and exact polynomial evenness
     `prod_i (d + z * r_i) = prod_i (d - z * r_i) = d^6 - 35*d^4*z^2 + 259*d^2*z^4 - 225*z^6`.
-/

namespace NovemberAnomalyBridge

macro "int_ring" : tactic =>
  `(tactic| (
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.mul_neg, Int.neg_mul,
      Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one, Int.zero_mul, Int.mul_zero,
      Int.add_zero, Int.zero_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    try simp only [← Int.mul_assoc]
    try omega))

/-! ## Section 1: Finite Index Sums and General-`n` Matrix / Kronecker-Flip Algebra -/

private theorem sum_map_congr {α : Type} (xs : List α) {f g : α → Int}
    (h : ∀ x, f x = g x) :
    (xs.map f).sum = (xs.map g).sum := by
  rw [show f = g from funext h]

private theorem sum_append_int (xs ys : List Int) :
    (xs ++ ys).sum = xs.sum + ys.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.cons_append, List.sum_cons, ih]; omega

private theorem sum_map_zero_int {α : Type} (xs : List α) :
    (xs.map fun _ => (0 : Int)).sum = 0 := by
  induction xs with
  | nil => rfl
  | cons _ xs ih => simp only [List.map_cons, List.sum_cons, ih]; rfl

private theorem sum_map_add_int {α : Type} (xs : List α) (f g : α → Int) :
    (xs.map fun x => f x + g x).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, ih]; omega

private theorem sum_map_sub_int {α : Type} (xs : List α) (f g : α → Int) :
    (xs.map fun x => f x - g x).sum = (xs.map f).sum - (xs.map g).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, ih]; omega

private theorem sum_map_neg_int {α : Type} (xs : List α) (f : α → Int) :
    (xs.map fun x => -(f x)).sum = -((xs.map f).sum) := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, ih]; omega

private theorem sum_map_smul_left {α : Type} (xs : List α) (c : Int) (f : α → Int) :
    (xs.map fun x => c * f x).sum = c * (xs.map f).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, Int.mul_add, ih]

private theorem sum_map_smul_right {α : Type} (xs : List α) (f : α → Int) (c : Int) :
    (xs.map fun x => f x * c).sum = (xs.map f).sum * c := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, Int.add_mul, ih]

private theorem sum_comm_int {α β : Type} (xs : List α) (ys : List β) (f : α → β → Int) :
    (xs.map fun x => (ys.map fun y => f x y).sum).sum
      = (ys.map fun y => (xs.map fun x => f x y).sum).sum := by
  induction xs with
  | nil =>
    simp only [List.map_nil, List.sum_nil]
    exact (sum_map_zero_int ys).symm
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, ih, ← sum_map_add_int]

/-- Canonical duplicate-free enumeration of `Fin n`. -/
def finList : (n : Nat) → List (Fin n)
  | 0 => []
  | n + 1 => ⟨0, Nat.zero_lt_succ n⟩ :: (finList n).map Fin.succ

private theorem sum_finList_const (n : Nat) (c : Int) :
    ((finList n).map fun _ => c).sum = (n : Int) * c := by
  induction n with
  | zero => simp [finList]
  | succ n ih =>
    simp only [finList, List.map_cons, List.map_map, List.sum_cons]
    have hfn : ((fun _ : Fin (n + 1) => c) ∘ Fin.succ) = (fun _ : Fin n => c) := rfl
    rw [hfn, ih]
    have hcast : ((n + 1 : Nat) : Int) = (n : Int) + 1 := rfl
    rw [hcast, Int.add_mul, Int.one_mul, Int.add_comm]

private theorem sum_finList_delta_left {n : Nat} (q : Fin n) (f : Fin n → Int) :
    ((finList n).map fun k => if k = q then f k else 0).sum = f q := by
  induction n with
  | zero => exact Fin.elim0 q
  | succ n ih =>
    rcases q with ⟨qval, hq⟩
    cases qval with
    | zero =>
      simp only [finList, List.map_cons, List.sum_cons, ↓reduceIte, List.map_map]
      have htail :
          ((finList n).map ((fun k : Fin (n + 1) => if k = ⟨0, hq⟩ then f k else 0) ∘ Fin.succ)).sum = 0 := by
        have hzero :
            ((fun k : Fin (n + 1) => if k = ⟨0, hq⟩ then f k else 0) ∘ Fin.succ)
            = fun _ : Fin n => (0 : Int) := by
          funext k
          change (if Fin.succ k = ⟨0, hq⟩ then f (Fin.succ k) else 0) = 0
          have hne : Fin.succ k ≠ ⟨0, hq⟩ := by
            intro heq
            exact Nat.succ_ne_zero k.val (congrArg Fin.val heq)
          rw [if_neg hne]
        rw [hzero, sum_map_zero_int]
      rw [htail, Int.add_zero]
    | succ q' =>
      have hq' : q' < n := Nat.lt_of_succ_lt_succ hq
      let qFin : Fin n := ⟨q', hq'⟩
      have hqEq : (⟨q' + 1, hq⟩ : Fin (n + 1)) = qFin.succ := rfl
      rw [hqEq]
      simp only [finList, List.map_cons, List.sum_cons, List.map_map]
      have hhead : (⟨0, Nat.zero_lt_succ n⟩ : Fin (n + 1)) ≠ qFin.succ := by
        intro heq
        exact Nat.zero_ne_add_one q' (congrArg Fin.val heq)
      rw [if_neg hhead, Int.zero_add]
      have hcomp :
          ((fun k : Fin (n + 1) => if k = qFin.succ then f k else 0) ∘ Fin.succ)
          = (fun k : Fin n => if k = qFin then f k.succ else 0) := by
        funext k
        change (if k.succ = qFin.succ then f k.succ else 0) = _
        by_cases hk : k = qFin
        · subst hk; simp
        · have hks : k.succ ≠ qFin.succ := fun heq => hk (Fin.succ_inj.mp heq)
          rw [if_neg hks, if_neg hk]
      rw [hcomp, ih qFin (fun k => f k.succ)]

private theorem sum_finList_delta_right {n : Nat} (q : Fin n) (f : Fin n → Int) :
    ((finList n).map fun k => if q = k then f k else 0).sum = f q := by
  have heq : (fun k : Fin n => if q = k then f k else 0)
           = (fun k : Fin n => if k = q then f k else 0) := by
    funext k
    by_cases h : k = q
    · subst h; simp
    · have h' : q ≠ k := fun hqk => h hqk.symm
      rw [if_neg h', if_neg h]
  rw [heq, sum_finList_delta_left]

abbrev Mat (n : Nat) := Fin n → Fin n → Int
abbrev Op2 (n : Nat) := (Fin n × Fin n) → (Fin n × Fin n) → Int

def idMat (n : Nat) : Mat n :=
  fun i j => if i = j then 1 else 0

def matAdd {n : Nat} (A B : Mat n) : Mat n :=
  fun i j => A i j + B i j

def matSub {n : Nat} (A B : Mat n) : Mat n :=
  fun i j => A i j - B i j

def matNeg {n : Nat} (A : Mat n) : Mat n :=
  fun i j => -(A i j)

def matTranspose {n : Nat} (A : Mat n) : Mat n :=
  fun i j => A j i

def matMul {n : Nat} (A B : Mat n) : Mat n :=
  fun i j => ((finList n).map fun k => A i k * B k j).sum

def matComm {n : Nat} (A B : Mat n) : Mat n :=
  matSub (matMul A B) (matMul B A)

def matSq {n : Nat} (A : Mat n) : Mat n :=
  matMul A A

def matCube {n : Nat} (A : Mat n) : Mat n :=
  matMul A (matMul A A)

def matTr {n : Nat} (A : Mat n) : Int :=
  ((finList n).map fun i => A i i).sum

private theorem matMul_id_right {n : Nat} (A : Mat n) :
    matMul A (idMat n) = A := by
  funext i j
  dsimp only [matMul, idMat]
  have h : (fun k : Fin n => A i k * (if k = j then 1 else 0))
         = (fun k : Fin n => if k = j then A i k else 0) := by
    funext k; by_cases hk : k = j <;> simp [hk]
  rw [h, sum_finList_delta_left]

private theorem matMul_id_left {n : Nat} (A : Mat n) :
    matMul (idMat n) A = A := by
  funext i j
  dsimp only [matMul, idMat]
  have h : (fun k : Fin n => (if i = k then 1 else 0) * A k j)
         = (fun k : Fin n => if i = k then A k j else 0) := by
    funext k; by_cases hk : i = k <;> simp [hk]
  rw [h, sum_finList_delta_right]

private theorem matMul_assoc {n : Nat} (A B C : Mat n) :
    matMul (matMul A B) C = matMul A (matMul B C) := by
  funext i j
  dsimp only [matMul]
  have hL :
      ((finList n).map fun l => ((finList n).map fun k => A i k * B k l).sum * C l j).sum
      = ((finList n).map fun l => ((finList n).map fun k => (A i k * B k l) * C l j).sum).sum := by
    apply sum_map_congr; intro l
    exact (sum_map_smul_right (finList n) _ (C l j)).symm
  have hR :
      ((finList n).map fun k => A i k * ((finList n).map fun l => B k l * C l j).sum).sum
      = ((finList n).map fun k => ((finList n).map fun l => A i k * (B k l * C l j)).sum).sum := by
    apply sum_map_congr; intro k
    exact (sum_map_smul_left (finList n) (A i k) _).symm
  rw [hL, hR, sum_comm_int]
  apply sum_map_congr; intro k
  apply sum_map_congr; intro l
  exact Int.mul_assoc _ _ _

private theorem matTr_id (n : Nat) : matTr (idMat n) = (n : Int) := by
  dsimp only [matTr, idMat]
  simp only [↓reduceIte]
  rw [sum_finList_const, Int.mul_one]

private theorem matTr_add {n : Nat} (A B : Mat n) :
    matTr (matAdd A B) = matTr A + matTr B :=
  sum_map_add_int (finList n) (fun i => A i i) (fun i => B i i)

private theorem matTr_neg {n : Nat} (A : Mat n) :
    matTr (matNeg A) = -(matTr A) :=
  sum_map_neg_int (finList n) (fun i => A i i)

private theorem matTr_transpose {n : Nat} (A : Mat n) :
    matTr (matTranspose A) = matTr A := rfl

private theorem matTranspose_mul {n : Nat} (A B : Mat n) :
    matTranspose (matMul A B) = matMul (matTranspose B) (matTranspose A) := by
  funext i j
  dsimp only [matTranspose, matMul]
  apply sum_map_congr; intro k
  exact Int.mul_comm _ _

private theorem matTr_mul_comm {n : Nat} (A B : Mat n) :
    matTr (matMul A B) = matTr (matMul B A) := by
  dsimp only [matTr, matMul]
  rw [sum_comm_int]
  apply sum_map_congr; intro j
  apply sum_map_congr; intro i
  exact Int.mul_comm _ _

def id2 (n : Nat) : Op2 n :=
  fun p q => if p.1 = q.1 ∧ p.2 = q.2 then 1 else 0

def flipOp (n : Nat) : Op2 n :=
  fun p q => if p.1 = q.2 ∧ p.2 = q.1 then 1 else 0

def add2 {n : Nat} (M N : Op2 n) : Op2 n :=
  fun p q => M p q + N p q

def sub2 {n : Nat} (M N : Op2 n) : Op2 n :=
  fun p q => M p q - N p q

def kron {n : Nat} (A B : Mat n) : Op2 n :=
  fun p q => A p.1 q.1 * B p.2 q.2

def mul2 {n : Nat} (M N : Op2 n) : Op2 n :=
  fun p q =>
    ((finList n).map fun k => ((finList n).map fun l => M p (k, l) * N (k, l) q).sum).sum

def tr2 {n : Nat} (M : Op2 n) : Int :=
  ((finList n).map fun i => ((finList n).map fun j => M (i, j) (i, j)).sum).sum

/-- `2 * tr(P_- M) = tr(M) - tr(M * Flip)` on `V tensor V`. -/
def tr2Minus {n : Nat} (M : Op2 n) : Int :=
  tr2 M - tr2 (mul2 M (flipOp n))

/-- `ExTwo.current` (`YM/CF/Matter/Indices.lean:11`): `X tensor I + I tensor X`. -/
def current {n : Nat} (X : Mat n) : Op2 n :=
  add2 (kron X (idMat n)) (kron (idMat n) X)

private theorem tr2_add {n : Nat} (M N : Op2 n) :
    tr2 (add2 M N) = tr2 M + tr2 N := by
  dsimp only [tr2, add2]
  have h1 :
      (fun i : Fin n => ((finList n).map fun j => M (i, j) (i, j) + N (i, j) (i, j)).sum)
      = (fun i : Fin n => ((finList n).map fun j => M (i, j) (i, j)).sum
                        + ((finList n).map fun j => N (i, j) (i, j)).sum) := by
    funext i; exact sum_map_add_int (finList n) _ _
  rw [h1, sum_map_add_int]

private theorem mul2_add_left {n : Nat} (A B C : Op2 n) :
    mul2 (add2 A B) C = add2 (mul2 A C) (mul2 B C) := by
  funext p q
  dsimp only [mul2, add2]
  have h1 :
      (fun k : Fin n => ((finList n).map fun l => (A p (k, l) + B p (k, l)) * C (k, l) q).sum)
      = (fun k : Fin n => ((finList n).map fun l => A p (k, l) * C (k, l) q).sum
                        + ((finList n).map fun l => B p (k, l) * C (k, l) q).sum) := by
    funext k
    simp only [Int.add_mul]
    exact sum_map_add_int (finList n) _ _
  rw [h1, sum_map_add_int]

private theorem mul2_add_right {n : Nat} (A B C : Op2 n) :
    mul2 A (add2 B C) = add2 (mul2 A B) (mul2 A C) := by
  funext p q
  dsimp only [mul2, add2]
  have h1 :
      (fun k : Fin n => ((finList n).map fun l => A p (k, l) * (B (k, l) q + C (k, l) q)).sum)
      = (fun k : Fin n => ((finList n).map fun l => A p (k, l) * B (k, l) q).sum
                        + ((finList n).map fun l => A p (k, l) * C (k, l) q).sum) := by
    funext k
    simp only [Int.mul_add]
    exact sum_map_add_int (finList n) _ _
  rw [h1, sum_map_add_int]

private theorem tr2Minus_add {n : Nat} (M N : Op2 n) :
    tr2Minus (add2 M N) = tr2Minus M + tr2Minus N := by
  dsimp only [tr2Minus]
  rw [mul2_add_left, tr2_add, tr2_add]
  omega

/-- Kronecker trace factorization `tr(A tensor B) = tr(A) * tr(B)` (`Indices.lean:37`). -/
theorem tr2_kron {n : Nat} (A B : Mat n) :
    tr2 (kron A B) = matTr A * matTr B := by
  dsimp only [tr2, kron, matTr]
  have hinner :
      (fun i : Fin n => ((finList n).map fun j => A i i * B j j).sum)
      = (fun i : Fin n => A i i * ((finList n).map fun j => B j j).sum) := by
    funext i
    exact sum_map_smul_left (finList n) (A i i) (fun j => B j j)
  rw [hinner, sum_map_smul_right]

private theorem mul2_flip_apply {n : Nat} (M : Op2 n) (p q : Fin n × Fin n) :
    mul2 M (flipOp n) p q = M p (q.2, q.1) := by
  dsimp only [mul2, flipOp]
  have hinner :
      (fun k : Fin n => ((finList n).map fun l =>
        M p (k, l) * (if k = q.2 ∧ l = q.1 then 1 else 0)).sum)
      = (fun k : Fin n => if k = q.2 then M p (k, q.1) else 0) := by
    funext k
    by_cases hk : k = q.2
    · rw [if_pos hk]
      have hl :
          (fun l : Fin n => M p (k, l) * (if k = q.2 ∧ l = q.1 then 1 else 0))
          = (fun l : Fin n => if l = q.1 then M p (k, l) else 0) := by
        funext l
        by_cases hlq : l = q.1 <;> simp [hk, hlq]
      rw [hl, sum_finList_delta_left]
    · rw [if_neg hk]
      have hl :
          (fun l : Fin n => M p (k, l) * (if k = q.2 ∧ l = q.1 then 1 else 0))
          = (fun _ : Fin n => (0 : Int)) := by
        funext l; simp [hk]
      rw [hl, sum_map_zero_int]
  rw [hinner, sum_finList_delta_left]

/-- Swap-trace identity `tr((A tensor B) * Flip) = tr(A * B)` (`Indices.lean:34-36`). -/
theorem tr2_kron_flip {n : Nat} (A B : Mat n) :
    tr2 (mul2 (kron A B) (flipOp n)) = matTr (matMul A B) := by
  dsimp only [tr2, matTr, matMul]
  apply sum_map_congr; intro i
  apply sum_map_congr; intro j
  rw [mul2_flip_apply]
  rfl

/-- Mixed-product property `(A tensor B)(C tensor D) = (AC) tensor (BD)` (`Indices.lean:38`). -/
theorem kron_mul {n : Nat} (A B C D : Mat n) :
    mul2 (kron A B) (kron C D) = kron (matMul A C) (matMul B D) := by
  funext p q
  dsimp only [mul2, kron, matMul]
  have hinner :
      (fun k : Fin n => ((finList n).map fun l =>
        (A p.1 k * B p.2 l) * (C k q.1 * D l q.2)).sum)
      = (fun k : Fin n => (A p.1 k * C k q.1) * ((finList n).map fun l => B p.2 l * D l q.2).sum) := by
    funext k
    have hassoc :
        (fun l : Fin n => (A p.1 k * B p.2 l) * (C k q.1 * D l q.2))
        = (fun l : Fin n => (A p.1 k * C k q.1) * (B p.2 l * D l q.2)) := by
      funext l; int_ring
    rw [hassoc, sum_map_smul_left]
  rw [hinner, sum_map_smul_right]

private theorem tr2Minus_kron {n : Nat} (A B : Mat n) :
    tr2Minus (kron A B) = matTr A * matTr B - matTr (matMul A B) := by
  dsimp only [tr2Minus]
  rw [tr2_kron, tr2_kron_flip]

/-- General-`n` projector linear trace `2 * tr(P_- J) = 2 * (n - 1) * tr X`. -/
theorem tr2Minus_current_linear {n : Nat} (X : Mat n) :
    tr2Minus (current X) = 2 * (((n : Int) - 1) * matTr X) := by
  unfold current
  simp only [tr2Minus_add, tr2Minus_kron, matMul_id_right, matMul_id_left, matTr_id]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2]
  int_ring

/-- General-`n` projector quadratic trace `2 * tr(P_- J^2) = 2 * ((n - 2) * tr(X^2) + (tr X)^2)`. -/
theorem tr2Minus_current_sq {n : Nat} (X : Mat n) :
    tr2Minus (mul2 (current X) (current X))
      = 2 * (((n : Int) - 2) * matTr (matSq X) + matTr X * matTr X) := by
  unfold current matSq
  simp only [mul2_add_left, mul2_add_right, kron_mul, matMul_id_right, matMul_id_left,
             tr2Minus_add, tr2Minus_kron, matTr_id]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2]
  int_ring

/-- General-`n` projector cubic trace
    `2 * tr(P_- J^3) = 2 * ((n - 4) * tr(X^3) + 3 * (tr X) * tr(X^2))`. -/
theorem tr2Minus_current_cube {n : Nat} (X : Mat n) :
    tr2Minus (mul2 (current X) (mul2 (current X) (current X)))
      = 2 * (((n : Int) - 4) * matTr (matCube X) + 3 * matTr X * matTr (matSq X)) := by
  unfold current matCube matSq
  simp only [mul2_add_left, mul2_add_right, kron_mul, matMul_id_right, matMul_id_left,
             matMul_assoc, tr2Minus_add, tr2Minus_kron, matTr_id]
  have h2 : (2 : Int) = 1 + 1 := rfl
  have h3 : (3 : Int) = 1 + 1 + 1 := rfl
  have h4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
  rw [h2, h3, h4]
  int_ring

/-! ## Section 2: True `n*(n-1)/2` Exterior-Square Basis `WedgeIdx n` and `dwedge` -/

abbrev WedgeIdx (n : Nat) := { p : Fin n × Fin n // p.1.val < p.2.val }

def wedgeZeroSucc {n : Nat} (k : Fin n) : WedgeIdx (n + 1) :=
  ⟨(⟨0, Nat.zero_lt_succ n⟩, k.succ), Nat.zero_lt_succ k.val⟩

def wedgeSuccSucc {n : Nat} (u : WedgeIdx n) : WedgeIdx (n + 1) :=
  ⟨(u.val.1.succ, u.val.2.succ), Nat.succ_lt_succ u.property⟩

/-- Duplicate-free enumeration of all `n*(n-1)/2` strictly ordered pairs `(i, j)` (`i < j`). -/
def wedgeList : (n : Nat) → List (WedgeIdx n)
  | 0 => []
  | n + 1 => ((finList n).map wedgeZeroSucc) ++ ((wedgeList n).map wedgeSuccSucc)

/-- At `n = 5`, `Lambda^2(C^5)` has exact dimension `10`. -/
theorem wedgeList_five_length : (wedgeList 5).length = 10 := rfl

private theorem sum_wedgeList_delta {n : Nat} (w : WedgeIdx n) (f : WedgeIdx n → Int) :
    ((wedgeList n).map fun u => if u = w then f u else 0).sum = f w := by
  induction n with
  | zero => exact Fin.elim0 w.val.1
  | succ n ih =>
    rcases w with ⟨⟨⟨i, hi⟩, ⟨j, hj⟩⟩, hij⟩
    dsimp only at hij
    dsimp only [wedgeList]
    rw [List.map_append, sum_append_int, List.map_map, List.map_map]
    cases i with
    | zero =>
      cases j with
      | zero => omega
      | succ j' =>
        have hj' : j' < n := Nat.lt_of_succ_lt_succ hj
        let kFin : Fin n := ⟨j', hj'⟩
        have hwEq : (⟨(⟨0, hi⟩, ⟨j' + 1, hj⟩), hij⟩ : WedgeIdx (n + 1)) = wedgeZeroSucc kFin := rfl
        rw [hwEq]
        have hleft :
            ((fun u : WedgeIdx (n + 1) => if u = wedgeZeroSucc kFin then f u else 0) ∘ wedgeZeroSucc)
            = (fun k : Fin n => if k = kFin then f (wedgeZeroSucc k) else 0) := by
          funext k
          change (if wedgeZeroSucc k = wedgeZeroSucc kFin then f (wedgeZeroSucc k) else 0) = _
          by_cases hk : k = kFin
          · subst hk; simp
          · have hne : wedgeZeroSucc k ≠ wedgeZeroSucc kFin := by
              intro heq
              exact hk (Fin.succ_inj.mp (congrArg (fun x : WedgeIdx (n + 1) => x.val.2) heq))
            rw [if_neg hne, if_neg hk]
        have hright :
            ((fun u : WedgeIdx (n + 1) => if u = wedgeZeroSucc kFin then f u else 0) ∘ wedgeSuccSucc)
            = (fun _ : WedgeIdx n => (0 : Int)) := by
          funext u
          change (if wedgeSuccSucc u = wedgeZeroSucc kFin then f (wedgeSuccSucc u) else 0) = 0
          have hne : wedgeSuccSucc u ≠ wedgeZeroSucc kFin := by
            intro heq
            exact Nat.succ_ne_zero u.val.1.val (congrArg (fun x : WedgeIdx (n + 1) => x.val.1.val) heq)
          rw [if_neg hne]
        rw [hleft, hright, sum_finList_delta_left, sum_map_zero_int, Int.add_zero]
    | succ i' =>
      cases j with
      | zero => omega
      | succ j' =>
        have hi' : i' < n := Nat.lt_of_succ_lt_succ hi
        have hj' : j' < n := Nat.lt_of_succ_lt_succ hj
        have hij' : i' < j' := Nat.lt_of_succ_lt_succ hij
        let uFin : WedgeIdx n := ⟨(⟨i', hi'⟩, ⟨j', hj'⟩), hij'⟩
        have hwEq : (⟨(⟨i' + 1, hi⟩, ⟨j' + 1, hj⟩), hij⟩ : WedgeIdx (n + 1)) = wedgeSuccSucc uFin := rfl
        rw [hwEq]
        have hleft :
            ((fun u : WedgeIdx (n + 1) => if u = wedgeSuccSucc uFin then f u else 0) ∘ wedgeZeroSucc)
            = (fun _ : Fin n => (0 : Int)) := by
          funext k
          change (if wedgeZeroSucc k = wedgeSuccSucc uFin then f (wedgeZeroSucc k) else 0) = 0
          have hne : wedgeZeroSucc k ≠ wedgeSuccSucc uFin := by
            intro heq
            exact Nat.zero_ne_add_one i' (congrArg (fun x : WedgeIdx (n + 1) => x.val.1.val) heq)
          rw [if_neg hne]
        have hright :
            ((fun u : WedgeIdx (n + 1) => if u = wedgeSuccSucc uFin then f u else 0) ∘ wedgeSuccSucc)
            = (fun u : WedgeIdx n => if u = uFin then f (wedgeSuccSucc u) else 0) := by
          funext u
          change (if wedgeSuccSucc u = wedgeSuccSucc uFin then f (wedgeSuccSucc u) else 0) = _
          by_cases hu : u = uFin
          · subst hu; simp
          · have hne : wedgeSuccSucc u ≠ wedgeSuccSucc uFin := by
              intro heq
              apply hu
              apply Subtype.ext
              apply Prod.ext
              · exact Fin.succ_inj.mp (congrArg (fun x : WedgeIdx (n + 1) => x.val.1) heq)
              · exact Fin.succ_inj.mp (congrArg (fun x : WedgeIdx (n + 1) => x.val.2) heq)
            rw [if_neg hne, if_neg hu]
        rw [hleft, hright, sum_map_zero_int, Int.zero_add, ih uFin (fun u => f (wedgeSuccSucc u))]

abbrev WedgeMat (n : Nat) := WedgeIdx n → WedgeIdx n → Int

/-- Exact integer exterior-square generator `ExTwo.gen` (`Anomaly.lean:54-58`):
    `(dwedge X)_{(i,j),(a,b)} = X_{i,a}*delta_{j,b} + delta_{i,a}*X_{j,b}
                               - X_{i,b}*delta_{j,a} - delta_{i,b}*X_{j,a}`. -/
def dwedge {n : Nat} (X : Mat n) : WedgeMat n :=
  fun u v =>
    X u.val.1 v.val.1 * (idMat n u.val.2 v.val.2)
    + (idMat n u.val.1 v.val.1) * X u.val.2 v.val.2
    - X u.val.1 v.val.2 * (idMat n u.val.2 v.val.1)
    - (idMat n u.val.1 v.val.2) * X u.val.2 v.val.1

def mulWedge {n : Nat} (U V : WedgeMat n) : WedgeMat n :=
  fun u v => ((wedgeList n).map fun w => U u w * V w v).sum

def subWedge {n : Nat} (U V : WedgeMat n) : WedgeMat n :=
  fun u v => U u v - V u v

def commWedge {n : Nat} (U V : WedgeMat n) : WedgeMat n :=
  subWedge (mulWedge U V) (mulWedge V U)

def sqWedge {n : Nat} (U : WedgeMat n) : WedgeMat n :=
  mulWedge U U

def cubeWedge {n : Nat} (U : WedgeMat n) : WedgeMat n :=
  mulWedge U (mulWedge U U)

def trWedge {n : Nat} (U : WedgeMat n) : Int :=
  ((wedgeList n).map fun u => U u u).sum

/-- Antisymmetric isometric-up-to-2 embedding `Q : Lambda^2(Z^n) -> Z^n tensor Z^n`
    (`Indices.lean:12-33`). -/
def qMat (n : Nat) (p : Fin n × Fin n) (u : WedgeIdx n) : Int :=
  (if p.1 = u.val.1 ∧ p.2 = u.val.2 then 1 else 0)
  - (if p.1 = u.val.2 ∧ p.2 = u.val.1 then 1 else 0)

def mul2Q {n : Nat} (M : Op2 n) (R : (Fin n × Fin n) → WedgeIdx n → Int) :
    (Fin n × Fin n) → WedgeIdx n → Int :=
  fun p u =>
    ((finList n).map fun k => ((finList n).map fun l => M p (k, l) * R (k, l) u).sum).sum

def mulQW {n : Nat} (R : (Fin n × Fin n) → WedgeIdx n → Int) (U : WedgeMat n) :
    (Fin n × Fin n) → WedgeIdx n → Int :=
  fun p v => ((wedgeList n).map fun u => R p u * U u v).sum

def mulQTQ {n : Nat} (R S : (Fin n × Fin n) → WedgeIdx n → Int) : WedgeMat n :=
  fun u v =>
    ((finList n).map fun i => ((finList n).map fun j => R (i, j) u * S (i, j) v).sum).sum

private theorem sum_pair_delta {n : Nat} (a b : Fin n) (f : Fin n → Fin n → Int) :
    ((finList n).map fun i => ((finList n).map fun j =>
      if i = a ∧ j = b then f i j else 0).sum).sum = f a b := by
  have hinner :
      (fun i : Fin n => ((finList n).map fun j => if i = a ∧ j = b then f i j else 0).sum)
      = (fun i : Fin n => if i = a then f i b else 0) := by
    funext i
    by_cases hi : i = a
    · rw [if_pos hi]
      have hj :
          (fun j : Fin n => if i = a ∧ j = b then f i j else 0)
          = (fun j : Fin n => if j = b then f i j else 0) := by
        funext j; simp [hi]
      rw [hj, sum_finList_delta_left]
    · rw [if_neg hi]
      have hj :
          (fun j : Fin n => if i = a ∧ j = b then f i j else 0)
          = (fun _ : Fin n => (0 : Int)) := by
        funext j; simp [hi]
      rw [hj, sum_map_zero_int]
  rw [hinner, sum_finList_delta_left]

/-- `Q^T * Q = 2 * I` on `WedgeIdx n` (`Indices.lean` `q_inner` cleared of `1/2`). -/
theorem qMat_inner {n : Nat} (u v : WedgeIdx n) :
    mulQTQ (qMat n) (qMat n) u v = (if u = v then 2 else 0) := by
  dsimp only [mulQTQ, qMat]
  have hexp :
      (fun i : Fin n => ((finList n).map fun j =>
        ((if i = u.val.1 ∧ j = u.val.2 then (1 : Int) else 0)
         - (if i = u.val.2 ∧ j = u.val.1 then 1 else 0)) *
        ((if i = v.val.1 ∧ j = v.val.2 then (1 : Int) else 0)
         - (if i = v.val.2 ∧ j = v.val.1 then 1 else 0))).sum)
      = (fun i : Fin n =>
          ((finList n).map fun j =>
            if i = u.val.1 ∧ j = u.val.2 then (if i = v.val.1 ∧ j = v.val.2 then (1 : Int) else 0) else 0).sum
          - ((finList n).map fun j =>
            if i = u.val.1 ∧ j = u.val.2 then (if i = v.val.2 ∧ j = v.val.1 then (1 : Int) else 0) else 0).sum
          - ((finList n).map fun j =>
            if i = u.val.2 ∧ j = u.val.1 then (if i = v.val.1 ∧ j = v.val.2 then (1 : Int) else 0) else 0).sum
          + ((finList n).map fun j =>
            if i = u.val.2 ∧ j = u.val.1 then (if i = v.val.2 ∧ j = v.val.1 then (1 : Int) else 0) else 0).sum) := by
    funext i
    rw [← sum_map_sub_int, ← sum_map_sub_int, ← sum_map_add_int]
    apply sum_map_congr; intro j
    split <;> split <;> split <;> split <;> omega
  rw [hexp, sum_map_add_int, sum_map_sub_int, sum_map_sub_int]
  rw [sum_pair_delta u.val.1 u.val.2 (fun i j => if i = v.val.1 ∧ j = v.val.2 then 1 else 0),
      sum_pair_delta u.val.1 u.val.2 (fun i j => if i = v.val.2 ∧ j = v.val.1 then 1 else 0),
      sum_pair_delta u.val.2 u.val.1 (fun i j => if i = v.val.1 ∧ j = v.val.2 then 1 else 0),
      sum_pair_delta u.val.2 u.val.1 (fun i j => if i = v.val.2 ∧ j = v.val.1 then 1 else 0)]
  have hcross1 : ¬(u.val.1 = v.val.2 ∧ u.val.2 = v.val.1) := by
    rintro ⟨e1, e2⟩
    have hu := u.property; have hv := v.property
    have := congrArg Fin.val e1; have := congrArg Fin.val e2
    omega
  have hcross2 : ¬(u.val.2 = v.val.1 ∧ u.val.1 = v.val.2) :=
    fun ⟨e1, e2⟩ => hcross1 ⟨e2, e1⟩
  rw [if_neg hcross1, if_neg hcross2]
  by_cases huv : u = v
  · subst huv; simp
  · have hne1 : ¬(u.val.1 = v.val.1 ∧ u.val.2 = v.val.2) :=
      fun ⟨e1, e2⟩ => huv (Subtype.ext (Prod.ext e1 e2))
    have hne2 : ¬(u.val.2 = v.val.2 ∧ u.val.1 = v.val.1) :=
      fun ⟨e2, e1⟩ => hne1 ⟨e1, e2⟩
    rw [if_neg hne1, if_neg hne2, if_neg huv]
    rfl

private theorem qMat_apply_cases {n : Nat} (i j : Fin n) (u : WedgeIdx n) :
    qMat n (i, j) u =
      if hij : i.val < j.val then (if u = ⟨(i, j), hij⟩ then 1 else 0)
      else if hji : j.val < i.val then (if u = ⟨(j, i), hji⟩ then -1 else 0)
      else 0 := by
  dsimp only [qMat]
  by_cases hij : i.val < j.val
  · rw [dif_pos hij]
    have hsw : ¬(i = u.val.2 ∧ j = u.val.1) := by
      rintro ⟨e1, e2⟩; have hu := u.property
      have := congrArg Fin.val e1; have := congrArg Fin.val e2; omega
    rw [if_neg hsw]
    by_cases hu : u = ⟨(i, j), hij⟩
    · rw [if_pos hu]
      have hd : i = u.val.1 ∧ j = u.val.2 := by subst hu; exact ⟨rfl, rfl⟩
      rw [if_pos hd]; rfl
    · rw [if_neg hu]
      have hd : ¬(i = u.val.1 ∧ j = u.val.2) :=
        fun ⟨e1, e2⟩ => hu (Subtype.ext (Prod.ext e1.symm e2.symm))
      rw [if_neg hd]; rfl
  · rw [dif_neg hij]
    by_cases hji : j.val < i.val
    · rw [dif_pos hji]
      have hdr : ¬(i = u.val.1 ∧ j = u.val.2) := by
        rintro ⟨e1, e2⟩; have hu := u.property
        have := congrArg Fin.val e1; have := congrArg Fin.val e2; omega
      rw [if_neg hdr]
      by_cases hu : u = ⟨(j, i), hji⟩
      · rw [if_pos hu]
        have hsw : i = u.val.2 ∧ j = u.val.1 := by subst hu; exact ⟨rfl, rfl⟩
        rw [if_pos hsw]; rfl
      · rw [if_neg hu]
        have hsw : ¬(i = u.val.2 ∧ j = u.val.1) :=
          fun ⟨e1, e2⟩ => hu (Subtype.ext (Prod.ext e2.symm e1.symm))
        rw [if_neg hsw]; rfl
    · rw [dif_neg hji]
      have heq : i = j := Fin.ext (by omega)
      subst heq
      have hne : ¬(i = u.val.1 ∧ i = u.val.2) := by
        rintro ⟨e1, e2⟩; have hu := u.property
        have := congrArg Fin.val (e1.symm.trans e2); omega
      have hne' : ¬(i = u.val.2 ∧ i = u.val.1) := fun ⟨e2, e1⟩ => hne ⟨e1, e2⟩
      rw [if_neg hne, if_neg hne']; rfl

private theorem sum_qMat_mul {n : Nat} (i j : Fin n) (g : WedgeIdx n → Int) :
    ((wedgeList n).map fun u => qMat n (i, j) u * g u).sum =
      if hij : i.val < j.val then g ⟨(i, j), hij⟩
      else if hji : j.val < i.val then -(g ⟨(j, i), hji⟩)
      else 0 := by
  by_cases hij : i.val < j.val
  · rw [dif_pos hij]
    have ht :
        (fun u : WedgeIdx n => qMat n (i, j) u * g u)
        = (fun u : WedgeIdx n => if u = ⟨(i, j), hij⟩ then g u else 0) := by
      funext u
      rw [qMat_apply_cases i j u, dif_pos hij]
      by_cases hu : u = ⟨(i, j), hij⟩ <;> simp [hu]
    rw [ht, sum_wedgeList_delta]
  · rw [dif_neg hij]
    by_cases hji : j.val < i.val
    · rw [dif_pos hji]
      have ht :
          (fun u : WedgeIdx n => qMat n (i, j) u * g u)
          = (fun u : WedgeIdx n => if u = ⟨(j, i), hji⟩ then -(g u) else 0) := by
        funext u
        rw [qMat_apply_cases i j u, dif_neg hij, dif_pos hji]
        by_cases hu : u = ⟨(j, i), hji⟩ <;> simp [hu]
      rw [ht, sum_wedgeList_delta]
    · rw [dif_neg hji]
      have ht :
          (fun u : WedgeIdx n => qMat n (i, j) u * g u)
          = (fun _ : WedgeIdx n => (0 : Int)) := by
        funext u
        rw [qMat_apply_cases i j u, dif_neg hij, dif_neg hji]; simp
      rw [ht, sum_map_zero_int]

/-- `Q * Q^T = I - Flip` on `Z^n tensor Z^n` (`Indices.lean` `q_span`). -/
theorem qMat_span {n : Nat} (p q : Fin n × Fin n) :
    ((wedgeList n).map fun u => qMat n p u * qMat n q u).sum
      = sub2 (id2 n) (flipOp n) p q := by
  rcases p with ⟨i, j⟩
  rcases q with ⟨k, l⟩
  rw [sum_qMat_mul i j (fun u => qMat n (k, l) u)]
  dsimp only [sub2, id2, flipOp]
  by_cases hij : i.val < j.val
  · rw [dif_pos hij]
    dsimp only [qMat]
    by_cases h1 : i = k ∧ j = l
    · rcases h1 with ⟨rfl, rfl⟩
      have hne : ¬(i = j ∧ j = i) := by
        rintro ⟨e, _⟩; have := congrArg Fin.val e; omega
      simp [hne]
    · have h1' : ¬(k = i ∧ l = j) := fun ⟨e1, e2⟩ => h1 ⟨e1.symm, e2.symm⟩
      by_cases h2 : i = l ∧ j = k
      · rcases h2 with ⟨rfl, rfl⟩
        simp [h1, h1']
      · have h2' : ¬(k = j ∧ l = i) := fun ⟨e1, e2⟩ => h2 ⟨e2.symm, e1.symm⟩
        simp [h1, h1', h2, h2']
  · rw [dif_neg hij]
    by_cases hji : j.val < i.val
    · rw [dif_pos hji]
      dsimp only [qMat]
      by_cases h1 : i = k ∧ j = l
      · rcases h1 with ⟨rfl, rfl⟩
        have hne : ¬(i = j ∧ j = i) := by
          rintro ⟨e, _⟩; have := congrArg Fin.val e; omega
        have hne' : ¬(j = i ∧ i = j) := fun ⟨e, _⟩ => hne ⟨e.symm, e⟩
        simp [hne, hne']
      · have h1s : ¬(k = i ∧ l = j) := fun ⟨e1, e2⟩ => h1 ⟨e1.symm, e2.symm⟩
        by_cases h2 : i = l ∧ j = k
        · rcases h2 with ⟨rfl, rfl⟩
          simp [h1, h1s]
        · have h2s : ¬(k = j ∧ l = i) := fun ⟨e1, e2⟩ => h2 ⟨e2.symm, e1.symm⟩
          simp [h1, h1s, h2, h2s]
    · rw [dif_neg hji]
      have heq : i = j := Fin.ext (by omega)
      subst heq
      by_cases hkl : i = k ∧ i = l
      · rcases hkl with ⟨rfl, h2⟩; simp [h2]
      · have hkl' : ¬(i = l ∧ i = k) := fun ⟨e1, e2⟩ => hkl ⟨e2, e1⟩
        simp [hkl, hkl']

private theorem mul2Q_qMat_apply {n : Nat} (M : Op2 n) (p : Fin n × Fin n) (v : WedgeIdx n) :
    mul2Q M (qMat n) p v = M p (v.val.1, v.val.2) - M p (v.val.2, v.val.1) := by
  dsimp only [mul2Q, qMat]
  have hsplit :
      (fun k : Fin n => ((finList n).map fun l =>
        M p (k, l) * ((if k = v.val.1 ∧ l = v.val.2 then (1 : Int) else 0)
                      - (if k = v.val.2 ∧ l = v.val.1 then 1 else 0))).sum)
      = (fun k : Fin n =>
          ((finList n).map fun l => if k = v.val.1 ∧ l = v.val.2 then M p (k, l) else 0).sum
          - ((finList n).map fun l => if k = v.val.2 ∧ l = v.val.1 then M p (k, l) else 0).sum) := by
    funext k
    rw [← sum_map_sub_int]
    apply sum_map_congr; intro l
    split <;> split <;> omega
  rw [hsplit, sum_map_sub_int,
      sum_pair_delta v.val.1 v.val.2 (fun k l => M p (k, l)),
      sum_pair_delta v.val.2 v.val.1 (fun k l => M p (k, l))]

private theorem mulQW_qMat_apply {n : Nat} (U : WedgeMat n) (p : Fin n × Fin n) (v : WedgeIdx n) :
    mulQW (qMat n) U p v =
      if hij : p.1.val < p.2.val then U ⟨p, hij⟩ v
      else if hji : p.2.val < p.1.val then -(U ⟨(p.2, p.1), hji⟩ v)
      else 0 := by
  rcases p with ⟨i, j⟩
  exact sum_qMat_mul i j (fun u => U u v)

/-- Intertwining identity `(X tensor I + I tensor X) * Q = Q * dwedge(X)`
    (`Indices.lean:18` `gen_tensor`). -/
theorem current_intertwines_dwedge {n : Nat} (X : Mat n) :
    mul2Q (current X) (qMat n) = mulQW (qMat n) (dwedge X) := by
  funext ⟨i, j⟩ v
  rw [mul2Q_qMat_apply, mulQW_qMat_apply]
  dsimp only [current, add2, kron]
  by_cases hij : i.val < j.val
  · rw [dif_pos hij]; dsimp only [dwedge]; int_ring
  · rw [dif_neg hij]
    by_cases hji : j.val < i.val
    · rw [dif_pos hji]; dsimp only [dwedge]; int_ring
    · rw [dif_neg hji]
      have heq : i = j := Fin.ext (by omega)
      subst heq; int_ring

private theorem mul2Q_assoc {n : Nat} (A B : Op2 n) (R : (Fin n × Fin n) → WedgeIdx n → Int) :
    mul2Q (mul2 A B) R = mul2Q A (mul2Q B R) := by
  funext p v
  dsimp only [mul2Q, mul2]
  have hL1 :
      (fun k : Fin n => ((finList n).map fun l =>
        ((finList n).map fun r => ((finList n).map fun s => A p (r, s) * B (r, s) (k, l)).sum).sum * R (k, l) v).sum)
      = (fun k : Fin n => ((finList n).map fun l =>
        ((finList n).map fun r => ((finList n).map fun s => (A p (r, s) * B (r, s) (k, l)) * R (k, l) v).sum).sum).sum) := by
    funext k; apply sum_map_congr; intro l
    rw [← sum_map_smul_right]
    apply sum_map_congr; intro r
    exact (sum_map_smul_right (finList n) _ (R (k, l) v)).symm
  have hR1 :
      (fun r : Fin n => ((finList n).map fun s =>
        A p (r, s) * ((finList n).map fun k => ((finList n).map fun l => B (r, s) (k, l) * R (k, l) v).sum).sum).sum)
      = (fun r : Fin n => ((finList n).map fun s =>
        ((finList n).map fun k => ((finList n).map fun l => A p (r, s) * (B (r, s) (k, l) * R (k, l) v)).sum).sum).sum) := by
    funext r; apply sum_map_congr; intro s
    rw [← sum_map_smul_left]
    apply sum_map_congr; intro k
    exact (sum_map_smul_left (finList n) (A p (r, s)) _).symm
  rw [hL1, hR1]
  have hswap1 :
      ((finList n).map fun k => ((finList n).map fun l =>
        ((finList n).map fun r => ((finList n).map fun s => (A p (r, s) * B (r, s) (k, l)) * R (k, l) v).sum).sum).sum).sum
      = ((finList n).map fun r => ((finList n).map fun s =>
        ((finList n).map fun k => ((finList n).map fun l => (A p (r, s) * B (r, s) (k, l)) * R (k, l) v).sum).sum).sum).sum := by
    have hstep :
        (fun k : Fin n => ((finList n).map fun l =>
          ((finList n).map fun r => ((finList n).map fun s => (A p (r, s) * B (r, s) (k, l)) * R (k, l) v).sum).sum).sum)
        = (fun k : Fin n => ((finList n).map fun r =>
          ((finList n).map fun l => ((finList n).map fun s => (A p (r, s) * B (r, s) (k, l)) * R (k, l) v).sum).sum).sum) := by
      funext k; exact sum_comm_int (finList n) (finList n) _
    rw [hstep, sum_comm_int]
    apply sum_map_congr; intro r
    have hstep2 :
        (fun k : Fin n => ((finList n).map fun l =>
          ((finList n).map fun s => (A p (r, s) * B (r, s) (k, l)) * R (k, l) v).sum).sum)
        = (fun k : Fin n => ((finList n).map fun s =>
          ((finList n).map fun l => (A p (r, s) * B (r, s) (k, l)) * R (k, l) v).sum).sum) := by
      funext k; exact sum_comm_int (finList n) (finList n) _
    rw [hstep2, sum_comm_int]
  rw [hswap1]
  apply sum_map_congr; intro r
  apply sum_map_congr; intro s
  apply sum_map_congr; intro k
  apply sum_map_congr; intro l
  exact Int.mul_assoc _ _ _

private theorem mul2Q_mulQW_assoc {n : Nat} (A : Op2 n)
    (R : (Fin n × Fin n) → WedgeIdx n → Int) (U : WedgeMat n) :
    mul2Q A (mulQW R U) = mulQW (mul2Q A R) U := by
  funext p v
  dsimp only [mul2Q, mulQW]
  have hL :
      (fun k : Fin n => ((finList n).map fun l =>
        A p (k, l) * ((wedgeList n).map fun u => R (k, l) u * U u v).sum).sum)
      = (fun k : Fin n => ((wedgeList n).map fun u =>
        ((finList n).map fun l => A p (k, l) * (R (k, l) u * U u v)).sum).sum) := by
    funext k
    have h1 :
        (fun l : Fin n => A p (k, l) * ((wedgeList n).map fun u => R (k, l) u * U u v).sum)
        = (fun l : Fin n => ((wedgeList n).map fun u => A p (k, l) * (R (k, l) u * U u v)).sum) := by
      funext l; exact (sum_map_smul_left (wedgeList n) (A p (k, l)) _).symm
    rw [h1, sum_comm_int]
  rw [hL, sum_comm_int]
  apply sum_map_congr; intro u
  have hR :
      ((finList n).map fun k => ((finList n).map fun l => A p (k, l) * R (k, l) u).sum).sum * U u v
      = ((finList n).map fun k => ((finList n).map fun l => (A p (k, l) * R (k, l) u) * U u v).sum).sum := by
    rw [← sum_map_smul_right]
    apply sum_map_congr; intro k
    exact (sum_map_smul_right (finList n) _ (U u v)).symm
  rw [hR]
  apply sum_map_congr; intro k
  apply sum_map_congr; intro l
  exact (Int.mul_assoc _ _ _).symm

private theorem mulQW_assoc {n : Nat} (R : (Fin n × Fin n) → WedgeIdx n → Int)
    (U V : WedgeMat n) :
    mulQW (mulQW R U) V = mulQW R (mulWedge U V) := by
  funext p v
  dsimp only [mulQW, mulWedge]
  have hL :
      (fun w : WedgeIdx n => ((wedgeList n).map fun u => R p u * U u w).sum * V w v)
      = (fun w : WedgeIdx n => ((wedgeList n).map fun u => (R p u * U u w) * V w v).sum) := by
    funext w; exact (sum_map_smul_right (wedgeList n) _ (V w v)).symm
  have hR :
      (fun u : WedgeIdx n => R p u * ((wedgeList n).map fun w => U u w * V w v).sum)
      = (fun u : WedgeIdx n => ((wedgeList n).map fun w => R p u * (U u w * V w v)).sum) := by
    funext u; exact (sum_map_smul_left (wedgeList n) (R p u) _).symm
  rw [hL, hR, sum_comm_int]
  apply sum_map_congr; intro u
  apply sum_map_congr; intro w
  exact Int.mul_assoc _ _ _

private theorem mulQTQ_mulQW {n : Nat} (U : WedgeMat n) :
    mulQTQ (qMat n) (mulQW (qMat n) U) = fun u v => 2 * U u v := by
  funext u v
  dsimp only [mulQTQ, mulQW]
  have h1 :
      (fun i : Fin n => ((finList n).map fun j =>
        qMat n (i, j) u * ((wedgeList n).map fun w => qMat n (i, j) w * U w v).sum).sum)
      = (fun i : Fin n => ((wedgeList n).map fun w =>
        ((finList n).map fun j => (qMat n (i, j) u * qMat n (i, j) w) * U w v).sum).sum) := by
    funext i
    have hj :
        (fun j : Fin n => qMat n (i, j) u * ((wedgeList n).map fun w => qMat n (i, j) w * U w v).sum)
        = (fun j : Fin n => ((wedgeList n).map fun w => (qMat n (i, j) u * qMat n (i, j) w) * U w v).sum) := by
      funext j
      rw [← sum_map_smul_left]
      apply sum_map_congr; intro w
      exact (Int.mul_assoc _ _ _).symm
    rw [hj, sum_comm_int]
  rw [h1, sum_comm_int]
  have h2 :
      (fun w : WedgeIdx n => ((finList n).map fun i =>
        ((finList n).map fun j => (qMat n (i, j) u * qMat n (i, j) w) * U w v).sum).sum)
      = (fun w : WedgeIdx n => if w = u then 2 * U w v else 0) := by
    funext w
    have hpull :
        ((finList n).map fun i => ((finList n).map fun j =>
          (qMat n (i, j) u * qMat n (i, j) w) * U w v).sum).sum
        = mulQTQ (qMat n) (qMat n) u w * U w v := by
      dsimp only [mulQTQ]
      rw [← sum_map_smul_right]
      apply sum_map_congr; intro i
      exact sum_map_smul_right (finList n) _ (U w v)
    rw [hpull, qMat_inner]
    by_cases hwu : w = u
    · subst hwu; simp
    · have huw : u ≠ w := fun h => hwu h.symm
      rw [if_neg huw, if_neg hwu]; simp
  rw [h2, sum_wedgeList_delta]

private theorem trWedge_mulQTQ_mul2Q {n : Nat} (M : Op2 n) :
    trWedge (mulQTQ (qMat n) (mul2Q M (qMat n))) = tr2Minus M := by
  dsimp only [trWedge, mulQTQ]
  rw [sum_comm_int]
  have hswap :
      (fun i : Fin n => ((wedgeList n).map fun u =>
        ((finList n).map fun j => qMat n (i, j) u * mul2Q M (qMat n) (i, j) u).sum).sum)
      = (fun i : Fin n => ((finList n).map fun j =>
        ((wedgeList n).map fun u => qMat n (i, j) u * mul2Q M (qMat n) (i, j) u).sum).sum) := by
    funext i; exact sum_comm_int (wedgeList n) (finList n) _
  rw [hswap]
  have hp :
      (fun i : Fin n => ((finList n).map fun j =>
        ((wedgeList n).map fun u => qMat n (i, j) u * mul2Q M (qMat n) (i, j) u).sum).sum)
      = (fun i : Fin n => ((finList n).map fun j =>
          M (i, j) (i, j) - mul2 M (flipOp n) (i, j) (i, j)).sum) := by
    funext i; apply sum_map_congr; intro j
    rw [mul2_flip_apply, sum_qMat_mul i j (fun u => mul2Q M (qMat n) (i, j) u)]
    by_cases hij : i.val < j.val
    · rw [dif_pos hij, mul2Q_qMat_apply]
    · rw [dif_neg hij]
      by_cases hji : j.val < i.val
      · rw [dif_pos hji, mul2Q_qMat_apply]; dsimp only; omega
      · rw [dif_neg hji]
        have heq : i = j := Fin.ext (by omega)
        subst heq; dsimp only; omega
  rw [hp]
  dsimp only [tr2Minus, tr2]
  have hsub :
      (fun i : Fin n => ((finList n).map fun j =>
        M (i, j) (i, j) - mul2 M (flipOp n) (i, j) (i, j)).sum)
      = (fun i : Fin n => ((finList n).map fun j => M (i, j) (i, j)).sum
                        - ((finList n).map fun j => mul2 M (flipOp n) (i, j) (i, j)).sum) := by
    funext i; exact sum_map_sub_int (finList n) _ _
  rw [hsub, sum_map_sub_int]

private theorem two_trWedge_eq {n : Nat} (U : WedgeMat n) :
    trWedge (fun u v => 2 * U u v) = 2 * trWedge U :=
  sum_map_smul_left (wedgeList n) 2 (fun u => U u u)

/-- Lie-algebra representation homomorphism `dwedge [X, Y] = [dwedge X, dwedge Y]`
    for ALL `n : Nat` and ALL noncommuting `X, Y : Mat n`. -/
theorem dwedge_commutator {n : Nat} (X Y : Mat n) :
    dwedge (matComm X Y) = commWedge (dwedge X) (dwedge Y) := by
  funext u v
  have h2 : 2 * dwedge (matComm X Y) u v = 2 * commWedge (dwedge X) (dwedge Y) u v := by
    have hLHS :
        mulQTQ (qMat n) (mul2Q (sub2 (mul2 (current X) (current Y))
                                     (mul2 (current Y) (current X))) (qMat n)) u v
        = 2 * dwedge (matComm X Y) u v := by
      have hcur :
          sub2 (mul2 (current X) (current Y)) (mul2 (current Y) (current X))
          = current (matComm X Y) := by
        funext p q
        unfold current
        simp only [mul2_add_left, mul2_add_right, kron_mul, matMul_id_right, matMul_id_left]
        dsimp only [sub2, add2, kron, matComm, matSub]
        int_ring
      rw [hcur, current_intertwines_dwedge, mulQTQ_mulQW]
    have hRHS :
        mulQTQ (qMat n) (mul2Q (sub2 (mul2 (current X) (current Y))
                                     (mul2 (current Y) (current X))) (qMat n)) u v
        = 2 * commWedge (dwedge X) (dwedge Y) u v := by
      have hsub :
          mul2Q (sub2 (mul2 (current X) (current Y)) (mul2 (current Y) (current X))) (qMat n)
          = fun p w => mul2Q (mul2 (current X) (current Y)) (qMat n) p w
                     - mul2Q (mul2 (current Y) (current X)) (qMat n) p w := by
        funext p w
        dsimp only [mul2Q, sub2]
        have h1 :
            (fun k : Fin n => ((finList n).map fun l =>
              (mul2 (current X) (current Y) p (k, l) - mul2 (current Y) (current X) p (k, l)) * qMat n (k, l) w).sum)
            = (fun k : Fin n =>
                ((finList n).map fun l => mul2 (current X) (current Y) p (k, l) * qMat n (k, l) w).sum
                - ((finList n).map fun l => mul2 (current Y) (current X) p (k, l) * qMat n (k, l) w).sum) := by
          funext k; simp only [Int.sub_mul]; exact sum_map_sub_int (finList n) _ _
        rw [h1, sum_map_sub_int]
      have hXY :
          mul2Q (mul2 (current X) (current Y)) (qMat n)
          = mulQW (qMat n) (mulWedge (dwedge X) (dwedge Y)) := by
        rw [mul2Q_assoc, current_intertwines_dwedge Y, mul2Q_mulQW_assoc,
            current_intertwines_dwedge X, mulQW_assoc]
      have hYX :
          mul2Q (mul2 (current Y) (current X)) (qMat n)
          = mulQW (qMat n) (mulWedge (dwedge Y) (dwedge X)) := by
        rw [mul2Q_assoc, current_intertwines_dwedge X, mul2Q_mulQW_assoc,
            current_intertwines_dwedge Y, mulQW_assoc]
      have hcomb :
          (fun p w => mulQW (qMat n) (mulWedge (dwedge X) (dwedge Y)) p w
                    - mulQW (qMat n) (mulWedge (dwedge Y) (dwedge X)) p w)
          = mulQW (qMat n) (commWedge (dwedge X) (dwedge Y)) := by
        funext p w
        dsimp only [mulQW, commWedge, subWedge]
        simp only [Int.mul_sub]
        exact (sum_map_sub_int (wedgeList n) _ _).symm
      rw [hsub, hXY, hYX, hcomb, mulQTQ_mulQW]
    rw [← hLHS, hRHS]
  omega

/-- Exact general-`n` exterior-square linear trace (`Indices.lean:39-41` `trace_gen`):
    `tr_{Lambda^2}(dwedge X) = (n - 1) * tr X`. -/
theorem trWedge_dwedge_linear {n : Nat} (X : Mat n) :
    trWedge (dwedge X) = ((n : Int) - 1) * matTr X := by
  have h : 2 * trWedge (dwedge X) = 2 * (((n : Int) - 1) * matTr X) := by
    rw [← two_trWedge_eq, ← mulQTQ_mulQW (dwedge X), ← current_intertwines_dwedge,
        trWedge_mulQTQ_mul2Q, tr2Minus_current_linear]
  omega

/-- Exact general-`n` exterior-square quadratic trace (`Indices.lean:42-45` `quad_gen`):
    `tr_{Lambda^2}((dwedge X)^2) = (n - 2) * tr(X^2) + (tr X)^2`. -/
theorem trWedge_dwedge_sq {n : Nat} (X : Mat n) :
    trWedge (sqWedge (dwedge X))
      = ((n : Int) - 2) * matTr (matSq X) + matTr X * matTr X := by
  have hinter :
      mul2Q (mul2 (current X) (current X)) (qMat n)
      = mulQW (qMat n) (sqWedge (dwedge X)) := by
    unfold sqWedge
    rw [mul2Q_assoc, current_intertwines_dwedge, mul2Q_mulQW_assoc,
        current_intertwines_dwedge, mulQW_assoc]
  have h : 2 * trWedge (sqWedge (dwedge X))
         = 2 * (((n : Int) - 2) * matTr (matSq X) + matTr X * matTr X) := by
    rw [← two_trWedge_eq, ← mulQTQ_mulQW (sqWedge (dwedge X)), ← hinter,
        trWedge_mulQTQ_mul2Q, tr2Minus_current_sq]
  omega

/-- Exact general-`n` exterior-square cubic trace (`Indices.lean:46-50` `cubic_gen`):
    `tr_{Lambda^2}((dwedge X)^3) = (n - 4) * tr(X^3) + 3 * (tr X) * tr(X^2)`. -/
theorem trWedge_dwedge_cube {n : Nat} (X : Mat n) :
    trWedge (cubeWedge (dwedge X))
      = ((n : Int) - 4) * matTr (matCube X) + 3 * matTr X * matTr (matSq X) := by
  have hinter2 :
      mul2Q (mul2 (current X) (current X)) (qMat n)
      = mulQW (qMat n) (mulWedge (dwedge X) (dwedge X)) := by
    rw [mul2Q_assoc, current_intertwines_dwedge, mul2Q_mulQW_assoc,
        current_intertwines_dwedge, mulQW_assoc]
  have hinter3 :
      mul2Q (mul2 (current X) (mul2 (current X) (current X))) (qMat n)
      = mulQW (qMat n) (cubeWedge (dwedge X)) := by
    unfold cubeWedge
    rw [mul2Q_assoc, hinter2, mul2Q_mulQW_assoc,
        current_intertwines_dwedge, mulQW_assoc]
  have h : 2 * trWedge (cubeWedge (dwedge X))
         = 2 * (((n : Int) - 4) * matTr (matCube X) + 3 * matTr X * matTr (matSq X)) := by
    rw [← two_trWedge_eq, ← mulQTQ_mulQW (cubeWedge (dwedge X)), ← hinter3,
        trWedge_mulQTQ_mul2Q, tr2Minus_current_cube]
  omega

/-! ## Section 3: Anti-Fundamental Tangent `-X^T`, Chiral `SU(5)` `3 * (10 + bar 5)`
    Anomaly Cancellation, Polarized Tensor, and Exact `43/3` Beta Coefficient -/

/-- Complex-linear anti-fundamental Lie generator `-X^T` (`MatterOrbit.lean:36-49`). -/
def antiFund {n : Nat} (X : Mat n) : Mat n :=
  matNeg (matTranspose X)

private theorem matMul_neg_neg {n : Nat} (A B : Mat n) :
    matMul (matNeg A) (matNeg B) = matMul A B := by
  funext i j
  dsimp only [matMul, matNeg]
  apply sum_map_congr; intro k
  exact Int.neg_mul_neg _ _

private theorem matMul_neg_left {n : Nat} (A B : Mat n) :
    matMul (matNeg A) B = matNeg (matMul A B) := by
  funext i j
  dsimp only [matMul, matNeg]
  simp only [Int.neg_mul]
  exact sum_map_neg_int (finList n) _

/-- Linear, quadratic, and cubic traces of the anti-fundamental generator `-X^T`:
    quadratic keeps sign, linear and cubic reverse sign (`MAJORANA_SOURCE_BRIDGE.md` Section 1). -/
theorem antiFund_traces {n : Nat} (X : Mat n) :
    matTr (antiFund X) = -(matTr X)
    ∧ matTr (matSq (antiFund X)) = matTr (matSq X)
    ∧ matTr (matCube (antiFund X)) = -(matTr (matCube X)) := by
  refine ⟨?_, ?_, ?_⟩
  · unfold antiFund; rw [matTr_neg, matTr_transpose]
  · unfold antiFund matSq
    rw [matMul_neg_neg, ← matTranspose_mul, matTr_transpose]
  · unfold antiFund matCube
    rw [matMul_neg_neg, matMul_neg_left, matTr_neg,
        ← matTranspose_mul, ← matTranspose_mul, matTr_transpose, matMul_assoc]

/-- Three-generation `SU(5)` `3 * (10 + bar 5)` local polynomial theorem
    (`YM/CF/Matter/Anomaly.lean:104-111` `SU.local_polynomial`):
    for EVERY traceless `5 x 5` matrix `X` (`matTr X = 0`, no diagonalizability assumed),
    total linear trace = `0`, total quadratic trace = `12 * tr(X^2)`,
    and total cubic anomaly trace = `0` (`(5 - 4) + (-1) = 0`). -/
theorem su5_three_gen_anomaly_traces (X : Mat 5) (htr : matTr X = 0) :
    3 * (trWedge (dwedge X) + matTr (antiFund X)) = 0
    ∧ 3 * (trWedge (sqWedge (dwedge X)) + matTr (matSq (antiFund X))) = 12 * matTr (matSq X)
    ∧ 3 * (trWedge (cubeWedge (dwedge X)) + matTr (matCube (antiFund X))) = 0 := by
  obtain ⟨h1, h2, h3⟩ := antiFund_traces X
  rw [trWedge_dwedge_linear, trWedge_dwedge_sq, trWedge_dwedge_cube, h1, h2, h3, htr]
  refine ⟨by omega, ?_, by omega⟩
  change 3 * (((5 : Int) - 2) * matTr (matSq X) + 0 * 0 + matTr (matSq X)) = 12 * matTr (matSq X)
  omega

/-- Polarized 3-generator symmetric cubic anomaly combination via finite-difference
    polarization `C(X+Y+Z) - C(X+Y) - C(X+Z) - C(Y+Z) + C(X) + C(Y) + C(Z)`. -/
def su5CubicTotal (X : Mat 5) : Int :=
  3 * (trWedge (cubeWedge (dwedge X)) + matTr (matCube (antiFund X)))

/-- Polarized three-generator `SU(5)` `3 * (10 + bar 5)` cubic gauge anomaly vanishes
    for ALL traceless noncommuting `5 x 5` matrices `X, Y, Z`. -/
theorem su5_three_gen_polarized_cubic_zero (X Y Z : Mat 5)
    (hX : matTr X = 0) (hY : matTr Y = 0) (hZ : matTr Z = 0) :
    su5CubicTotal (matAdd (matAdd X Y) Z)
    - su5CubicTotal (matAdd X Y)
    - su5CubicTotal (matAdd X Z)
    - su5CubicTotal (matAdd Y Z)
    + su5CubicTotal X + su5CubicTotal Y + su5CubicTotal Z = 0 := by
  have hXY : matTr (matAdd X Y) = 0 := by rw [matTr_add, hX, hY]; rfl
  have hXZ : matTr (matAdd X Z) = 0 := by rw [matTr_add, hX, hZ]; rfl
  have hYZ : matTr (matAdd Y Z) = 0 := by rw [matTr_add, hY, hZ]; rfl
  have hXYZ : matTr (matAdd (matAdd X Y) Z) = 0 := by rw [matTr_add, hXY, hZ]; rfl
  unfold su5CubicTotal
  rw [(su5_three_gen_anomaly_traces _ hXYZ).2.2,
      (su5_three_gen_anomaly_traces _ hXY).2.2,
      (su5_three_gen_anomaly_traces _ hXZ).2.2,
      (su5_three_gen_anomaly_traces _ hYZ).2.2,
      (su5_three_gen_anomaly_traces _ hX).2.2,
      (su5_three_gen_anomaly_traces _ hY).2.2,
      (su5_three_gen_anomaly_traces _ hZ).2.2]
  rfl

/-- Exact formal fraction `(num, den)` for rational Dynkin-index and one-loop beta arithmetic. -/
structure RatQ where
  num : Int
  den : Int
  deriving DecidableEq, Repr

def ratEq (p q : RatQ) : Prop :=
  p.num * q.den = q.num * p.den

instance (p q : RatQ) : Decidable (ratEq p q) :=
  inferInstanceAs (Decidable (p.num * q.den = q.num * p.den))

def ratAdd (p q : RatQ) : RatQ :=
  ⟨p.num * q.den + q.num * p.den, p.den * q.den⟩

def ratSub (p q : RatQ) : RatQ :=
  ⟨p.num * q.den - q.num * p.den, p.den * q.den⟩

def ratMul (p q : RatQ) : RatQ :=
  ⟨p.num * q.num, p.den * q.den⟩

/-- Fundamental index `T(fund) = 1/2` and exterior-square index `T(Lambda^2 C^n) = (n - 2)/2`. -/
def dynkinFund : RatQ := ⟨1, 2⟩
def dynkinWedge (n : Int) : RatQ := ⟨n - 2, 2⟩

/-- One-loop Weyl beta-coefficient formula `(11/3) * C_A - (2/3) * T_Weyl`. -/
def oneLoopBetaWeyl (cA : Int) (tWeyl : RatQ) : RatQ :=
  ratSub (ratMul ⟨11, 3⟩ ⟨cA, 1⟩) (ratMul ⟨2, 3⟩ tWeyl)

/-- One-loop Dirac beta-coefficient formula `(11/3) * C_A - (4/3) * T_Dirac`. -/
def oneLoopBetaDirac (cA : Int) (tDirac : RatQ) : RatQ :=
  ratSub (ratMul ⟨11, 3⟩ ⟨cA, 1⟩) (ratMul ⟨4, 3⟩ tDirac)

/-- Three-generation `SU(5)` Dynkin index `3 * (T(10) + T(bar 5)) = 3 * (3/2 + 1/2) = 6`
    and exact one-loop coefficient `(11/3)*5 - (2/3)*6 = 55/3 - 4 = 43/3`
    (`CLAIM.md` L5, L32; `SU5RunningTarget.lean:15-25`). -/
theorem su5_three_gen_dynkin_and_beta :
    let tGen := ratAdd (dynkinWedge 5) dynkinFund
    let tThree := ratMul ⟨3, 1⟩ tGen
    ratEq tGen ⟨2, 1⟩
    ∧ ratEq tThree ⟨6, 1⟩
    ∧ ratEq (oneLoopBetaWeyl 5 tThree) ⟨43, 3⟩ := by
  decide

/-! ## Section 4: Real `SU(2)` Adjoint Action on Traceless `2 x 2` Matrices and `b_0 = 6` -/

structure Mat2 where
  a11 : Int
  a12 : Int
  a21 : Int
  a22 : Int
  deriving DecidableEq, Repr

def mul2x2 (A B : Mat2) : Mat2 :=
  ⟨ A.a11 * B.a11 + A.a12 * B.a21,
    A.a11 * B.a12 + A.a12 * B.a22,
    A.a21 * B.a11 + A.a22 * B.a21,
    A.a21 * B.a12 + A.a22 * B.a22 ⟩

def sub2x2 (A B : Mat2) : Mat2 :=
  ⟨A.a11 - B.a11, A.a12 - B.a12, A.a21 - B.a21, A.a22 - B.a22⟩

def comm2x2 (A B : Mat2) : Mat2 :=
  sub2x2 (mul2x2 A B) (mul2x2 B A)

def tr2x2 (A : Mat2) : Int :=
  A.a11 + A.a22

/-- Every commutator of `2 x 2` matrices is traceless. -/
theorem mat2_commutator_traceless (A B : Mat2) :
    tr2x2 (comm2x2 A B) = 0 := by
  cases A; cases B
  dsimp only [tr2x2, comm2x2, sub2x2, mul2x2]
  int_ring

/-- Traceless `2 x 2` matrix `[[h, ep], [em, -h]]` in the Chevalley basis `(e_+, e_-, h)`. -/
structure Sl2 where
  ep : Int
  em : Int
  h  : Int
  deriving DecidableEq, Repr

def toMat2 (X : Sl2) : Mat2 :=
  ⟨X.h, X.ep, X.em, -X.h⟩

def lieSl2 (X Y : Sl2) : Sl2 :=
  let C := comm2x2 (toMat2 X) (toMat2 Y)
  ⟨C.a12, C.a21, C.a11⟩

structure Mat3 where
  m11 : Int
  m12 : Int
  m13 : Int
  m21 : Int
  m22 : Int
  m23 : Int
  m31 : Int
  m32 : Int
  m33 : Int
  deriving DecidableEq, Repr

def applyAd3 (M : Mat3) (v : Sl2) : Sl2 :=
  ⟨ M.m11 * v.ep + M.m12 * v.em + M.m13 * v.h,
    M.m21 * v.ep + M.m22 * v.em + M.m23 * v.h,
    M.m31 * v.ep + M.m32 * v.em + M.m33 * v.h ⟩

def mul3 (A B : Mat3) : Mat3 :=
  ⟨ A.m11 * B.m11 + A.m12 * B.m21 + A.m13 * B.m31,
    A.m11 * B.m12 + A.m12 * B.m22 + A.m13 * B.m32,
    A.m11 * B.m13 + A.m12 * B.m23 + A.m13 * B.m33,
    A.m21 * B.m11 + A.m22 * B.m21 + A.m23 * B.m31,
    A.m21 * B.m12 + A.m22 * B.m22 + A.m23 * B.m32,
    A.m21 * B.m13 + A.m22 * B.m23 + A.m23 * B.m33,
    A.m31 * B.m11 + A.m32 * B.m21 + A.m33 * B.m31,
    A.m31 * B.m12 + A.m32 * B.m22 + A.m33 * B.m32,
    A.m31 * B.m13 + A.m32 * B.m23 + A.m33 * B.m33 ⟩

def sub3 (A B : Mat3) : Mat3 :=
  ⟨ A.m11 - B.m11, A.m12 - B.m12, A.m13 - B.m13,
    A.m21 - B.m21, A.m22 - B.m22, A.m23 - B.m23,
    A.m31 - B.m31, A.m32 - B.m32, A.m33 - B.m33 ⟩

def comm3 (A B : Mat3) : Mat3 :=
  sub3 (mul3 A B) (mul3 B A)

def cube3 (A : Mat3) : Mat3 :=
  mul3 A (mul3 A A)

def tr3 (A : Mat3) : Int :=
  A.m11 + A.m22 + A.m33

/-- Explicit `3 x 3` matrix of `ad(X)(Y) = X Y - Y X` in the basis `(e_+, e_-, h)`
    (`check_november_su5_majorana.py:44-49`). -/
def adMat3 (X : Sl2) : Mat3 :=
  ⟨  2 * X.h,        0, -2 * X.ep,
           0, -2 * X.h,  2 * X.em,
       -X.em,     X.ep,         0 ⟩

/-- `adMat3 X` represents the exact `2 x 2` matrix commutator `X Y - Y X` on `Sl2`. -/
theorem adMat3_represents_commutator (X Y : Sl2) :
    toMat2 (applyAd3 (adMat3 X) Y) = comm2x2 (toMat2 X) (toMat2 Y) := by
  cases X; cases Y
  have h2 : (2 : Int) = 1 + 1 := rfl
  have hm2 : (-2 : Int) = -(1 + 1) := rfl
  dsimp only [toMat2, applyAd3, adMat3, comm2x2, sub2x2, mul2x2]
  rw [Mat2.mk.injEq]
  try rw [hm2]
  try rw [h2]
  and_intros <;> int_ring

/-- Jacobi / Lie-algebra homomorphism `ad([X, Y]) = [ad X, ad Y]`. -/
theorem adMat3_lie_hom (X Y : Sl2) :
    adMat3 (lieSl2 X Y) = comm3 (adMat3 X) (adMat3 Y) := by
  cases X; cases Y
  have h2 : (2 : Int) = 1 + 1 := rfl
  have hm2 : (-2 : Int) = -(1 + 1) := rfl
  dsimp only [adMat3, lieSl2, toMat2, comm2x2, sub2x2, mul2x2, comm3, sub3, mul3]
  rw [Mat3.mk.injEq]
  try rw [hm2]
  try rw [h2]
  and_intros <;> int_ring

/-- Quadratic adjoint trace identity (`MAJORANA_SOURCE_BRIDGE.md` Section 1):
    `tr_ad(ad X * ad Y) = 4 * tr_2(X * Y)` for ALL `X, Y : Sl2` (`T(ad) = 4 * (1/2) = 2`). -/
theorem su2_ad_killing_trace (X Y : Sl2) :
    tr3 (mul3 (adMat3 X) (adMat3 Y)) = 4 * tr2x2 (mul2x2 (toMat2 X) (toMat2 Y)) := by
  cases X; cases Y
  have h2 : (2 : Int) = 1 + 1 := rfl
  have hm2 : (-2 : Int) = -(1 + 1) := rfl
  have h4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
  dsimp only [tr3, mul3, adMat3, tr2x2, mul2x2, toMat2]
  try rw [hm2]
  rw [h2, h4]
  int_ring

/-- Cubic anomaly cancellation for the real `SU(2)` adjoint representation:
    `tr_ad((ad X)^3) = 0` for ALL `X : Sl2`. -/
theorem su2_ad_cubic_zero (X : Sl2) :
    tr3 (cube3 (adMat3 X)) = 0 := by
  cases X
  have h2 : (2 : Int) = 1 + 1 := rfl
  have hm2 : (-2 : Int) = -(1 + 1) := rfl
  dsimp only [tr3, cube3, mul3, adMat3]
  try rw [hm2]
  rw [h2]
  int_ring

/-- Full 6-permutation symmetrized cubic trace `sum_{sigma in S_3} tr(A_{sigma 1} A_{sigma 2} A_{sigma 3})`
    vanishes identically on the `SU(2)` adjoint for ALL `X, Y, Z : Sl2`. -/
theorem su2_ad_polarized_cubic_zero (X Y Z : Sl2) :
    let A := adMat3 X
    let B := adMat3 Y
    let C := adMat3 Z
    tr3 (mul3 A (mul3 B C)) + tr3 (mul3 A (mul3 C B))
    + tr3 (mul3 B (mul3 A C)) + tr3 (mul3 B (mul3 C A))
    + tr3 (mul3 C (mul3 A B)) + tr3 (mul3 C (mul3 B A)) = 0 := by
  cases X; cases Y; cases Z
  have h2 : (2 : Int) = 1 + 1 := rfl
  have hm2 : (-2 : Int) = -(1 + 1) := rfl
  dsimp only [tr3, mul3, adMat3]
  try rw [hm2]
  rw [h2]
  int_ring

/-- For `N = 1` `SU(2)` SYM (`C_A = 2`, `T(ad) = 4 * T(fund) = 2`), one Majorana gluino
    contributes one Weyl fermion to the one-loop coefficient:
    `b_0 = 22/3 - 4/3 = 6`, strictly unequal to the Dirac-doubled `22/3 - 8/3 = 14/3`
    (`MAJORANA_SOURCE_BRIDGE.md` Section 1). -/
theorem su2_majorana_vs_dirac_beta :
    let tAd := ratMul ⟨4, 1⟩ dynkinFund
    let b0Majorana := oneLoopBetaWeyl 2 tAd
    let b0DiracDoubled := oneLoopBetaDirac 2 tAd
    ratEq tAd ⟨2, 1⟩
    ∧ ratEq b0Majorana ⟨6, 1⟩
    ∧ ratEq b0DiracDoubled ⟨14, 3⟩
    ∧ ¬ ratEq b0Majorana b0DiracDoubled := by
  decide

/-! ## Section 5: Massive-QCD 6-Flavor Splitting Ray `r = (-5, -3, -1, 1, 3, 5)` -/

/-- Exact 6-flavor splitting ray `rayU` (`YM/Massive/Kindred/Studio.lean:89`). -/
def qcdRay6 : List Int := [-5, -3, -1, 1, 3, 5]

def prodList (xs : List Int) : Int :=
  xs.foldr (· * ·) 1

/-- `qcdRay6` has 6 distinct flavors (`Studio.lean:92` `splitU`). -/
theorem qcdRay6_nodup_and_len :
    qcdRay6.Nodup ∧ qcdRay6.length = 6 := by
  decide

/-- Linear sea-mass sum vanishes (`Studio.lean:91` `unmarkU`), quadratic sum is `70`
    (`F''(0) = -70 F(0) Tr D^{-2}` in `MASS_BRIDGE.md`), and cubic sum vanishes. -/
theorem qcdRay6_moment_identities :
    qcdRay6.sum = 0
    ∧ (qcdRay6.map fun r => r * r).sum = 70
    ∧ (qcdRay6.map fun r => r * r * r).sum = 0 := by
  decide

private theorem pair_diff_sq (d z r : Int) :
    (d + z * (-r)) * (d + z * r) = d * d - (r * r) * (z * z) := by
  int_ring

private theorem cubic_factor_expand (u v : Int) :
    (u - 25 * v) * ((u - 9 * v) * (u - v))
      = u * u * u - 35 * (u * u) * v + 259 * u * (v * v) - 225 * (v * v * v) := by
  have h1 : (u - 9 * v) * (u - v) = u * u - 10 * (u * v) + 9 * (v * v) := by
    have h9 : (9 : Int) = 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 := rfl
    have h10 : (10 : Int) = 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 := rfl
    rw [h9, h10]
    int_ring
  rw [h1]
  have hlin (A B C : Int) :
      (u - 25 * v) * (A - 10 * B + 9 * C)
      = u * A - 10 * (u * B) + 9 * (u * C)
        - 25 * (v * A) + 250 * (v * B) - 225 * (v * C) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_neg]
    have m1 : u * (10 * B) = 10 * (u * B) := by int_ring
    have m2 : u * (9 * C) = 9 * (u * C) := by int_ring
    have m3 : (25 * v) * A = 25 * (v * A) := by int_ring
    have m4 : (25 * v) * (10 * B) = 250 * (v * B) := by
      have : (25 * v) * (10 * B) = (25 * 10) * (v * B) := by int_ring
      exact this
    have m5 : (25 * v) * (9 * C) = 225 * (v * C) := by
      have : (25 * v) * (9 * C) = (25 * 9) * (v * C) := by int_ring
      exact this
    rw [m1, m2, m3, m4, m5]
    omega
  rw [hlin (u * u) (u * v) (v * v)]
  have e1 : u * (u * u) = u * u * u := by int_ring
  have e2 : u * (u * v) = (u * u) * v := by int_ring
  have e3 : v * (u * u) = (u * u) * v := by int_ring
  have e4 : v * (u * v) = u * (v * v) := by int_ring
  have e5 : v * (v * v) = v * v * v := by int_ring
  rw [e1, e2, e3, e4, e5]
  have f1 : 35 * (u * u) * v = 35 * ((u * u) * v) := by int_ring
  have f2 : 259 * u * (v * v) = 259 * (u * (v * v)) := by int_ring
  rw [f1, f2]
  omega

/-- Exact polynomial evenness of the 6-flavor determinant ray (`MASS_BRIDGE.md`):
    `prod_{r in qcdRay6} (d + z * r) = prod_{r in qcdRay6} (d - z * r)` and explicit
    even degree-6 expansion `d^6 - 35 * d^4 * z^2 + 259 * d^2 * z^4 - 225 * z^6`. -/
theorem qcdRay6_even_polynomial (d z : Int) :
    prodList (qcdRay6.map fun r => d + z * r)
      = prodList (qcdRay6.map fun r => d - z * r)
    ∧ prodList (qcdRay6.map fun r => d + z * r)
      = (d * d * d * d * d * d)
        - 35 * (d * d * d * d) * (z * z)
        + 259 * (d * d) * (z * z * z * z)
        - 225 * (z * z * z * z * z * z) := by
  dsimp only [qcdRay6, List.map, prodList, List.foldr]
  have hpairL :
      (d + z * -5) * ((d + z * -3) * ((d + z * -1) * ((d + z * 1) * ((d + z * 3) * ((d + z * 5) * 1)))))
      = ((d + z * (-5)) * (d + z * 5))
        * (((d + z * (-3)) * (d + z * 3)) * ((d + z * (-1)) * (d + z * 1))) := by
    have hm5 : (-5 : Int) = -(5 : Int) := rfl
    have hm3 : (-3 : Int) = -(3 : Int) := rfl
    have hm1 : (-1 : Int) = -(1 : Int) := rfl
    rw [hm5, hm3, hm1]
    simp only [Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  have hpairR :
      (d - z * -5) * ((d - z * -3) * ((d - z * -1) * ((d - z * 1) * ((d - z * 3) * ((d - z * 5) * 1)))))
      = ((d + z * (-5)) * (d + z * 5))
        * (((d + z * (-3)) * (d + z * 3)) * ((d + z * (-1)) * (d + z * 1))) := by
    have s5p : d - z * (-5 : Int) = d + z * 5 := by omega
    have s3p : d - z * (-3 : Int) = d + z * 3 := by omega
    have s1p : d - z * (-1 : Int) = d + z * 1 := by omega
    have s1m : d - z * (1 : Int) = d + z * (-1) := by omega
    have s3m : d - z * (3 : Int) = d + z * (-3) := by omega
    have s5m : d - z * (5 : Int) = d + z * (-5) := by omega
    rw [s5p, s3p, s1p, s1m, s3m, s5m]
    simp only [Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  constructor
  · rw [hpairL, hpairR]
  · rw [hpairL, pair_diff_sq d z 5, pair_diff_sq d z 3, pair_diff_sq d z 1]
    change (d * d - 25 * (z * z)) * ((d * d - 9 * (z * z)) * (d * d - 1 * (z * z))) = _
    rw [Int.one_mul, cubic_factor_expand (d * d) (z * z)]
    simp only [Int.mul_assoc]

#print axioms tr2_kron
#print axioms tr2_kron_flip
#print axioms kron_mul
#print axioms tr2Minus_current_linear
#print axioms tr2Minus_current_sq
#print axioms tr2Minus_current_cube
#print axioms wedgeList_five_length
#print axioms qMat_inner
#print axioms qMat_span
#print axioms current_intertwines_dwedge
#print axioms dwedge_commutator
#print axioms trWedge_dwedge_linear
#print axioms trWedge_dwedge_sq
#print axioms trWedge_dwedge_cube
#print axioms antiFund_traces
#print axioms su5_three_gen_anomaly_traces
#print axioms su5_three_gen_polarized_cubic_zero
#print axioms su5_three_gen_dynkin_and_beta
#print axioms mat2_commutator_traceless
#print axioms adMat3_represents_commutator
#print axioms adMat3_lie_hom
#print axioms su2_ad_killing_trace
#print axioms su2_ad_cubic_zero
#print axioms su2_ad_polarized_cubic_zero
#print axioms su2_majorana_vs_dirac_beta
#print axioms qcdRay6_nodup_and_len
#print axioms qcdRay6_moment_identities
#print axioms qcdRay6_even_polynomial

end NovemberAnomalyBridge

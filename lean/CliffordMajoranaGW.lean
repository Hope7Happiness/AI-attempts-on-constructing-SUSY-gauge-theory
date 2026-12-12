import Lean

/-!
# 4x4 Euclidean Clifford, Majorana Reflection, Wilson Projectors, and Ginsparg-Wilson Z_4 Algebra

Kernel-checked spinor and matrix-algebraic foundations over exact Gaussian integers
`Z[i]` (`GaussInt`) for four-dimensional `N = 1` `SU(2)` Wilson-Majorana and
Ginsparg-Wilson lattice fermions
(`n1/research/openai_november_reproduction_20261201/finite_interfaces/original_graded_clover_reflection.md` lines 37-42,
`n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_original_graded_clover_reflection.py` lines 9-19):

1. Explicit `4 x 4` Hermitian Euclidean gamma matrices `gamma_0, gamma_1, gamma_2, gamma_3`
   and chirality `gamma_5 = gamma_0 * gamma_1 * gamma_2 * gamma_3` (`= -(sigma_2 tensor I_2)`):
   - `gamma_mu^* = gamma_mu`, `{gamma_mu, gamma_nu} = 2 * delta_{mu,nu} * I_4`;
   - `gamma_5^* = gamma_5`, `gamma_5^2 = I_4`, `tr(gamma_5) = 0`, `{gamma_5, gamma_mu} = 0`.
2. Explicit skew-symmetric orthogonal Majorana charge conjugation `cMat = i * gamma_2`
   (together with `cUnit = gamma_2` and `cPlus = cMat * gamma_5`):
   - `C^T = -C`, `C^* = -C`, `C^2 = -I_4`, `C^T * C = I_4`, `C^* * C = I_4`;
   - `C * gamma_mu * C^{-1} = -gamma_mu^T` (with `C^{-1} = -C`),
     `(C * gamma_5)^T = -C * gamma_5`, `(C * gamma_mu)^T = +C * gamma_mu`, and
     `(C * gamma_mu * gamma_nu)^T = +C * gamma_mu * gamma_nu` (`mu != nu`), while
     `cPlus = C * gamma_5` satisfies `cPlus^T = -cPlus`, `cPlus * gamma_mu * cPlus^{-1} = +gamma_mu^T`,
     and `(cPlus * gamma_mu)^T = -cPlus * gamma_mu`;
   - Full spacetime-color-spinor Majorana skew-symmetry theorem proving that
     `(symmetric spin) tensor (antisymmetric hopping/so(3) clover)` and
     `(skew-symmetric spin) tensor (symmetric Wilson mass/Laplacian)` both produce
     strictly skew-symmetric Majorana bilinear operators `K^T = -K`.
3. Fundamental Majorana reflection matrix `R_0 = -C * gamma_0`
   (`original_graded_clover_reflection.md` Eqs. on lines 37-42):
   - `R_0^2 = I_4`, `R_0^T = R_0`, `R_0^* = R_0`;
   - `s_mu * bar(gamma_mu) * R_0 = R_0 * gamma_mu` with `s_0 = -1, s_1 = s_2 = s_3 = +1`;
   - All 12 ordered (6 unordered) clover-blade reflection identities
     `s_mu * s_nu * bar(gamma_mu * gamma_nu) * R_0 = R_0 * (gamma_mu * gamma_nu)` (`mu != nu`)
     and the bare temporal-current sign `bar(gamma_0) * R_0 = -(R_0 * gamma_0)`
     (verified for both `R_0 = -cMat * gamma_0` and `R_0_unit = -gamma_2 * gamma_0`).
4. Opposing Wilson spin projectors `(I_4 - gamma_mu)(I_4 + gamma_mu) = 0`,
   `(I_4 + gamma_mu)(I_4 - gamma_mu) = 0`, and `(I_4 +- gamma_mu)^2 = 2 * (I_4 +- gamma_mu)`.
5. General `4 x 4` Ginsparg-Wilson & discrete `Z_4` chiral algebra:
   - Exact equivalence `(I_4 - a * D)^* (I_4 - a * D) = I_4 <-> D + D^* = a * D^* * D` (`a != 0`);
   - Equivalence with `gamma_5 * D + D * gamma_5 = a * D * gamma_5 * D` under `gamma_5`-Hermiticity;
   - Luscher modified chirality involution `hat_gamma_5^2 = I_4` for `hat_gamma_5 = gamma_5 (I_4 - a * D)`;
   - Discrete `Z_4` chiral generator `J = i * gamma_5` (`J^2 = -I_4`, `J^4 = I_4`,
     `J^T * C * J = -C`, `J^T * (C * gamma_5) * J = -(C * gamma_5)`,
     `J^T * (C * gamma_mu) * J = +(C * gamma_mu)`):
     exact negation of the Majorana mass form `x^T (J^T C J) y = -(x^T C y)` for all spinors
     `x, y`, vanishing of any `Z_4`-invariant Majorana mass `m = 0`, asymmetric split-bilinear /
     Weyl-projected Luscher `Z_4` intertwining `J^T * (C * D) * hat_J = C * D`, and exact
     symmetry `M^T = +M` of `M = (C * D) * gamma_5 * (2 * I_4 - a * D)` (so the unsplit
     Grassmann Majorana variation `lambda^T M lambda` under `delta lambda = gamma_5 (2 I_4 - a D) lambda`
     vanishes identically) when `(C * D)^T = -(C * D)` and `D` satisfies the chiral GW relation.
-/

namespace CliffordMajoranaGW

macro "int_ring" : tactic =>
  `(tactic| (
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.mul_neg, Int.neg_mul,
      Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one, Int.zero_mul, Int.mul_zero,
      Int.add_zero, Int.zero_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    try simp only [← Int.mul_assoc]
    try omega))

/-! ## Section 1: Exact Gaussian Integers `Z[i]` and `4 x 4` Spinor Matrices -/

structure GaussInt where
  re : Int
  im : Int
  deriving DecidableEq, Repr

def zeroG : GaussInt := ⟨0, 0⟩
def oneG  : GaussInt := ⟨1, 0⟩
def iUnit : GaussInt := ⟨0, 1⟩

def addG (z w : GaussInt) : GaussInt :=
  ⟨z.re + w.re, z.im + w.im⟩

def subG (z w : GaussInt) : GaussInt :=
  ⟨z.re - w.re, z.im - w.im⟩

def negG (z : GaussInt) : GaussInt :=
  ⟨-z.re, -z.im⟩

def conjG (z : GaussInt) : GaussInt :=
  ⟨z.re, -z.im⟩

def mulG (z w : GaussInt) : GaussInt :=
  ⟨z.re * w.re - z.im * w.im, z.re * w.im + z.im * w.re⟩

def smulIntG (c : Int) (z : GaussInt) : GaussInt :=
  ⟨c * z.re, c * z.im⟩

private theorem mulG_comm (z w : GaussInt) : mulG z w = mulG w z := by
  cases z; cases w; dsimp only [mulG]; rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mulG_assoc (u v w : GaussInt) :
    mulG (mulG u v) w = mulG u (mulG v w) := by
  cases u; cases v; cases w; dsimp only [mulG]; rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mulG_add (u v w : GaussInt) :
    mulG u (addG v w) = addG (mulG u v) (mulG u w) := by
  cases u; cases v; cases w; dsimp only [mulG, addG]; rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem add_mulG (u v w : GaussInt) :
    mulG (addG u v) w = addG (mulG u w) (mulG v w) := by
  cases u; cases v; cases w; dsimp only [mulG, addG]; rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem conjG_mul (z w : GaussInt) :
    conjG (mulG z w) = mulG (conjG z) (conjG w) := by
  cases z; cases w; dsimp only [conjG, mulG]; rw [GaussInt.mk.injEq]; and_intros <;> int_ring

abbrev Spinor4 := Fin 4 → GaussInt
abbrev Mat4 := Fin 4 → Fin 4 → GaussInt

def i0 : Fin 4 := ⟨0, by decide⟩
def i1 : Fin 4 := ⟨1, by decide⟩
def i2 : Fin 4 := ⟨2, by decide⟩
def i3 : Fin 4 := ⟨3, by decide⟩

def sum4G (f : Fin 4 → GaussInt) : GaussInt :=
  addG (addG (f i0) (f i1)) (addG (f i2) (f i3))

def zero4 : Mat4 := fun _ _ => zeroG

def id4 : Mat4 :=
  fun i j => if i = j then oneG else zeroG

def add4 (A B : Mat4) : Mat4 :=
  fun i j => addG (A i j) (B i j)

def sub4 (A B : Mat4) : Mat4 :=
  fun i j => subG (A i j) (B i j)

def neg4 (A : Mat4) : Mat4 :=
  fun i j => negG (A i j)

def smul4 (c : GaussInt) (A : Mat4) : Mat4 :=
  fun i j => mulG c (A i j)

def smulInt4 (c : Int) (A : Mat4) : Mat4 :=
  fun i j => smulIntG c (A i j)

def transpose4 (A : Mat4) : Mat4 :=
  fun i j => A j i

def conjMat4 (A : Mat4) : Mat4 :=
  fun i j => conjG (A i j)

def adj4 (A : Mat4) : Mat4 :=
  fun i j => conjG (A j i)

def mul4 (A B : Mat4) : Mat4 :=
  fun i j => sum4G fun k => mulG (A i k) (B k j)

def tr4 (A : Mat4) : GaussInt :=
  sum4G fun i => A i i

def anticomm4 (A B : Mat4) : Mat4 :=
  add4 (mul4 A B) (mul4 B A)

def apply4 (M : Mat4) (x : Spinor4) : Spinor4 :=
  fun i => sum4G fun j => mulG (M i j) (x j)

def bilinear4 (x : Spinor4) (M : Mat4) (y : Spinor4) : GaussInt :=
  sum4G fun i => mulG (x i) (apply4 M y i)

private theorem mat4_ext {A B : Mat4} (h : ∀ i j : Fin 4, A i j = B i j) : A = B := by
  funext i j; exact h i j

private theorem fin4_cases (P : Fin 4 → Prop)
    (h0 : P i0) (h1 : P i1) (h2 : P i2) (h3 : P i3) (k : Fin 4) : P k := by
  rcases k with ⟨kval, hk⟩
  match kval with
  | 0 => exact h0
  | 1 => exact h1
  | 2 => exact h2
  | 3 => exact h3
  | k' + 4 => omega

private theorem mul4_assoc (A B C : Mat4) :
    mul4 (mul4 A B) C = mul4 A (mul4 B C) := by
  funext i j
  dsimp only [mul4, sum4G, addG, mulG]
  rw [GaussInt.mk.injEq]
  and_intros <;> int_ring

private theorem id4_eval :
    id4 i0 i0 = oneG ∧ id4 i1 i0 = zeroG ∧ id4 i2 i0 = zeroG ∧ id4 i3 i0 = zeroG
    ∧ id4 i0 i1 = zeroG ∧ id4 i1 i1 = oneG ∧ id4 i2 i1 = zeroG ∧ id4 i3 i1 = zeroG
    ∧ id4 i0 i2 = zeroG ∧ id4 i1 i2 = zeroG ∧ id4 i2 i2 = oneG ∧ id4 i3 i2 = zeroG
    ∧ id4 i0 i3 = zeroG ∧ id4 i1 i3 = zeroG ∧ id4 i2 i3 = zeroG ∧ id4 i3 i3 = oneG := by
  decide

private theorem mul4_id_right (A : Mat4) : mul4 A id4 = A := by
  obtain ⟨e00, e10, e20, e30, e01, e11, e21, e31, e02, e12, e22, e32, e03, e13, e23, e33⟩ := id4_eval
  funext i j
  refine fin4_cases (fun j' => mul4 A id4 i j' = A i j') ?_ ?_ ?_ ?_ j <;>
  · dsimp only [mul4, sum4G]
    simp only [e00, e10, e20, e30, e01, e11, e21, e31, e02, e12, e22, e32, e03, e13, e23, e33,
               oneG, zeroG, mulG, addG]
    rw [GaussInt.mk.injEq]
    and_intros <;> int_ring

private theorem mul4_id_left (A : Mat4) : mul4 id4 A = A := by
  obtain ⟨e00, e10, e20, e30, e01, e11, e21, e31, e02, e12, e22, e32, e03, e13, e23, e33⟩ := id4_eval
  funext i j
  refine fin4_cases (fun i' => mul4 id4 A i' j = A i' j) ?_ ?_ ?_ ?_ i <;>
  · dsimp only [mul4, sum4G]
    simp only [e00, e10, e20, e30, e01, e11, e21, e31, e02, e12, e22, e32, e03, e13, e23, e33,
               oneG, zeroG, mulG, addG]
    rw [GaussInt.mk.injEq]
    and_intros <;> int_ring

private theorem mul4_sub_left (A B C : Mat4) :
    mul4 (sub4 A B) C = sub4 (mul4 A C) (mul4 B C) := by
  funext i j
  dsimp only [mul4, sub4, sum4G, addG, subG, mulG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mul4_sub_right (A B C : Mat4) :
    mul4 A (sub4 B C) = sub4 (mul4 A B) (mul4 A C) := by
  funext i j
  dsimp only [mul4, sub4, sum4G, addG, subG, mulG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mul4_add_left (A B C : Mat4) :
    mul4 (add4 A B) C = add4 (mul4 A C) (mul4 B C) := by
  funext i j
  dsimp only [mul4, add4, sum4G, addG, mulG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mul4_add_right (A B C : Mat4) :
    mul4 A (add4 B C) = add4 (mul4 A B) (mul4 A C) := by
  funext i j
  dsimp only [mul4, add4, sum4G, addG, mulG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mul4_smulInt_left (c : Int) (A B : Mat4) :
    mul4 (smulInt4 c A) B = smulInt4 c (mul4 A B) := by
  funext i j
  dsimp only [mul4, smulInt4, smulIntG, sum4G, addG, mulG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mul4_smulInt_right (c : Int) (A B : Mat4) :
    mul4 A (smulInt4 c B) = smulInt4 c (mul4 A B) := by
  funext i j
  dsimp only [mul4, smulInt4, smulIntG, sum4G, addG, mulG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mul4_smul_left (c : GaussInt) (A B : Mat4) :
    mul4 (smul4 c A) B = smul4 c (mul4 A B) := by
  funext i j
  dsimp only [mul4, smul4, sum4G, addG, mulG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mul4_smul_right (c : GaussInt) (A B : Mat4) :
    mul4 A (smul4 c B) = smul4 c (mul4 A B) := by
  funext i j
  dsimp only [mul4, smul4, sum4G, addG, mulG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem adj4_sub (A B : Mat4) :
    adj4 (sub4 A B) = sub4 (adj4 A) (adj4 B) := by
  funext i j
  dsimp only [adj4, sub4, conjG, subG]
  rw [GaussInt.mk.injEq]; and_intros <;> omega

private theorem adj4_smulInt (c : Int) (A : Mat4) :
    adj4 (smulInt4 c A) = smulInt4 c (adj4 A) := by
  funext i j
  dsimp only [adj4, smulInt4, conjG, smulIntG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem adj4_id : adj4 id4 = id4 := by
  apply mat4_ext; decide

/-! ## Section 2: Explicit `4 x 4` Euclidean Gamma Matrices and Chirality `gamma_5` -/

/-- Explicit `4 x 4` Euclidean Hermitian gamma matrices matching
    `verify_original_graded_clover_reflection.py:9-10`:
    `gamma_0 = sigma_3 tensor I_2`, `gamma_k = sigma_1 tensor sigma_k` (`k = 1, 2, 3`). -/
def gamma : Fin 4 → Mat4
  | ⟨0, _⟩ => fun i j =>
      match i.val, j.val with
      | 0, 0 => ⟨1, 0⟩ | 1, 1 => ⟨1, 0⟩ | 2, 2 => ⟨-1, 0⟩ | 3, 3 => ⟨-1, 0⟩
      | _, _ => zeroG
  | ⟨1, _⟩ => fun i j =>
      match i.val, j.val with
      | 0, 3 => ⟨1, 0⟩ | 1, 2 => ⟨1, 0⟩ | 2, 1 => ⟨1, 0⟩ | 3, 0 => ⟨1, 0⟩
      | _, _ => zeroG
  | ⟨2, _⟩ => fun i j =>
      match i.val, j.val with
      | 0, 3 => ⟨0, -1⟩ | 1, 2 => ⟨0, 1⟩ | 2, 1 => ⟨0, -1⟩ | 3, 0 => ⟨0, 1⟩
      | _, _ => zeroG
  | ⟨3, _⟩ => fun i j =>
      match i.val, j.val with
      | 0, 2 => ⟨1, 0⟩ | 1, 3 => ⟨-1, 0⟩ | 2, 0 => ⟨1, 0⟩ | 3, 1 => ⟨-1, 0⟩
      | _, _ => zeroG

/-- Euclidean chirality matrix `gamma_5 = gamma_0 * gamma_1 * gamma_2 * gamma_3`
    (`= -(sigma_2 tensor I_2)`, so `gamma5 i0 i2 = +i`). -/
def gamma5 : Mat4 :=
  mul4 (mul4 (gamma i0) (gamma i1)) (mul4 (gamma i2) (gamma i3))

/-- Every Euclidean `gamma_mu` is Hermitian (`gamma_mu^* = gamma_mu`) and traceless. -/
theorem gamma_hermitian_and_traceless :
    ∀ mu : Fin 4, adj4 (gamma mu) = gamma mu ∧ tr4 (gamma mu) = zeroG := by
  intro mu
  constructor
  · apply mat4_ext; revert mu; decide
  · revert mu; decide

/-- Euclidean Clifford anticommutation relations `{gamma_mu, gamma_nu} = 2 * delta_{mu,nu} * I_4`. -/
theorem clifford_anticommutator :
    ∀ mu nu : Fin 4,
      anticomm4 (gamma mu) (gamma nu) =
        if mu = nu then smulInt4 2 id4 else zero4 := by
  intro mu nu
  apply mat4_ext
  revert mu nu
  decide

/-- `gamma_5 = gamma_0 * gamma_1 * gamma_2 * gamma_3 = -(sigma_2 tensor I_2)` (`gamma5 i0 i2 = +i`)
    is Hermitian, traceless, involutive (`gamma_5^2 = I_4`), and anticommutes with every `gamma_mu`. -/
theorem gamma5_properties :
    adj4 gamma5 = gamma5
    ∧ tr4 gamma5 = zeroG
    ∧ mul4 gamma5 gamma5 = id4
    ∧ (∀ mu : Fin 4, anticomm4 gamma5 (gamma mu) = zero4)
    ∧ gamma5 i0 i2 = iUnit := by
  refine ⟨?_, by decide, ?_, ?_, by decide⟩
  · apply mat4_ext; decide
  · apply mat4_ext; decide
  · intro mu; apply mat4_ext; revert mu; decide

/-! ## Section 3: Charge Conjugation `C`, Majorana Transpose Rules, and Spacetime-Spinor Skewness -/

/-- Real skew-symmetric orthogonal charge conjugation `C = i * gamma_2`:
    entries in `{0, 1, -1}`, satisfying BOTH `C^2 = -I_4` AND `C^T * C = I_4`. -/
def cMat : Mat4 := smul4 iUnit (gamma i2)

/-- Unitary Hermitean-skew variant `cUnit = gamma_2` used directly in
    `verify_original_graded_clover_reflection.py:11` (`cUnit = -i * cMat`). -/
def cUnit : Mat4 := gamma i2

/-- Opposite-parity charge conjugation `cPlus = C * gamma_5` satisfying
    `cPlus * gamma_mu * cPlus^{-1} = +gamma_mu^T` and `(cPlus * gamma_mu)^T = -cPlus * gamma_mu`. -/
def cPlus : Mat4 := mul4 cMat gamma5

/-- `cMat` is skew-symmetric (`C^T = -C`), skew-Hermitian (`C^* = -C`), squares to `-I_4`
    (`C^{-1} = -C`), and is orthogonal/unitary (`C^T * C = I_4`, `C^* * C = I_4`). -/
theorem cMat_algebraic_properties :
    transpose4 cMat = neg4 cMat
    ∧ adj4 cMat = neg4 cMat
    ∧ mul4 cMat cMat = neg4 id4
    ∧ mul4 (transpose4 cMat) cMat = id4
    ∧ mul4 (adj4 cMat) cMat = id4 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> (apply mat4_ext; decide)

/-- Under `C = cMat` (`C^{-1} = -C`), `C * gamma_mu * C^{-1} = -gamma_mu^T`,
    scalar mass `C` and pseudoscalar mass `C * gamma_5` are spin-skew-symmetric,
    while `C * gamma_mu` and clover blades `C * gamma_mu * gamma_nu` (`mu != nu`)
    are spin-symmetric; conversely `cPlus = C * gamma_5` is spin-skew-symmetric
    with `cPlus * gamma_mu * cPlus^{-1} = +gamma_mu^T` and `(cPlus * gamma_mu)^T = -cPlus * gamma_mu`. -/
theorem charge_conjugation_transpose_identities :
    (∀ mu : Fin 4, mul4 cMat (mul4 (gamma mu) (neg4 cMat)) = neg4 (transpose4 (gamma mu)))
    ∧ transpose4 (mul4 cMat gamma5) = neg4 (mul4 cMat gamma5)
    ∧ (∀ mu : Fin 4, transpose4 (mul4 cMat (gamma mu)) = mul4 cMat (gamma mu))
    ∧ (∀ mu nu : Fin 4, mu ≠ nu →
        transpose4 (mul4 cMat (mul4 (gamma mu) (gamma nu)))
          = mul4 cMat (mul4 (gamma mu) (gamma nu)))
    ∧ transpose4 cPlus = neg4 cPlus
    ∧ mul4 cPlus cPlus = id4
    ∧ (∀ mu : Fin 4, mul4 cPlus (mul4 (gamma mu) cPlus) = transpose4 (gamma mu))
    ∧ (∀ mu : Fin 4, transpose4 (mul4 cPlus (gamma mu)) = neg4 (mul4 cPlus (gamma mu))) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro mu; apply mat4_ext; revert mu; decide
  · apply mat4_ext; decide
  · intro mu; apply mat4_ext; revert mu; decide
  · intro mu nu hne; apply mat4_ext; revert mu nu hne; decide
  · apply mat4_ext; decide
  · apply mat4_ext; decide
  · intro mu; apply mat4_ext; revert mu; decide
  · intro mu; apply mat4_ext; revert mu; decide

/-- Full spacetime-color-spinor Majorana operator skew-symmetry (`K^T = -K` for `K = C * D_W`):
    1. A spin-symmetric matrix `S_spin` (`(C * gamma_mu)^T = +(C * gamma_mu)` or clover
       `(C * gamma_mu * gamma_nu)^T = +(C * gamma_mu * gamma_nu)`) tensored with an
       antisymmetric spacetime-color kernel `A_{pq} = -A_{qp}` (covariant finite difference
       `nabla_mu` or real `so(3)` adjoint clover `F_{mu nu}`) is strictly skew-symmetric.
    2. A spin-skew-symmetric matrix `K_spin` (`C^T = -C` or `(C * gamma_5)^T = -(C * gamma_5)`)
       tensored with a symmetric spacetime-color kernel `W_{pq} = W_{qp}` (bare mass or
       Wilson Laplacian) is strictly skew-symmetric. -/
theorem majorana_tensor_block_skew {Idx : Type}
    (S_spin K_spin : Mat4) (A W : Idx → Idx → GaussInt)
    (hS : transpose4 S_spin = S_spin)
    (hK : transpose4 K_spin = neg4 K_spin)
    (hA : ∀ p q, A q p = negG (A p q))
    (hW : ∀ p q, W q p = W p q)
    (i j : Fin 4) (p q : Idx) :
    addG (mulG (S_spin j i) (A q p)) (mulG (K_spin j i) (W q p))
      = negG (addG (mulG (S_spin i j) (A p q)) (mulG (K_spin i j) (W p q))) := by
  have hs_ij : S_spin j i = S_spin i j := congrFun (congrFun hS i) j
  have hk_ij : K_spin j i = negG (K_spin i j) := congrFun (congrFun hK i) j
  rw [hs_ij, hk_ij, hA p q, hW p q]
  cases S_spin i j; cases K_spin i j; cases A p q; cases W p q
  dsimp only [addG, mulG, negG]
  rw [GaussInt.mk.injEq]
  and_intros <;> int_ring

/-! ## Section 4: Majorana Reflection `R_0 = -C * gamma_0` and Opposing Wilson Spin Projectors -/

/-- Fundamental Majorana time-reflection matrix `R_0 = -cMat * gamma_0` (real symmetric
    orthogonal involution) and `r0Unit = -cUnit * gamma_0` (`verify_original_graded_clover_reflection.py:11`). -/
def r0Mat : Mat4 := neg4 (mul4 cMat (gamma i0))
def r0Unit : Mat4 := neg4 (mul4 cUnit (gamma i0))

/-- Euclidean time-reflection sign `s_0 = -1`, `s_1 = s_2 = s_3 = +1`
    (`original_graded_clover_reflection.md:37-40`, `verify_original_graded_clover_reflection.py:12`). -/
def reflSign : Fin 4 → Int
  | ⟨0, _⟩ => -1
  | _ => 1

/-- Exact gamma, 12 ordered (6 unordered) clover-blade, and bare temporal-`Gamma_0` reflection identities
    (`original_graded_clover_reflection.md` Eqs. on lines 37-42,
    `verify_original_graded_clover_reflection.py:13-18`), verified for both `r0Mat` and `r0Unit`. -/
theorem majorana_reflection_identities :
    mul4 r0Mat r0Mat = id4
    ∧ transpose4 r0Mat = r0Mat
    ∧ adj4 r0Mat = r0Mat
    ∧ (∀ mu : Fin 4,
        smulInt4 (reflSign mu) (mul4 (conjMat4 (gamma mu)) r0Mat) = mul4 r0Mat (gamma mu))
    ∧ (∀ mu nu : Fin 4, mu ≠ nu →
        smulInt4 (reflSign mu * reflSign nu)
          (mul4 (conjMat4 (mul4 (gamma mu) (gamma nu))) r0Mat)
        = mul4 r0Mat (mul4 (gamma mu) (gamma nu)))
    ∧ mul4 (conjMat4 (gamma i0)) r0Mat = neg4 (mul4 r0Mat (gamma i0))
    ∧ (∀ mu : Fin 4,
        smulInt4 (reflSign mu) (mul4 (conjMat4 (gamma mu)) r0Unit) = mul4 r0Unit (gamma mu))
    ∧ (∀ mu nu : Fin 4, mu ≠ nu →
        smulInt4 (reflSign mu * reflSign nu)
          (mul4 (conjMat4 (mul4 (gamma mu) (gamma nu))) r0Unit)
        = mul4 r0Unit (mul4 (gamma mu) (gamma nu)))
    ∧ mul4 (conjMat4 (gamma i0)) r0Unit = neg4 (mul4 r0Unit (gamma i0)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · apply mat4_ext; decide
  · apply mat4_ext; decide
  · apply mat4_ext; decide
  · intro mu; apply mat4_ext; revert mu; decide
  · intro mu nu hne; apply mat4_ext; revert mu nu hne; decide
  · apply mat4_ext; decide
  · intro mu; apply mat4_ext; revert mu; decide
  · intro mu nu hne; apply mat4_ext; revert mu nu hne; decide
  · apply mat4_ext; decide

/-- Opposing Wilson forward/backward spin projectors (`r = 1`):
    `(I_4 - gamma_mu)(I_4 + gamma_mu) = 0`, `(I_4 + gamma_mu)(I_4 - gamma_mu) = 0`,
    and `(I_4 +- gamma_mu)^2 = 2 * (I_4 +- gamma_mu)` for every axis `mu : Fin 4`. -/
theorem wilson_opposing_spin_projectors :
    ∀ mu : Fin 4,
      let pMinus := sub4 id4 (gamma mu)
      let pPlus  := add4 id4 (gamma mu)
      mul4 pMinus pPlus = zero4
      ∧ mul4 pPlus pMinus = zero4
      ∧ mul4 pMinus pMinus = smulInt4 2 pMinus
      ∧ mul4 pPlus pPlus = smulInt4 2 pPlus
      ∧ add4 pMinus pPlus = smulInt4 2 id4 := by
  intro mu
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> (apply mat4_ext; revert mu; decide)

/-! ## Section 5: General `4 x 4` Ginsparg-Wilson Relation, Luscher `hat_gamma_5`,
    and Discrete `Z_4` Chiral Majorana Mass Forbidding -/

/-- Exact polynomial factorization of overlap unitarity: for ANY `D : Mat4` and `a : Int`,
    `(I_4 - a * D)^* (I_4 - a * D) - I_4 = -a * (D + D^* - a * D^* * D)`. -/
theorem gw_overlap_defect_identity (a : Int) (D : Mat4) :
    sub4 (mul4 (adj4 (sub4 id4 (smulInt4 a D))) (sub4 id4 (smulInt4 a D))) id4
      = smulInt4 (-a) (sub4 (add4 D (adj4 D)) (smulInt4 a (mul4 (adj4 D) D))) := by
  simp only [adj4_sub, adj4_id, adj4_smulInt, mul4_sub_left, mul4_sub_right,
             mul4_id_left, mul4_id_right, mul4_smulInt_left, mul4_smulInt_right]
  funext i j
  dsimp only [sub4, add4, smulInt4, subG, addG, smulIntG]
  rw [GaussInt.mk.injEq]
  and_intros <;> int_ring

/-- For any nonzero lattice spacing scalar `a != 0` and ANY `D : Mat4`, overlap unitarity
    `(I_4 - a * D)^* (I_4 - a * D) = I_4` holds if and only if `D + D^* = a * D^* * D`. -/
theorem gw_overlap_unitary_iff (a : Int) (ha : a ≠ 0) (D : Mat4) :
    mul4 (adj4 (sub4 id4 (smulInt4 a D))) (sub4 id4 (smulInt4 a D)) = id4
      ↔ add4 D (adj4 D) = smulInt4 a (mul4 (adj4 D) D) := by
  have hdef := gw_overlap_defect_identity a D
  constructor
  · intro hU
    rw [hU] at hdef
    funext i j
    have hij := congrFun (congrFun hdef i) j
    dsimp only [sub4, add4, smulInt4, subG, addG, smulIntG] at hij ⊢
    have hre := congrArg GaussInt.re hij
    have him := congrArg GaussInt.im hij
    dsimp only at hre him
    have hre0 : (-a) * ((D i j).re + (adj4 D i j).re - a * (mul4 (adj4 D) D i j).re) = 0 := by
      omega
    have him0 : (-a) * ((D i j).im + (adj4 D i j).im - a * (mul4 (adj4 D) D i j).im) = 0 := by
      omega
    have hna : -a ≠ 0 := by omega
    rcases Int.mul_eq_zero.mp hre0 with hc | hr
    · exact False.elim (hna hc)
    · rcases Int.mul_eq_zero.mp him0 with hc | hi
      · exact False.elim (hna hc)
      · rw [GaussInt.mk.injEq]; omega
  · intro hGW
    funext i j
    have hij := congrFun (congrFun hdef i) j
    rw [hGW] at hij
    dsimp only [sub4, smulInt4, subG, smulIntG] at hij
    have hre := congrArg GaussInt.re hij
    have him := congrArg GaussInt.im hij
    dsimp only at hre him
    rw [GaussInt.mk.injEq]
    omega

/-- Under `gamma_5`-Hermiticity `gamma_5 * D * gamma_5 = D^*`, `D + D^* = a * D^* * D` is
    equivalent to the chiral Ginsparg-Wilson anticommutator
    `gamma_5 * D + D * gamma_5 = a * D * gamma_5 * D`. -/
theorem gw_chiral_anticommutator_iff (a : Int) (D : Mat4)
    (hHerm5 : mul4 gamma5 (mul4 D gamma5) = adj4 D) :
    add4 D (adj4 D) = smulInt4 a (mul4 (adj4 D) D)
      ↔ add4 (mul4 gamma5 D) (mul4 D gamma5) = smulInt4 a (mul4 D (mul4 gamma5 D)) := by
  have hg5sq : mul4 gamma5 gamma5 = id4 := gamma5_properties.2.2.1
  have hDg5 : mul4 (adj4 D) gamma5 = mul4 gamma5 D := by
    rw [← hHerm5, mul4_assoc, mul4_assoc, hg5sq, mul4_id_right]
  have hg5D : mul4 gamma5 (adj4 D) = mul4 D gamma5 := by
    rw [← hHerm5, ← mul4_assoc, hg5sq, mul4_id_left]
  constructor
  · intro h
    have hm := congrArg (fun M => mul4 gamma5 M) h
    dsimp only at hm
    rw [mul4_add_right, hg5D, mul4_smulInt_right, ← mul4_assoc, hg5D, mul4_assoc] at hm
    exact hm
  · intro h
    have hR : mul4 (mul4 gamma5 D) (mul4 gamma5 D) = mul4 (adj4 D) D := by
      rw [mul4_assoc, ← mul4_assoc D gamma5 D, ← mul4_assoc gamma5 (mul4 D gamma5) D, hHerm5]
    have hm2 := congrArg (fun M => mul4 gamma5 M) h
    dsimp only at hm2
    rw [mul4_add_right, ← mul4_assoc gamma5 gamma5 D, hg5sq, mul4_id_left,
        hHerm5, mul4_smulInt_right, ← mul4_assoc, hR] at hm2
    exact hm2

/-- Luscher's lattice chirality operator `hat_gamma_5 = gamma_5 * (I_4 - a * D)`. -/
def hatGamma5 (a : Int) (D : Mat4) : Mat4 :=
  mul4 gamma5 (sub4 id4 (smulInt4 a D))

/-- For ANY `gamma_5`-Hermitian `D : Mat4`, `hat_gamma_5^2 = (I_4 - a * D)^* (I_4 - a * D)`,
    and therefore `hat_gamma_5^2 = I_4` whenever `D + D^* = a * D^* * D`. -/
theorem luscher_hat_gamma5_sq (a : Int) (D : Mat4)
    (hHerm5 : mul4 gamma5 (mul4 D gamma5) = adj4 D) :
    mul4 (hatGamma5 a D) (hatGamma5 a D)
      = mul4 (adj4 (sub4 id4 (smulInt4 a D))) (sub4 id4 (smulInt4 a D))
    ∧ (add4 D (adj4 D) = smulInt4 a (mul4 (adj4 D) D) →
        mul4 (hatGamma5 a D) (hatGamma5 a D) = id4) := by
  have hg5sq : mul4 gamma5 gamma5 = id4 := gamma5_properties.2.2.1
  have hmid : mul4 gamma5 (mul4 (sub4 id4 (smulInt4 a D)) gamma5)
            = adj4 (sub4 id4 (smulInt4 a D)) := by
    rw [mul4_sub_left, mul4_id_left, mul4_sub_right, hg5sq,
        mul4_smulInt_left, mul4_smulInt_right, hHerm5,
        adj4_sub, adj4_id, adj4_smulInt]
  have hsq :
      mul4 (hatGamma5 a D) (hatGamma5 a D)
      = mul4 (adj4 (sub4 id4 (smulInt4 a D))) (sub4 id4 (smulInt4 a D)) := by
    unfold hatGamma5
    rw [← mul4_assoc, mul4_assoc gamma5 (sub4 id4 (smulInt4 a D)) gamma5, hmid]
  refine ⟨hsq, fun hGW => ?_⟩
  rw [hsq]
  have hdef := gw_overlap_defect_identity a D
  rw [hGW] at hdef
  funext i j
  have hij := congrFun (congrFun hdef i) j
  dsimp only [sub4, smulInt4, subG, smulIntG] at hij
  have hre := congrArg GaussInt.re hij
  have him := congrArg GaussInt.im hij
  dsimp only at hre him
  rw [GaussInt.mk.injEq]
  omega

/-- Discrete `Z_4` chiral R-symmetry generator `J = i * gamma_5` on 4-component Majorana spinors
    and its Luscher lattice counterpart `hat_J = i * hat_gamma_5`. -/
def jChiral : Mat4 := smul4 iUnit gamma5

def hatJChiral (a : Int) (D : Mat4) : Mat4 :=
  smul4 iUnit (hatGamma5 a D)

/-- Concrete `Z_4` generator properties: `J^2 = -I_4`, `J^4 = I_4`, `J` negates BOTH
    Majorana mass matrices (`J^T * C * J = -C` and `J^T * (C * gamma_5) * J = -(C * gamma_5)`),
    and `J` preserves every Majorana kinetic matrix (`J^T * (C * gamma_mu) * J = +(C * gamma_mu)`). -/
theorem jChiral_z4_matrix_identities :
    mul4 jChiral jChiral = neg4 id4
    ∧ mul4 (mul4 jChiral jChiral) (mul4 jChiral jChiral) = id4
    ∧ mul4 (transpose4 jChiral) (mul4 cMat jChiral) = neg4 cMat
    ∧ mul4 (transpose4 jChiral) (mul4 (mul4 cMat gamma5) jChiral) = neg4 (mul4 cMat gamma5)
    ∧ ∀ mu : Fin 4,
        mul4 (transpose4 jChiral) (mul4 (mul4 cMat (gamma mu)) jChiral)
          = mul4 cMat (gamma mu) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · apply mat4_ext; decide
  · apply mat4_ext; decide
  · apply mat4_ext; decide
  · apply mat4_ext; decide
  · intro mu; apply mat4_ext; revert mu; decide

private theorem apply4_mul (A B : Mat4) (y : Spinor4) :
    apply4 A (apply4 B y) = apply4 (mul4 A B) y := by
  funext i
  dsimp only [apply4, mul4, sum4G, addG, mulG]
  rw [GaussInt.mk.injEq]
  and_intros <;> int_ring

private theorem sum4G_apply_transpose (J : Mat4) (x z : Spinor4) :
    sum4G (fun i => mulG (apply4 J x i) (z i))
      = sum4G (fun k => mulG (x k) (apply4 (transpose4 J) z k)) := by
  dsimp only [apply4, transpose4, sum4G, addG, mulG]
  rw [GaussInt.mk.injEq]
  and_intros <;> int_ring

/-- Bilinear transformation law `(J x)^T M (J y) = x^T (J^T M J) y` for all `4 x 4` matrices
    `J, M` and all 4-component spinors `x, y`. -/
theorem bilinear4_transform (J M : Mat4) (x y : Spinor4) :
    bilinear4 (apply4 J x) M (apply4 J y)
      = bilinear4 x (mul4 (transpose4 J) (mul4 M J)) y := by
  unfold bilinear4
  rw [sum4G_apply_transpose, apply4_mul, apply4_mul, mul4_assoc]

/-- Abstract `Z_4` Majorana mass negation and forbidding theorem:
    1. Whenever `J^T * C * J = -C`, `(J x)^T C (J y) = -(x^T C y)` for ALL spinors `x, y`.
    2. For `C = cMat` and `J = jChiral`, any integer bare Majorana mass `m` whose bilinear
       form `m * (x^T C y)` is `Z_4`-invariant for all `x, y` satisfies `m = 0`. -/
theorem z4_forbids_majorana_mass :
    (∀ (J C : Mat4) (x y : Spinor4),
      mul4 (transpose4 J) (mul4 C J) = neg4 C →
      bilinear4 (apply4 J x) C (apply4 J y) = negG (bilinear4 x C y))
    ∧ (∀ m : Int,
        (∀ x y : Spinor4,
          bilinear4 (apply4 jChiral x) (smulInt4 m cMat) (apply4 jChiral y)
            = bilinear4 x (smulInt4 m cMat) y) →
        m = 0) := by
  constructor
  · intro J C x y hJC
    rw [bilinear4_transform, hJC]
    dsimp only [bilinear4, apply4, neg4, sum4G, addG, mulG, negG]
    rw [GaussInt.mk.injEq]
    and_intros <;> int_ring
  · intro m hinv
    let e0 : Spinor4 := fun k => if k = i0 then oneG else zeroG
    let e3 : Spinor4 := fun k => if k = i3 then oneG else zeroG
    have htest := hinv e0 e3
    have hvalL :
        bilinear4 (apply4 jChiral e0) (smulInt4 m cMat) (apply4 jChiral e3)
          = ⟨-m, 0⟩ := by
      dsimp only [bilinear4, apply4, jChiral, gamma5, gamma, cMat, smul4, smulInt4,
                  e0, e3, iUnit, oneG, zeroG, i0, i1, i2, i3, sum4G, mul4,
                  addG, mulG, smulIntG]
      simp only [↓reduceIte, Fin.mk.injEq, Nat.reduceEqDiff, imp_false]
      rw [GaussInt.mk.injEq]
      and_intros <;> omega
    have hvalR : bilinear4 e0 (smulInt4 m cMat) e3 = ⟨m, 0⟩ := by
      dsimp only [bilinear4, apply4, cMat, gamma, smul4, smulInt4,
                  e0, e3, iUnit, oneG, zeroG, i0, i1, i2, i3, sum4G,
                  addG, mulG, smulIntG]
      simp only [↓reduceIte, Fin.mk.injEq, Nat.reduceEqDiff, imp_false]
      rw [GaussInt.mk.injEq]
      and_intros <;> omega
    rw [hvalL, hvalR] at htest
    have hm := congrArg GaussInt.re htest
    dsimp only at hm
    omega

/-- Asymmetric `(J^T, hat_J)` split-bilinear / Weyl-projected Luscher `Z_4` intertwining
    identity: for ANY `D : Mat4` obeying `gamma_5 * D + D * gamma_5 = a * D * gamma_5 * D`,
    `jChiral^T * (cMat * D) * hatJChiral(a, D) = cMat * D`. -/
theorem luscher_z4_gw_kinetic_invariance (a : Int) (D : Mat4)
    (hGW : add4 (mul4 gamma5 D) (mul4 D gamma5) = smulInt4 a (mul4 D (mul4 gamma5 D))) :
    mul4 (transpose4 jChiral) (mul4 (mul4 cMat D) (hatJChiral a D))
      = mul4 cMat D := by
  have hg5sq : mul4 gamma5 gamma5 = id4 := gamma5_properties.2.2.1
  have hJT_C : mul4 (transpose4 jChiral) cMat = smul4 iUnit (mul4 cMat gamma5) := by
    apply mat4_ext; decide
  have hsmul_neg :
      ∀ M : Mat4, smul4 iUnit (smul4 iUnit M) = neg4 M := by
    intro M; funext p q
    dsimp only [smul4, iUnit, mulG, neg4, negG]
    rw [GaussInt.mk.injEq]; and_intros <;> int_ring
  unfold hatJChiral hatGamma5
  rw [mul4_smul_right, mul4_smul_right,
      ← mul4_assoc (transpose4 jChiral) (mul4 cMat D),
      ← mul4_assoc (transpose4 jChiral) cMat D,
      hJT_C, mul4_smul_left, mul4_smul_left, hsmul_neg]
  have hassoc :
      mul4 (mul4 (mul4 cMat gamma5) D) (mul4 gamma5 (sub4 id4 (smulInt4 a D)))
      = mul4 cMat (mul4 (mul4 gamma5 (mul4 D gamma5)) (sub4 id4 (smulInt4 a D))) := by
    simp only [mul4_assoc]
  rw [hassoc]
  -- Now show `(gamma_5 * D * gamma_5) * (I_4 - a * D) = -D` from `hGW`:
  have hleft := congrArg (fun M => mul4 gamma5 M) hGW
  dsimp only at hleft
  have hR2 : mul4 (mul4 gamma5 D) (mul4 gamma5 D) = mul4 (mul4 gamma5 (mul4 D gamma5)) D := by
    simp only [mul4_assoc]
  rw [mul4_add_right, ← mul4_assoc gamma5 gamma5 D, hg5sq, mul4_id_left,
      mul4_smulInt_right, ← mul4_assoc gamma5 D (mul4 gamma5 D), hR2] at hleft
  have hcore :
      mul4 (mul4 gamma5 (mul4 D gamma5)) (sub4 id4 (smulInt4 a D)) = neg4 D := by
    rw [mul4_sub_right, mul4_id_right, mul4_smulInt_right]
    funext p q
    have hpq := congrFun (congrFun hleft p) q
    dsimp only [add4, sub4, neg4, addG, subG, negG] at hpq ⊢
    have hre := congrArg GaussInt.re hpq
    have him := congrArg GaussInt.im hpq
    dsimp only at hre him
    rw [GaussInt.mk.injEq]
    omega
  rw [hcore]
  funext p q
  dsimp only [neg4, mul4, sum4G, addG, mulG, negG]
  rw [GaussInt.mk.injEq]
  and_intros <;> int_ring

private theorem transpose4_mul (A B : Mat4) :
    transpose4 (mul4 A B) = mul4 (transpose4 B) (transpose4 A) := by
  funext i j
  dsimp only [transpose4, mul4, sum4G, addG, mulG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mul4_neg_left (A B : Mat4) :
    mul4 (neg4 A) B = neg4 (mul4 A B) := by
  funext i j
  dsimp only [mul4, neg4, sum4G, addG, mulG, negG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem mul4_neg_right (A B : Mat4) :
    mul4 A (neg4 B) = neg4 (mul4 A B) := by
  funext i j
  dsimp only [mul4, neg4, sum4G, addG, mulG, negG]
  rw [GaussInt.mk.injEq]; and_intros <;> int_ring

private theorem neg4_neg (A : Mat4) :
    neg4 (neg4 A) = A := by
  funext i j
  dsimp only [neg4, negG]
  rw [GaussInt.mk.injEq]; and_intros <;> omega

/-- Exact single-Majorana Luscher chiral variation symmetry: for an unsplit Majorana
    Grassmann field `lambda` with skew-symmetric kinetic pairing `(C * D)^T = -(C * D)`
    and Ginsparg-Wilson operator `D` (`gamma_5 * D + D * gamma_5 = a * D * gamma_5 * D`),
    the Luscher variation `delta lambda = gamma_5 * (2 * I_4 - a * D) * lambda` produces
    `M := (C * D) * gamma_5 * (2 * I_4 - a * D)` satisfying `M^T = +M`, so the Grassmann
    bilinear variation `lambda^T M lambda` vanishes identically (`M - M^T = 2 C (D gamma_5 + gamma_5 D - a D gamma_5 D) = 0`). -/
theorem luscher_majorana_variation_symmetric (a : Int) (D : Mat4)
    (hSkew : transpose4 (mul4 cMat D) = neg4 (mul4 cMat D))
    (hGW : add4 (mul4 gamma5 D) (mul4 D gamma5) = smulInt4 a (mul4 D (mul4 gamma5 D))) :
    let M := mul4 (mul4 cMat D) (mul4 gamma5 (sub4 (smulInt4 2 id4) (smulInt4 a D)))
    transpose4 M = M := by
  intro M
  have hg5T : transpose4 gamma5 = neg4 gamma5 := by apply mat4_ext; decide
  have hcT : transpose4 cMat = neg4 cMat := cMat_algebraic_properties.1
  have hg5C : mul4 gamma5 cMat = neg4 (mul4 cMat gamma5) := by apply mat4_ext; decide
  have hDTC : mul4 (transpose4 D) cMat = mul4 cMat D := by
    have h1 : mul4 (transpose4 D) (transpose4 cMat) = neg4 (mul4 cMat D) := by
      rw [← transpose4_mul]; exact hSkew
    rw [hcT, mul4_neg_right] at h1
    have h2 : neg4 (neg4 (mul4 (transpose4 D) cMat)) = neg4 (neg4 (mul4 cMat D)) :=
      congrArg neg4 h1
    rwa [neg4_neg, neg4_neg] at h2
  have hT1 : transpose4 (mul4 (mul4 cMat D) gamma5) = neg4 (mul4 cMat (mul4 gamma5 D)) := by
    rw [transpose4_mul, hg5T, hSkew, mul4_neg_left, mul4_neg_right, neg4_neg,
        ← mul4_assoc, hg5C, mul4_neg_left, mul4_assoc]
  have hT2 :
      transpose4 (mul4 (mul4 cMat D) (mul4 gamma5 D))
        = neg4 (mul4 cMat (mul4 D (mul4 gamma5 D))) := by
    rw [transpose4_mul, transpose4_mul, hg5T, hSkew,
        mul4_neg_right (mul4 (transpose4 D) (neg4 gamma5)),
        mul4_neg_right (transpose4 D) gamma5,
        mul4_neg_left, neg4_neg,
        mul4_assoc (transpose4 D) gamma5 (mul4 cMat D),
        ← mul4_assoc gamma5 cMat D, hg5C, mul4_neg_left, mul4_neg_right,
        ← mul4_assoc (transpose4 D) (mul4 cMat gamma5) D,
        ← mul4_assoc (transpose4 D) cMat gamma5, hDTC]
    simp only [mul4_assoc]
  have hM_expand :
      M = sub4 (smulInt4 2 (mul4 cMat (mul4 D gamma5)))
               (smulInt4 a (mul4 cMat (mul4 D (mul4 gamma5 D)))) := by
    dsimp only [M]
    rw [mul4_sub_right, mul4_smulInt_right, mul4_id_right, mul4_smulInt_right,
        mul4_sub_right, mul4_smulInt_right, mul4_smulInt_right,
        mul4_assoc cMat D gamma5, mul4_assoc cMat D (mul4 gamma5 D)]
  have hMT_expand :
      transpose4 M
        = sub4 (smulInt4 2 (transpose4 (mul4 (mul4 cMat D) gamma5)))
               (smulInt4 a (transpose4 (mul4 (mul4 cMat D) (mul4 gamma5 D)))) := by
    dsimp only [M]
    rw [mul4_sub_right, mul4_smulInt_right, mul4_id_right, mul4_smulInt_right,
        mul4_sub_right, mul4_smulInt_right, mul4_smulInt_right]
    funext p q
    dsimp only [transpose4, sub4, smulInt4, subG, smulIntG]
  have hC_GW := congrArg (fun X => mul4 cMat X) hGW
  dsimp only at hC_GW
  rw [mul4_add_right, mul4_smulInt_right] at hC_GW
  rw [hMT_expand, hT1, hT2, hM_expand]
  funext p q
  have hpq := congrFun (congrFun hC_GW p) q
  dsimp only [smulInt4, add4, sub4, neg4, smulIntG, addG, subG, negG] at hpq ⊢
  have hre := congrArg GaussInt.re hpq
  have him := congrArg GaussInt.im hpq
  dsimp only at hre him
  simp only [Int.mul_neg] at hre him ⊢
  rw [GaussInt.mk.injEq]
  and_intros <;> omega

#print axioms gamma_hermitian_and_traceless
#print axioms clifford_anticommutator
#print axioms gamma5_properties
#print axioms cMat_algebraic_properties
#print axioms charge_conjugation_transpose_identities
#print axioms majorana_tensor_block_skew
#print axioms majorana_reflection_identities
#print axioms wilson_opposing_spin_projectors
#print axioms gw_overlap_defect_identity
#print axioms gw_overlap_unitary_iff
#print axioms gw_chiral_anticommutator_iff
#print axioms luscher_hat_gamma5_sq
#print axioms jChiral_z4_matrix_identities
#print axioms bilinear4_transform
#print axioms z4_forbids_majorana_mass
#print axioms luscher_z4_gw_kinetic_invariance
#print axioms luscher_majorana_variation_symmetric

end CliffordMajoranaGW

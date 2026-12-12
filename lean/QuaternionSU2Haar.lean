import Lean

/-!
# Integer Quaternions, SU(2) Adjoint SO(3) Action, Q_8 / 2T Haar Identities, and Boundary Wedge Cancellation

Kernel-checked algebraic and representation-theoretic foundations for the
compact SU(2) lattice gauge group, adjoint gluino color contractions, and
two-history boundary channel cancellations:
1. Quaternion multiplication, anti-homomorphic conjugation, and Euler's
   four-square norm multiplicativity `normSq (mul p q) = normSq p * normSq q`.
2. Adjoint `3 x 3` action `adApply q v` on pure imaginary quaternions
   `q * pureIm(v) * conj(q)`: trace identity `adTrace q = 4*q.w^2 - normSq q`,
   norm/inner-product preservation `dot3 (adApply q u) (adApply q v) = (normSq q)^2 * dot3 u v`,
   and group homomorphism `adApply (mul p q) v = adApply p (adApply q v)`.
3. Exact finite quaternion subgroups `Q_8` and binary tetrahedral `2T = Q_8 * C_3`:
   - First-moment color annihilation `sum_{g in Q_8} adApply g v = (0, 0, 0)` and
     open interior pairing annihilation `sum_{g in Q_8} <cL, Ad(g) cR> = 0`
     (`conditional_source_cancellation.md` at `426a847` Eq. (3));
   - Diagonal matrix projection over `Q_8` and full bilinear Schur isotropy over `2T`:
     `3 * sum_{g in 2T} <Ad(g) u, M (Ad(g) v)> = 384 * tr(M) * <u, v>`.
4. Two-history boundary pure-electric wedge cancellation (`boundary_channel_cancellation.md`
   at `644e39f6` Eqs. (3)-(5), (13)): substituting `tau1 = e2`, `tau2 = e1`,
   `s1 = b2 - e2`, `s2 = b1 - e1` into `s2 * tau1 - s1 * tau2` cancels the
   strictly positive `EE` self-wedge `e1 * e2` identically, leaving
   `2 * (bPlus * eMinus - bMinus * ePlus)`, with zero total antisymmetric sum
   across boundary layer pairs and exact helicity determinant pairing.
-/

namespace QuaternionSU2Haar

macro "int_ring" : tactic =>
  `(tactic| (
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.mul_neg, Int.neg_mul,
      Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one, Int.zero_mul, Int.mul_zero,
      Int.add_zero, Int.zero_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    try simp only [← Int.mul_assoc]
    try omega))

structure Quat where
  w : Int
  x : Int
  y : Int
  z : Int
  deriving DecidableEq, Repr

structure Vec3 where
  x : Int
  y : Int
  z : Int
  deriving DecidableEq, Repr

def conj (q : Quat) : Quat :=
  ⟨q.w, -q.x, -q.y, -q.z⟩

def normSq (q : Quat) : Int :=
  q.w * q.w + q.x * q.x + q.y * q.y + q.z * q.z

def mul (p q : Quat) : Quat :=
  ⟨ p.w * q.w - p.x * q.x - p.y * q.y - p.z * q.z,
    p.w * q.x + p.x * q.w + p.y * q.z - p.z * q.y,
    p.w * q.y - p.x * q.z + p.y * q.w + p.z * q.x,
    p.w * q.z + p.x * q.y - p.y * q.x + p.z * q.w ⟩

def pureIm (v : Vec3) : Quat :=
  ⟨0, v.x, v.y, v.z⟩

def imVec (q : Quat) : Vec3 :=
  ⟨q.x, q.y, q.z⟩

def dot3 (u v : Vec3) : Int :=
  u.x * v.x + u.y * v.y + u.z * v.z

def add3 (u v : Vec3) : Vec3 :=
  ⟨u.x + v.x, u.y + v.y, u.z + v.z⟩

def zero3 : Vec3 := ⟨0, 0, 0⟩

/-- Explicit `3 x 3` adjoint matrix action `imVec (q * pureIm(v) * conj(q))`. -/
def adApply (q : Quat) (v : Vec3) : Vec3 :=
  ⟨ (q.w * q.w + q.x * q.x - q.y * q.y - q.z * q.z) * v.x
      + 2 * (q.x * q.y - q.w * q.z) * v.y
      + 2 * (q.x * q.z + q.w * q.y) * v.z,
    2 * (q.x * q.y + q.w * q.z) * v.x
      + (q.w * q.w - q.x * q.x + q.y * q.y - q.z * q.z) * v.y
      + 2 * (q.y * q.z - q.w * q.x) * v.z,
    2 * (q.x * q.z - q.w * q.y) * v.x
      + 2 * (q.y * q.z + q.w * q.x) * v.y
      + (q.w * q.w - q.x * q.x - q.y * q.y + q.z * q.z) * v.z ⟩

def adTrace (q : Quat) : Int :=
  (q.w * q.w + q.x * q.x - q.y * q.y - q.z * q.z)
  + (q.w * q.w - q.x * q.x + q.y * q.y - q.z * q.z)
  + (q.w * q.w - q.x * q.x - q.y * q.y + q.z * q.z)

/-- Quaternion conjugation reverses multiplication order. -/
theorem conj_mul (p q : Quat) :
    conj (mul p q) = mul (conj q) (conj p) := by
  cases p; cases q
  dsimp only [conj, mul]
  rw [Quat.mk.injEq]
  and_intros <;> int_ring

/-- Euler's four-square identity: quaternion `normSq` is multiplicative. -/
theorem normSq_mul (p q : Quat) :
    normSq (mul p q) = normSq p * normSq q := by
  cases p; cases q
  simp only [normSq, mul]
  int_ring

/-- Conjugating a pure imaginary quaternion produces another pure imaginary quaternion
    whose vector part equals `adApply q v`. -/
theorem conj_action_eq_adApply (q : Quat) (v : Vec3) :
    mul (mul q (pureIm v)) (conj q) = pureIm (adApply q v) := by
  cases q; cases v
  have h2 : (2 : Int) = 1 + 1 := rfl
  dsimp only [mul, pureIm, conj, adApply]
  rw [Quat.mk.injEq, h2]
  and_intros <;> int_ring

/-- Adjoint character identity `tr Ad(q) = 4 * q.w^2 - normSq q`
    (on unit `S^3`, `tr Ad(h) = 4*(Re h)^2 - 1`). -/
theorem ad_trace_identity (q : Quat) :
    adTrace q = 4 * (q.w * q.w) - normSq q := by
  cases q
  have h4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
  simp only [adTrace, normSq]
  rw [h4]
  int_ring

/-- Adjoint action scales inner products by `(normSq q)^2` (orthogonal on `normSq q = 1`). -/
theorem ad_preserves_dot (q : Quat) (u v : Vec3) :
    dot3 (adApply q u) (adApply q v) = (normSq q * normSq q) * dot3 u v := by
  cases q; cases u; cases v
  have h2 : (2 : Int) = 1 + 1 := rfl
  simp only [dot3, adApply, normSq]
  rw [h2]
  int_ring

/-- Adjoint representation homomorphism `adApply (mul p q) v = adApply p (adApply q v)`. -/
theorem ad_mul_hom (p q : Quat) (v : Vec3) :
    adApply (mul p q) v = adApply p (adApply q v) := by
  cases p; cases q; cases v
  have h2 : (2 : Int) = 1 + 1 := rfl
  dsimp only [adApply, mul]
  rw [Vec3.mk.injEq, h2]
  and_intros <;> int_ring

/-- The 8-element unit quaternion group `Q_8 = {+-1, +-i, +-j, +-k}`. -/
def q8Group : List Quat :=
  [ ⟨1, 0, 0, 0⟩, ⟨-1, 0, 0, 0⟩,
    ⟨0, 1, 0, 0⟩, ⟨0, -1, 0, 0⟩,
    ⟨0, 0, 1, 0⟩, ⟨0, 0, -1, 0⟩,
    ⟨0, 0, 0, 1⟩, ⟨0, 0, 0, -1⟩ ]

theorem q8_unit_norm : ∀ g ∈ q8Group, normSq g = 1 := by
  decide

def sumVec3 (vs : List Vec3) : Vec3 :=
  vs.foldr add3 zero3

/-- Exact `Q_8` subgroup Haar cancellation: `sum_{g in Q_8} Ad(g) v = (0, 0, 0)`. -/
theorem q8_adjoint_sum_zero (v : Vec3) :
    sumVec3 (q8Group.map fun g => adApply g v) = zero3 := by
  cases v
  dsimp only [q8Group, List.map, sumVec3, List.foldr, add3, zero3, adApply]
  rw [Vec3.mk.injEq]
  and_intros <;> omega

/-- Open interior color-column pairing annihilation (`conditional_source_cancellation.md`
    at `426a847` Eq. (3)): `sum_{g in Q_8} <cL, Ad(g) cR> = 0` for all `cL, cR : Vec3`. -/
theorem q8_interior_pairing_zero (cL cR : Vec3) :
    (q8Group.map fun g => dot3 cL (adApply g cR)).sum = 0 := by
  cases cL; cases cR
  simp only [q8Group, List.map, List.sum_cons, List.sum_nil, dot3, adApply]
  int_ring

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

def matApply (M : Mat3) (v : Vec3) : Vec3 :=
  ⟨ M.m11 * v.x + M.m12 * v.y + M.m13 * v.z,
    M.m21 * v.x + M.m22 * v.y + M.m23 * v.z,
    M.m31 * v.x + M.m32 * v.y + M.m33 * v.z ⟩

def matTrace (M : Mat3) : Int :=
  M.m11 + M.m22 + M.m33

def hurwitz24 : List Quat :=
  [ ⟨2, 0, 0, 0⟩, ⟨-2, 0, 0, 0⟩, ⟨0, 2, 0, 0⟩, ⟨0, -2, 0, 0⟩,
    ⟨0, 0, 2, 0⟩, ⟨0, 0, -2, 0⟩, ⟨0, 0, 0, 2⟩, ⟨0, 0, 0, -2⟩,
    ⟨1, 1, 1, 1⟩, ⟨1, 1, -1, -1⟩, ⟨1, -1, 1, -1⟩, ⟨1, -1, -1, 1⟩,
    ⟨1, 1, 1, -1⟩, ⟨1, 1, -1, 1⟩, ⟨1, -1, 1, 1⟩, ⟨1, -1, -1, -1⟩,
    ⟨-1, -1, -1, -1⟩, ⟨-1, -1, 1, 1⟩, ⟨-1, 1, -1, 1⟩, ⟨-1, 1, 1, -1⟩,
    ⟨-1, -1, -1, 1⟩, ⟨-1, -1, 1, -1⟩, ⟨-1, 1, -1, -1⟩, ⟨-1, 1, 1, 1⟩ ]

theorem hurwitz24_normSq : ∀ g ∈ hurwitz24, normSq g = 4 := by
  decide

def basis3 : Fin 3 → Vec3
  | ⟨0, _⟩ => ⟨1, 0, 0⟩
  | ⟨1, _⟩ => ⟨0, 1, 0⟩
  | ⟨2, _⟩ => ⟨0, 0, 1⟩

def coord3 (v : Vec3) : Fin 3 → Int
  | ⟨0, _⟩ => v.x
  | ⟨1, _⟩ => v.y
  | ⟨2, _⟩ => v.z

/-- Componentwise tensor Schur isotropy over the 24-element binary tetrahedral group `2T`:
    `3 * sum_{g in 2T} (Ad(g) e_i)_a * (Ad(g) e_j)_b = 384 * delta_{ij} * delta_{ab}`
    (`384 / (3 * 24 * 16) = 1/3`). Kernel-checked over all `3^4 = 81` index quadruples. -/
theorem hurwitz24_schur_tensor :
    ∀ (i j a b : Fin 3),
      3 * (hurwitz24.map fun g =>
        coord3 (adApply g (basis3 i)) a * coord3 (adApply g (basis3 j)) b).sum
      = (if i = j ∧ a = b then 384 else 0) := by
  decide

/-- First stage of `Q_8 < 2T` Schur averaging: summing `<Ad(h) u, M (Ad(h) v)>` over the
    8-element normal subgroup `Q_8` kills all 6 off-diagonal entries of `M`. -/
theorem q8_diagonal_projection (M : Mat3) (u v : Vec3) :
    (q8Group.map fun h => dot3 (adApply h u) (matApply M (adApply h v))).sum
      = 8 * (M.m11 * (u.x * v.x) + M.m22 * (u.y * v.y) + M.m33 * (u.z * v.z)) := by
  cases M; cases u; cases v
  have h8 : (8 : Int) = 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 := rfl
  simp only [q8Group, List.map, List.sum_cons, List.sum_nil, dot3, matApply, adApply]
  rw [h8]
  int_ring

/-- The three cyclic coset representatives of `Q_8` in `2T` (scaled by `2`, `normSq = 4`),
    whose adjoint action cyclically permutes the three spatial color axes. -/
def cyclicCosets3 : List Quat :=
  [ ⟨2, 0, 0, 0⟩, ⟨1, 1, 1, 1⟩, ⟨1, -1, -1, -1⟩ ]

def generated2T : List Quat :=
  cyclicCosets3.flatMap fun c => q8Group.map fun h => mul h c

theorem generated2T_normSq : ∀ g ∈ generated2T, normSq g = 4 := by
  decide

theorem generated2T_nodup : generated2T.Nodup := by
  decide

theorem generated2T_subset_hurwitz24 : ∀ g ∈ generated2T, g ∈ hurwitz24 := by
  decide

theorem hurwitz24_subset_generated2T : ∀ g ∈ hurwitz24, g ∈ generated2T := by
  decide

private theorem sum_append_int (xs ys : List Int) :
    (xs ++ ys).sum = xs.sum + ys.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.cons_append, List.sum_cons, ih]; omega

/-- Full bilinear Schur isotropy over `2T = Q_8 * C_3`: for EVERY `3 x 3` matrix `M`
    and ALL vectors `u, v : Vec3`,
    `3 * sum_{g in generated2T} <Ad(g) u, M (Ad(g) v)> = 384 * tr(M) * <u, v>`. -/
theorem hurwitz24_schur_isotropy (M : Mat3) (u v : Vec3) :
    3 * (generated2T.map fun g => dot3 (adApply g u) (matApply M (adApply g v))).sum
      = 384 * matTrace M * dot3 u v := by
  unfold generated2T cyclicCosets3
  simp only [List.flatMap_cons, List.flatMap_nil, List.append_nil, List.map_append,
    sum_append_int, List.map_map]
  have hcoset (c : Quat) :
      (q8Group.map (fun h => dot3 (adApply (mul h c) u) (matApply M (adApply (mul h c) v)))).sum
      = 8 * (M.m11 * ((adApply c u).x * (adApply c v).x)
           + M.m22 * ((adApply c u).y * (adApply c v).y)
           + M.m33 * ((adApply c u).z * (adApply c v).z)) := by
    have hhom :
        (fun h => dot3 (adApply (mul h c) u) (matApply M (adApply (mul h c) v)))
        = (fun h => dot3 (adApply h (adApply c u)) (matApply M (adApply h (adApply c v)))) := by
      funext h
      rw [ad_mul_hom, ad_mul_hom]
    change (q8Group.map (fun h => dot3 (adApply (mul h c) u) (matApply M (adApply (mul h c) v)))).sum = _
    rw [hhom]
    exact q8_diagonal_projection M (adApply c u) (adApply c v)
  change 3 * ((q8Group.map (fun h => dot3 (adApply (mul h ⟨2,0,0,0⟩) u) (matApply M (adApply (mul h ⟨2,0,0,0⟩) v)))).sum
            + ((q8Group.map (fun h => dot3 (adApply (mul h ⟨1,1,1,1⟩) u) (matApply M (adApply (mul h ⟨1,1,1,1⟩) v)))).sum
             + (q8Group.map (fun h => dot3 (adApply (mul h ⟨1,-1,-1,-1⟩) u) (matApply M (adApply (mul h ⟨1,-1,-1,-1⟩) v)))).sum)) = _
  rw [hcoset ⟨2,0,0,0⟩, hcoset ⟨1,1,1,1⟩, hcoset ⟨1,-1,-1,-1⟩]
  have hc0 : ∀ w : Vec3, adApply ⟨2,0,0,0⟩ w = ⟨4 * w.x, 4 * w.y, 4 * w.z⟩ := by
    intro w; cases w; dsimp only [adApply]
    rw [Vec3.mk.injEq]
    and_intros <;> omega
  have hc1 : ∀ w : Vec3, adApply ⟨1,1,1,1⟩ w = ⟨4 * w.z, 4 * w.x, 4 * w.y⟩ := by
    intro w; cases w; dsimp only [adApply]
    rw [Vec3.mk.injEq]
    and_intros <;> omega
  have hc2 : ∀ w : Vec3, adApply ⟨1,-1,-1,-1⟩ w = ⟨4 * w.y, 4 * w.z, 4 * w.x⟩ := by
    intro w; cases w; dsimp only [adApply]
    rw [Vec3.mk.injEq]
    and_intros <;> omega
  rw [hc0 u, hc0 v, hc1 u, hc1 v, hc2 u, hc2 v]
  cases M; cases u; cases v
  dsimp only [matTrace, dot3]
  have h16 : ∀ a b : Int, (4 * a) * (4 * b) = 16 * (a * b) := by
    intro a b
    have h4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    have h16' : (16 : Int) = (1 + 1 + 1 + 1) * (1 + 1 + 1 + 1) := rfl
    rw [h4, h16']
    int_ring
  simp only [h16]
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  have h384 : ∀ t : Int, 3 * (8 * (16 * t)) = 384 * t := by intro t; omega
  simp only [h384, ← Int.mul_assoc]
  omega

/-- Two-history boundary pure-electric wedge cancellation (`boundary_channel_cancellation.md`
    at `644e39f6` Eqs. (3), (5)): with `e1 = ePlus - eMinus`, `e2 = ePlus + eMinus`,
    `b1 = bPlus - bMinus`, `b2 = bPlus + bMinus`, `tau1 = e2`, `tau2 = e1`,
    `s1 = b2 - e2`, and `s2 = b1 - e1`, the two-history wedge `s2 * tau1 - s1 * tau2`
    cancels `-e1 * e2 + e2 * e1 = 0` identically (even when `ePlus * eMinus != 0`),
    leaving `2 * (bPlus * eMinus - bMinus * ePlus)`. -/
theorem boundary_pure_electric_wedge_cancellation (ePlus eMinus bPlus bMinus : Int) :
    let e1 := ePlus - eMinus
    let e2 := ePlus + eMinus
    let b1 := bPlus - bMinus
    let b2 := bPlus + bMinus
    let tau1 := e2
    let tau2 := e1
    let s1 := b2 - e2
    let s2 := b1 - e1
    s2 * tau1 - s1 * tau2 = 2 * (bPlus * eMinus - bMinus * ePlus) := by
  dsimp only
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2]
  int_ring

private theorem sum_map_neg_int {α : Type} (xs : List α) (f : α → Int) :
    (xs.map fun x => -(f x)).sum = -((xs.map f).sum) := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, ih]; omega

private theorem sum_map_add_int {α : Type} (xs : List α) (f g : α → Int) :
    (xs.map fun x => f x + g x).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, ih]; omega

private theorem sum_map_smul_int {α : Type} (xs : List α) (c : Int) (f : α → Int) :
    (xs.map fun x => c * f x).sum = c * (xs.map f).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, Int.mul_add, ih]

/-- Antisymmetric boundary-layer sum cancellation (`boundary_channel_cancellation.md`
    at `644e39f6` Eq. (4)): summing `2 * (dMinus a * dPlus b - dPlus a * dMinus b)`
    over all ordered pairs `(a, b) in xs x xs` vanishes identically. -/
theorem boundary_layer_antisym_sum_zero {α : Type} (xs : List α)
    (dPlus dMinus : α → Int) :
    (xs.flatMap fun a => xs.map fun b =>
      2 * (dMinus a * dPlus b - dPlus a * dMinus b)).sum = 0 := by
  have hrow :
      ∀ a : α,
        (xs.map fun b => 2 * (dMinus a * dPlus b - dPlus a * dMinus b)).sum
        = (2 * dMinus a) * (xs.map dPlus).sum + (-(2 * dPlus a)) * (xs.map dMinus).sum := by
    intro a
    have hpt :
        (fun b => 2 * (dMinus a * dPlus b - dPlus a * dMinus b))
        = (fun b => (2 * dMinus a) * dPlus b + (-(2 * dPlus a)) * dMinus b) := by
      funext b
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2]
      int_ring
    rw [hpt, sum_map_add_int, sum_map_smul_int, sum_map_smul_int]
  have hflat :
      ∀ ys : List α,
        (ys.flatMap fun a => xs.map fun b =>
          2 * (dMinus a * dPlus b - dPlus a * dMinus b)).sum
        = 2 * ((ys.map dMinus).sum * (xs.map dPlus).sum
             - (ys.map dPlus).sum * (xs.map dMinus).sum) := by
    intro ys
    induction ys with
    | nil => simp
    | cons a ys ih =>
      simp only [List.flatMap_cons, List.map_cons, List.sum_cons, sum_append_int]
      rw [hrow a, ih]
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2]
      int_ring
  rw [hflat xs, Int.mul_comm ((xs.map dMinus).sum)]
  omega

/-- Helicity-basis determinant pairing (`boundary_channel_cancellation.md` at `644e39f6`
    Eqs. (6), (13)): for `c1 = gPlus - gMinus`, `c2 = gPlus + gMinus`,
    `d1 = dPlus - dMinus`, and `d2 = dPlus + dMinus`,
    `c1 * d1 - c2 * d2 = -2 * (gPlus * dMinus + gMinus * dPlus)`. -/
theorem boundary_determinant_helicity_pairing (gPlus gMinus dPlus dMinus : Int) :
    let c1 := gPlus - gMinus
    let c2 := gPlus + gMinus
    let d1 := dPlus - dMinus
    let d2 := dPlus + dMinus
    c1 * d1 - c2 * d2 = -(2 * (gPlus * dMinus + gMinus * dPlus)) := by
  dsimp only
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2]
  int_ring

#print axioms conj_mul
#print axioms normSq_mul
#print axioms conj_action_eq_adApply
#print axioms ad_trace_identity
#print axioms ad_preserves_dot
#print axioms ad_mul_hom
#print axioms q8_unit_norm
#print axioms q8_adjoint_sum_zero
#print axioms q8_interior_pairing_zero
#print axioms hurwitz24_normSq
#print axioms hurwitz24_schur_tensor
#print axioms q8_diagonal_projection
#print axioms generated2T_normSq
#print axioms generated2T_nodup
#print axioms generated2T_subset_hurwitz24
#print axioms hurwitz24_subset_generated2T
#print axioms hurwitz24_schur_isotropy
#print axioms boundary_pure_electric_wedge_cancellation
#print axioms boundary_layer_antisym_sum_zero
#print axioms boundary_determinant_helicity_pairing

end QuaternionSU2Haar

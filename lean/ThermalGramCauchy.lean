import Lean

/-!
# Thermal Gram Cauchy-Schwarz, Trial-Vector Projection, and Joint Loewner Sandwich

Kernel-checked integer/rational-cleared algebraic foundations underlying the
Wilson-Majorana `B08.3` thermal supercurrent and joint Gram enclosures:
1. Weighted inner-product Lagrange identity and exact denominator-free
   Cauchy-Schwarz inequality `(sum_k w_k x_k y_k)^2 <= (sum_k w_k x_k^2)(sum_k w_k y_k^2)`
   for any finite list of nonnegative transition weights `w_k >= 0`.
2. Trial-vector thermal Gram residual enclosure (`ward_polarization_projection.md` Eq. (2)):
   for any finite weighted transition space, electric vector `E`, target vector `T`,
   measured basis columns `C_j`, and arbitrary trial coefficient vectors `v, u`
   (requiring zero invertibility of the Gram matrix `H`),
   `(z - (v^T w + u^T h - v^T H u))^2 <= (E_norm - 2 v^T h + v^T H v)(S_norm - 2 u^T w + u^T H u)`.
3. Ward contrast identity (`ward_polarization_projection.md` Eq. (1)) canceling `a_+ * a_-`.
4. `2 x 2` joint coefficient Gram involution off-diagonal cancellation, determinant
   factorization `det B_0 = (G_+^2 - h^2)(G_+ c_2 + c_1 h)^2`, and optimal
   matrix-inverse-free Loewner sandwich (`complete_joint_gram_midpoint_control.md` Eqs. (4)-(8)).
-/

namespace ThermalGramCauchy

macro "int_ring" : tactic =>
  `(tactic| (
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.mul_neg, Int.neg_mul,
      Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one, Int.zero_mul, Int.mul_zero,
      Int.add_zero, Int.zero_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    try simp only [← Int.mul_assoc]
    try omega))

private theorem sq_nonneg (t : Int) : 0 ≤ t * t := by
  by_cases ht : 0 ≤ t
  · exact Int.mul_nonneg ht ht
  · have hn : 0 ≤ -t := by omega
    simpa only [Int.neg_mul, Int.mul_neg, Int.neg_neg] using Int.mul_nonneg hn hn

/-- Weighted transition triple `(weight, leftAmplitude, rightAmplitude)`. -/
abbrev WeightedPair := Int × Int × Int

def wInner (xs : List WeightedPair) : Int :=
  (xs.map fun p => p.1 * (p.2.1 * p.2.2)).sum

def wNormL (xs : List WeightedPair) : Int :=
  (xs.map fun p => p.1 * (p.2.1 * p.2.1)).sum

def wNormR (xs : List WeightedPair) : Int :=
  (xs.map fun p => p.1 * (p.2.2 * p.2.2)).sum

private theorem cross_diff_nonneg (w0 x0 y0 : Int) (hw0 : 0 ≤ w0)
    (xs : List WeightedPair) (h : ∀ p ∈ xs, 0 ≤ p.1) :
    0 ≤ (xs.map fun p => w0 * p.1 * ((x0 * p.2.2 - y0 * p.2.1) * (x0 * p.2.2 - y0 * p.2.1))).sum := by
  induction xs with
  | nil => simp
  | cons p xs ih =>
    have hw := h p List.mem_cons_self
    have htail := ih (fun q hq => h q (List.mem_cons_of_mem _ hq))
    have hterm : 0 ≤ w0 * p.1 * ((x0 * p.2.2 - y0 * p.2.1) * (x0 * p.2.2 - y0 * p.2.1)) :=
      Int.mul_nonneg (Int.mul_nonneg hw0 hw) (sq_nonneg _)
    simp only [List.map_cons, List.sum_cons]
    exact Int.add_nonneg hterm htail

private theorem cross_sum_expand (w0 x0 y0 : Int) (xs : List WeightedPair) :
    (xs.map fun p => w0 * p.1 * ((x0 * p.2.2 - y0 * p.2.1) * (x0 * p.2.2 - y0 * p.2.1))).sum
      = (w0 * (x0 * x0)) * wNormR xs
        + (w0 * (y0 * y0)) * wNormL xs
        - 2 * (w0 * (x0 * y0)) * wInner xs := by
  induction xs with
  | nil =>
    simp [wNormR, wNormL, wInner]
  | cons p xs ih =>
    simp only [List.map_cons, List.sum_cons, wNormR, wNormL, wInner] at ih ⊢
    have hstep :
        w0 * p.1 * ((x0 * p.2.2 - y0 * p.2.1) * (x0 * p.2.2 - y0 * p.2.1))
        = (w0 * (x0 * x0)) * (p.1 * (p.2.2 * p.2.2))
          + (w0 * (y0 * y0)) * (p.1 * (p.2.1 * p.2.1))
          - 2 * (w0 * (x0 * y0)) * (p.1 * (p.2.1 * p.2.2)) := by
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2]
      int_ring
    rw [hstep, ih]
    int_ring

/-- Weighted Cauchy-Schwarz inequality over arbitrary finite transition lists. -/
theorem weighted_cauchy_schwarz (xs : List WeightedPair)
    (h : ∀ p ∈ xs, 0 ≤ p.1) :
    wInner xs * wInner xs ≤ wNormL xs * wNormR xs := by
  induction xs with
  | nil => simp [wInner, wNormL, wNormR]
  | cons p xs ih =>
    have hw0 := h p List.mem_cons_self
    have hxs : ∀ q ∈ xs, 0 ≤ q.1 := fun q hq => h q (List.mem_cons_of_mem _ hq)
    have hih := ih hxs
    have hcross := cross_diff_nonneg p.1 p.2.1 p.2.2 hw0 xs hxs
    rw [cross_sum_expand] at hcross
    have hconsI : wInner (p :: xs) = p.1 * (p.2.1 * p.2.2) + wInner xs := rfl
    have hconsL : wNormL (p :: xs) = p.1 * (p.2.1 * p.2.1) + wNormL xs := rfl
    have hconsR : wNormR (p :: xs) = p.1 * (p.2.2 * p.2.2) + wNormR xs := rfl
    rw [hconsI, hconsL, hconsR]
    have hdiff :
        (p.1 * (p.2.1 * p.2.1) + wNormL xs) * (p.1 * (p.2.2 * p.2.2) + wNormR xs)
          - (p.1 * (p.2.1 * p.2.2) + wInner xs) * (p.1 * (p.2.1 * p.2.2) + wInner xs)
        = (wNormL xs * wNormR xs - wInner xs * wInner xs)
          + ((p.1 * (p.2.1 * p.2.1)) * wNormR xs + (p.1 * (p.2.2 * p.2.2)) * wNormL xs
              - 2 * (p.1 * (p.2.1 * p.2.2)) * wInner xs) := by
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2]
      int_ring
    apply Int.le_of_sub_nonneg
    rw [hdiff]
    exact Int.add_nonneg (Int.sub_nonneg_of_le hih) hcross

/-- Finite transition state with `(weight, electricAmp, targetAmp, columnAmps)`. -/
structure GramMode (m : Nat) where
  w : Int
  eAmp : Int
  tAmp : Int
  cols : Fin m → Int

def dotVec {m : Nat} (u v : Fin m → Int) (idx : List (Fin m)) : Int :=
  (idx.map fun j => u j * v j).sum

def resAmp (amp : Int) {m : Nat} (cols coeff : Fin m → Int) (idx : List (Fin m)) : Int :=
  amp - dotVec coeff cols idx

def modeZ {m : Nat} (ms : List (GramMode m)) : Int :=
  (ms.map fun s => s.w * (s.eAmp * s.tAmp)).sum

def modeENorm {m : Nat} (ms : List (GramMode m)) : Int :=
  (ms.map fun s => s.w * (s.eAmp * s.eAmp)).sum

def modeTNorm {m : Nat} (ms : List (GramMode m)) : Int :=
  (ms.map fun s => s.w * (s.tAmp * s.tAmp)).sum

def modeHCol {m : Nat} (ms : List (GramMode m)) (j : Fin m) : Int :=
  (ms.map fun s => s.w * (s.eAmp * s.cols j)).sum

def modeWCol {m : Nat} (ms : List (GramMode m)) (j : Fin m) : Int :=
  (ms.map fun s => s.w * (s.tAmp * s.cols j)).sum

def modeGram {m : Nat} (ms : List (GramMode m)) (i j : Fin m) : Int :=
  (ms.map fun s => s.w * (s.cols i * s.cols j)).sum

def quadForm {m : Nat} (H : Fin m → Fin m → Int) (u v : Fin m → Int)
    (idx : List (Fin m)) : Int :=
  (idx.map fun i => u i * (idx.map fun j => H i j * v j).sum).sum

private theorem sum_map_zero {α : Type} (xs : List α) :
    (xs.map fun _ => (0 : Int)).sum = 0 := by
  induction xs with
  | nil => rfl
  | cons _ xs ih => simp [ih]

private theorem sum_map_add {α : Type} (xs : List α) (f g : α → Int) :
    (xs.map fun x => f x + g x).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons] at ih ⊢
    omega

private theorem sum_map_smul {α : Type} (xs : List α) (c : Int) (f : α → Int) :
    (xs.map fun x => c * f x).sum = c * (xs.map f).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, Int.mul_add] at ih ⊢
    rw [ih]

private theorem dot_mode_comm {m : Nat} (ms : List (GramMode m)) (idx : List (Fin m))
    (u : Fin m → Int) (amp : GramMode m → Int) :
    (ms.map fun s => s.w * (amp s * dotVec u s.cols idx)).sum
      = dotVec u (fun j => (ms.map fun s => s.w * (amp s * s.cols j)).sum) idx := by
  induction idx with
  | nil =>
    simp only [dotVec, List.map_nil, List.sum_nil, Int.mul_zero]
    exact sum_map_zero ms
  | cons j idx ih =>
    have hcons :
        dotVec u (fun k => (ms.map fun s => s.w * (amp s * s.cols k)).sum) (j :: idx)
        = u j * (ms.map fun s => s.w * (amp s * s.cols j)).sum
          + dotVec u (fun k => (ms.map fun s => s.w * (amp s * s.cols k)).sum) idx := rfl
    rw [hcons, ← ih]
    have hpt : (fun s : GramMode m =>
        s.w * (amp s * dotVec u s.cols (j :: idx)))
        = (fun s => u j * (s.w * (amp s * s.cols j))
            + s.w * (amp s * dotVec u s.cols idx)) := by
      funext s
      have hd : dotVec u s.cols (j :: idx) = u j * s.cols j + dotVec u s.cols idx := rfl
      rw [hd]
      int_ring
    rw [hpt, sum_map_add, sum_map_smul]

private theorem quad_mode_comm {m : Nat} (ms : List (GramMode m)) (idx : List (Fin m))
    (v u : Fin m → Int) :
    (ms.map fun s => s.w * (dotVec v s.cols idx * dotVec u s.cols idx)).sum
      = quadForm (modeGram ms) v u idx := by
  unfold quadForm
  have houter :
      ∀ (ks : List (Fin m)),
        (ms.map fun s => s.w * (dotVec v s.cols ks * dotVec u s.cols idx)).sum
        = (ks.map fun a => v a * (idx.map fun b => modeGram ms a b * u b).sum).sum := by
    intro ks
    induction ks with
    | nil =>
      simp only [dotVec, List.map_nil, List.sum_nil, Int.zero_mul, Int.mul_zero]
      exact sum_map_zero ms
    | cons a ks ihk =>
      simp only [List.map_cons, List.sum_cons]
      have hsplit :
          (fun s : GramMode m => s.w * (dotVec v s.cols (a :: ks) * dotVec u s.cols idx))
          = (fun s =>
            v a * (s.w * (s.cols a * dotVec u s.cols idx))
            + s.w * (dotVec v s.cols ks * dotVec u s.cols idx)) := by
        funext s
        have hd : dotVec v s.cols (a :: ks) = v a * s.cols a + dotVec v s.cols ks := rfl
        rw [hd]
        int_ring
      rw [hsplit, sum_map_add, sum_map_smul, ihk]
      have hcol := dot_mode_comm ms idx u (fun s => s.cols a)
      rw [hcol]
      unfold dotVec modeGram
      have hcomm :
          (idx.map fun j => u j * (ms.map fun s => s.w * (s.cols a * s.cols j)).sum).sum
          = (idx.map fun b => (ms.map fun s => s.w * (s.cols a * s.cols b)).sum * u b).sum := by
        apply congrArg List.sum
        apply List.map_congr_left
        intro b _
        exact Int.mul_comm _ _
      rw [hcomm]
  exact houter idx

private theorem residual_inner_eq {m : Nat} (ms : List (GramMode m)) (idx : List (Fin m))
    (v u : Fin m → Int) :
    wInner (ms.map fun s => (s.w, resAmp s.eAmp s.cols v idx, resAmp s.tAmp s.cols u idx))
      = modeZ ms - (dotVec v (modeWCol ms) idx + dotVec u (modeHCol ms) idx
          - quadForm (modeGram ms) v u idx) := by
  unfold wInner
  rw [List.map_map]
  have hexp :
      (fun s : GramMode m => s.w * (resAmp s.eAmp s.cols v idx * resAmp s.tAmp s.cols u idx))
      = (fun s =>
          (s.w * (s.eAmp * s.tAmp) + (-1) * (s.w * (s.tAmp * dotVec v s.cols idx)))
          + ((-1) * (s.w * (s.eAmp * dotVec u s.cols idx))
              + s.w * (dotVec v s.cols idx * dotVec u s.cols idx))) := by
    funext s
    unfold resAmp
    int_ring
  change (List.map (fun s : GramMode m =>
      s.w * (resAmp s.eAmp s.cols v idx * resAmp s.tAmp s.cols u idx)) ms).sum = _
  rw [hexp, sum_map_add, sum_map_add, sum_map_add, sum_map_smul, sum_map_smul]
  rw [dot_mode_comm ms idx v (fun s => s.tAmp),
      dot_mode_comm ms idx u (fun s => s.eAmp),
      quad_mode_comm ms idx v u]
  unfold modeZ modeWCol modeHCol
  omega

private theorem residual_normL_eq {m : Nat} (ms : List (GramMode m)) (idx : List (Fin m))
    (v u : Fin m → Int) :
    wNormL (ms.map fun s => (s.w, resAmp s.eAmp s.cols v idx, resAmp s.tAmp s.cols u idx))
      = modeENorm ms - 2 * dotVec v (modeHCol ms) idx + quadForm (modeGram ms) v v idx := by
  have h := residual_inner_eq (ms.map fun s => { s with tAmp := s.eAmp }) idx v v
  have hz : modeZ (ms.map fun s => { s with tAmp := s.eAmp }) = modeENorm ms := by
    unfold modeZ modeENorm; rw [List.map_map]; rfl
  have hw : modeWCol (ms.map fun s => { s with tAmp := s.eAmp }) = modeHCol ms := by
    funext j; unfold modeWCol modeHCol; rw [List.map_map]; rfl
  have hh : modeHCol (ms.map fun s => { s with tAmp := s.eAmp }) = modeHCol ms := by
    funext j; unfold modeHCol; rw [List.map_map]; rfl
  have hg : modeGram (ms.map fun s => { s with tAmp := s.eAmp }) = modeGram ms := by
    funext i j; unfold modeGram; rw [List.map_map]; rfl
  rw [hz, hw, hh, hg] at h
  have hlhs :
      wNormL (ms.map fun s => (s.w, resAmp s.eAmp s.cols v idx, resAmp s.tAmp s.cols u idx))
      = wInner ((ms.map fun s => { s with tAmp := s.eAmp }).map fun s =>
          (s.w, resAmp s.eAmp s.cols v idx, resAmp s.tAmp s.cols v idx)) := by
    unfold wNormL wInner
    rw [List.map_map, List.map_map, List.map_map]
    rfl
  rw [hlhs, h]
  omega

private theorem residual_normR_eq {m : Nat} (ms : List (GramMode m)) (idx : List (Fin m))
    (v u : Fin m → Int) :
    wNormR (ms.map fun s => (s.w, resAmp s.eAmp s.cols v idx, resAmp s.tAmp s.cols u idx))
      = modeTNorm ms - 2 * dotVec u (modeWCol ms) idx + quadForm (modeGram ms) u u idx := by
  have h := residual_inner_eq (ms.map fun s => { s with eAmp := s.tAmp }) idx u u
  have hz : modeZ (ms.map fun s => { s with eAmp := s.tAmp }) = modeTNorm ms := by
    unfold modeZ modeTNorm; rw [List.map_map]; rfl
  have hw : modeWCol (ms.map fun s => { s with eAmp := s.tAmp }) = modeWCol ms := by
    funext j; unfold modeWCol; rw [List.map_map]; rfl
  have hh : modeHCol (ms.map fun s => { s with eAmp := s.tAmp }) = modeWCol ms := by
    funext j; unfold modeHCol modeWCol; rw [List.map_map]; rfl
  have hg : modeGram (ms.map fun s => { s with eAmp := s.tAmp }) = modeGram ms := by
    funext i j; unfold modeGram; rw [List.map_map]; rfl
  rw [hz, hw, hh, hg] at h
  have hlhs :
      wNormR (ms.map fun s => (s.w, resAmp s.eAmp s.cols v idx, resAmp s.tAmp s.cols u idx))
      = wInner ((ms.map fun s => { s with eAmp := s.tAmp }).map fun s =>
          (s.w, resAmp s.eAmp s.cols u idx, resAmp s.tAmp s.cols u idx)) := by
    unfold wNormR wInner
    rw [List.map_map, List.map_map, List.map_map]
    rfl
  rw [hlhs, h]
  omega

/-- Trial-vector thermal Gram residual bound (`ward_polarization_projection.md` Eq. (2)):
    holds unconditionally for any trial vectors `v, u` and possibly singular `modeGram`. -/
theorem trial_gram_residual_bound {m : Nat} (ms : List (GramMode m)) (idx : List (Fin m))
    (v u : Fin m → Int) (hw : ∀ s ∈ ms, 0 ≤ s.w) :
    let center := dotVec v (modeWCol ms) idx + dotVec u (modeHCol ms) idx
                    - quadForm (modeGram ms) v u idx
    let eRes := modeENorm ms - 2 * dotVec v (modeHCol ms) idx + quadForm (modeGram ms) v v idx
    let tRes := modeTNorm ms - 2 * dotVec u (modeWCol ms) idx + quadForm (modeGram ms) u u idx
    (modeZ ms - center) * (modeZ ms - center) ≤ eRes * tRes := by
  intro center eRes tRes
  let pairs := ms.map fun s => (s.w, resAmp s.eAmp s.cols v idx, resAmp s.tAmp s.cols u idx)
  have hpairs : ∀ p ∈ pairs, 0 ≤ p.1 := by
    intro p hp
    obtain ⟨s, hs, rfl⟩ := List.mem_map.mp hp
    exact hw s hs
  have hcs := weighted_cauchy_schwarz pairs hpairs
  rw [residual_inner_eq ms idx v u,
      residual_normL_eq ms idx v u,
      residual_normR_eq ms idx v u] at hcs
  exact hcs

/-- Ward contrast cancellation (`ward_polarization_projection.md` Eq. (1)):
    substituting `dm_sigma = 2*z_sigma - a_sigma` cancels `a_+ * a_-` identically,
    giving `deltaHat = 2*(p_+ * z_- + p_- * z_+)` and
    `P - q * deltaHat = 2*((a_+ - q*p_+)*z_- - (a_- + q*p_-)*z_+)`. -/
theorem ward_contrast_cancellation (pPlus pMinus aPlus aMinus zPlus zMinus q : Int) :
    let dmPlus := 2 * zPlus - aPlus
    let dmMinus := 2 * zMinus - aMinus
    let deltaHat := pPlus * dmMinus + pPlus * aMinus + pMinus * dmPlus + pMinus * aPlus
    let pNum := aPlus * dmMinus - aMinus * dmPlus
    deltaHat = 2 * (pPlus * zMinus + pMinus * zPlus) ∧
      (pNum - q * deltaHat)
        = 2 * ((aPlus - q * pPlus) * zMinus - (aMinus + q * pMinus) * zPlus) := by
  have h2 : (2 : Int) = 1 + 1 := rfl
  constructor <;> (dsimp only; rw [h2]; int_ring)

/-- Full `2 x 2` joint coefficient Gram decomposition (`complete_joint_gram_midpoint_control.md` Eq. (4)):
    for involution `sigma^2 = 1` and spectral moments `M0 = G`, `M1 = h`, `M2 = G + E2`
    (representing `sum w = G_+`, `sum w * coth * sigma = h`, `sum w * coth^2 = G_+ + E2`),
    expanding `(G*k*sigma - h)^2`, `(G*k*sigma - h)*(c2 + c1*k*sigma)`, and `(c2 + c1*k*sigma)^2`
    cancels `-G*c2*h + G*c2*h = 0` off-diagonally and yields `B_0 + E2 * [G, c1]^T [G, c1]`. -/
theorem joint_gram_full_decomposition (G c1 c2 h E2 : Int) :
    let A := G * G - h * h
    let M0 := G
    let M1 := h
    let M2 := G + E2
    let gram11 := G * G * M2 - 2 * G * h * M1 + h * h * M0
    let gram12 := G * c1 * M2 - c2 * h * M0 + (G * c2 - c1 * h) * M1
    let gram22 := c2 * c2 * M0 + 2 * c1 * c2 * M1 + c1 * c1 * M2
    gram11 = G * A + E2 * (G * G) ∧
      gram12 = c1 * A + E2 * (G * c1) ∧
      gram22 = (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) + E2 * (c1 * c1) := by
  dsimp only
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2]
  refine ⟨by int_ring, by int_ring, by int_ring⟩

/-- Exact determinant factorization of the reference `2 x 2` Gram matrix `B_0`
    (`complete_joint_gram_midpoint_control.md` Eq. (5)):
    `B_0 = [[G * A, c1 * A], [c1 * A, G*(c2^2 + c1^2) + 2*c1*c2*h]]` where `A = G^2 - h^2`
    satisfies `det B_0 = A * (G*c2 + c1*h)^2`. -/
theorem joint_gram_det_factorization (G c1 c2 h : Int) :
    let A := G * G - h * h
    let B11 := G * A
    let B12 := c1 * A
    let B22 := G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h
    B11 * B22 - B12 * B12 = A * ((G * c2 + c1 * h) * (G * c2 + c1 * h)) := by
  dsimp only
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2]
  int_ring

/-- Exact quadratic identity behind the matrix-inverse-free Loewner sandwich
    (`complete_joint_gram_midpoint_control.md` Eq. (6)):
    `G * (x^T B_0 x) - A * (G * x1 + c1 * x2)^2 = ((G*c2 + c1*h) * x2)^2`. -/
theorem joint_gram_excess_domination_identity (G c1 c2 h x1 x2 : Int) :
    let A := G * G - h * h
    let B0Quad := (G * A) * (x1 * x1) + 2 * (c1 * A) * (x1 * x2)
                    + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2)
    let rankOneQuad := (G * x1 + c1 * x2) * (G * x1 + c1 * x2)
    G * B0Quad - A * rankOneQuad = ((G * c2 + c1 * h) * x2) * ((G * c2 + c1 * h) * x2) := by
  dsimp only
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2]
  int_ring

/-- Optimal matrix-inverse-free Loewner sandwich (`complete_joint_gram_midpoint_control.md` Eqs. (7)-(8)):
    for `A = G^2 - h^2 >= 0` and `E2 >= 0`, the quadratic form of
    `Gram = B_0 + E2 * [G, c1]^T [G, c1]` satisfies
    `A * (x^T B_0 x) <= A * (x^T Gram x) <= (A + G * E2) * (x^T B_0 x)`. -/
theorem joint_gram_loewner_sandwich (G c1 c2 h E2 x1 x2 : Int)
    (hA : 0 ≤ G * G - h * h) (hE2 : 0 ≤ E2) :
    let A := G * G - h * h
    let B0Quad := (G * A) * (x1 * x1) + 2 * (c1 * A) * (x1 * x2)
                    + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2)
    let rankOneQuad := (G * x1 + c1 * x2) * (G * x1 + c1 * x2)
    let gramQuad := B0Quad + E2 * rankOneQuad
    A * B0Quad ≤ A * gramQuad ∧ A * gramQuad ≤ (A + G * E2) * B0Quad := by
  dsimp only
  constructor
  · apply Int.le_of_sub_nonneg
    have hsub :
        (G * G - h * h) * (((G * (G * G - h * h)) * (x1 * x1)
          + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
          + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2))
          + E2 * ((G * x1 + c1 * x2) * (G * x1 + c1 * x2)))
        - (G * G - h * h) * ((G * (G * G - h * h)) * (x1 * x1)
          + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
          + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2))
        = (G * G - h * h) * E2 * ((G * x1 + c1 * x2) * (G * x1 + c1 * x2)) := by
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2]
      int_ring
    rw [hsub]
    exact Int.mul_nonneg (Int.mul_nonneg hA hE2) (sq_nonneg _)
  · apply Int.le_of_sub_nonneg
    have hdom := joint_gram_excess_domination_identity G c1 c2 h x1 x2
    dsimp only at hdom
    have hsub :
        ((G * G - h * h) + G * E2) * ((G * (G * G - h * h)) * (x1 * x1)
          + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
          + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2))
        - (G * G - h * h) * (((G * (G * G - h * h)) * (x1 * x1)
          + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
          + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2))
          + E2 * ((G * x1 + c1 * x2) * (G * x1 + c1 * x2)))
        = E2 * (G * ((G * (G * G - h * h)) * (x1 * x1)
            + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
            + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2))
          - (G * G - h * h) * ((G * x1 + c1 * x2) * (G * x1 + c1 * x2))) := by
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2]
      int_ring
    rw [hsub, hdom]
    exact Int.mul_nonneg hE2 (sq_nonneg _)

/-- Monotonicity of the upper Loewner factor under a strict or non-strict excess bound
    `E2 <= E2Bound` (`complete_joint_gram_midpoint_control.md` Eq. (8)):
    when `0 <= G` and `0 <= B0Quad`, `A * gramQuad <= (A + G * E2Bound) * B0Quad`. -/
theorem joint_gram_loewner_upper_bound (G c1 c2 h E2 E2Bound x1 x2 : Int)
    (hG : 0 ≤ G) (hA : 0 ≤ G * G - h * h) (hE2 : 0 ≤ E2) (hBound : E2 ≤ E2Bound)
    (hB0 : 0 ≤ (G * (G * G - h * h)) * (x1 * x1) + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
                + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2)) :
    let A := G * G - h * h
    let B0Quad := (G * A) * (x1 * x1) + 2 * (c1 * A) * (x1 * x2)
                    + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2)
    let gramQuad := B0Quad + E2 * ((G * x1 + c1 * x2) * (G * x1 + c1 * x2))
    A * gramQuad ≤ (A + G * E2Bound) * B0Quad := by
  dsimp only
  have h1 := (joint_gram_loewner_sandwich G c1 c2 h E2 x1 x2 hA hE2).2
  have hstep :
      ((G * G - h * h) + G * E2) * ((G * (G * G - h * h)) * (x1 * x1)
          + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
          + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2))
      ≤ ((G * G - h * h) + G * E2Bound) * ((G * (G * G - h * h)) * (x1 * x1)
          + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
          + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2)) := by
    apply Int.le_of_sub_nonneg
    have hdiff :
        ((G * G - h * h) + G * E2Bound) * ((G * (G * G - h * h)) * (x1 * x1)
          + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
          + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2))
        - ((G * G - h * h) + G * E2) * ((G * (G * G - h * h)) * (x1 * x1)
          + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
          + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2))
        = G * (E2Bound - E2) * ((G * (G * G - h * h)) * (x1 * x1)
          + 2 * (c1 * (G * G - h * h)) * (x1 * x2)
          + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (x2 * x2)) := by
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2]
      int_ring
    rw [hdiff]
    exact Int.mul_nonneg (Int.mul_nonneg hG (Int.sub_nonneg_of_le hBound)) hB0
  exact Int.le_trans h1 hstep

/-- Optimality saturation at `(x1, x2) = (1, 0)`: the upper Loewner bound holds with equality. -/
theorem joint_gram_loewner_sharp_e1 (G c1 c2 h E2 : Int) :
    let A := G * G - h * h
    let B0Quad := (G * A) * (1 * 1) + 2 * (c1 * A) * (1 * 0)
                    + (G * (c2 * c2 + c1 * c1) + 2 * c1 * c2 * h) * (0 * 0)
    let gramQuad := B0Quad + E2 * ((G * 1 + c1 * 0) * (G * 1 + c1 * 0))
    A * gramQuad = (A + G * E2) * B0Quad := by
  dsimp only
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2]
  int_ring

#print axioms weighted_cauchy_schwarz
#print axioms trial_gram_residual_bound
#print axioms ward_contrast_cancellation
#print axioms joint_gram_full_decomposition
#print axioms joint_gram_det_factorization
#print axioms joint_gram_excess_domination_identity
#print axioms joint_gram_loewner_sandwich
#print axioms joint_gram_loewner_upper_bound
#print axioms joint_gram_loewner_sharp_e1

end ThermalGramCauchy

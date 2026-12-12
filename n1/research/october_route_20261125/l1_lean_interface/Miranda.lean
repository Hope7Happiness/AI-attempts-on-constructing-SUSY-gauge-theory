import Extensions
import YM.QCD.Sq.Ode
import Mathlib.Analysis.Normed.Field.Basic
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Algebra.Field
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
# Weak-sign rectangle shooting from the November square theorem

The donor hits the origin for a face-preserving map of the unit square.
For a continuous residual missing its target, divide it by its nonzero
coordinate maximum and add twice the result to the unit-square input.
Clipping preserves each boundary face; at a zero of this auxiliary map
both normalized residual coordinates have modulus at most one half.
-/

set_option autoImplicit false
noncomputable section

namespace L1October
namespace NovemberSquare
open Set

private abbrev Span := Set.Icc (-1 : ℝ) 1
private abbrev Square := Span × Span

/-- Rescale [-1,1] to [l,u]; the inverse is unnecessary. -/
private def affine (l u t : ℝ) := l + (u-l) * (t+1)/2

private lemma affine_mem {l u t : ℝ} (h : l ≤ u) (ht : |t| ≤ 1) :
    affine l u t ∈ Set.Icc l u := by
  obtain ⟨tl,tu⟩ := abs_le.mp ht
  have hp := mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ t+1 by linarith)
  have hq := mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 1-t by linarith)
  constructor <;> dsimp [affine] <;> linarith

private def clip (t : ℝ) : Span :=
  ⟨max (-1) (min 1 t), le_max_left _ _, max_le (by norm_num) (min_le_left _ _)⟩

private lemma clip_cont : Continuous clip :=
  ((continuous_const.max (continuous_const.min continuous_id)).subtype_mk _)

private lemma clip_zero {z : ℝ} (h : (clip z : ℝ) = 0) : z = 0 := by
  change max (-1) (min 1 z) = 0 at h
  rcases le_total z (-1) with hz | hz
  · rw [max_eq_left ((min_le_right ..).trans hz)] at h
    norm_num at h
  rcases le_total 1 z with hu | hu
  · rw [min_eq_left hu, max_eq_right (by norm_num)] at h
    norm_num at h
  simpa [min_eq_right hu, max_eq_right hz] using h

private lemma preserves {z e D : ℝ} (hd : 0 < D) (hz : |z| = 1)
    (low : z = -1 → e ≤ 0) (high : z = 1 → 0 ≤ e) :
    (clip (z + 2 * e / D) : ℝ) = z := by
  rcases eq_or_eq_neg_of_abs_eq hz with hi | lo
  · have step := div_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 2) (high hi)) hd.le
    change max (-1) (min 1 _) = _
    rw [hi, min_eq_left (by linarith), max_eq_right (by norm_num)]
  · have step := div_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonneg_of_nonpos (by norm_num : (0:ℝ) ≤ 2) (low lo)) hd.le
    change max (-1) (min 1 _) = _
    rw [lo, max_eq_left ((min_le_right ..).trans (by linarith))]

private lemma zero_cost {z e D : ℝ} (hz : |z| ≤ 1) (hd : 0 < D)
    (h : (clip (z + 2 * e / D) : ℝ) = 0) : 2 * |e| ≤ D := by
  have he : 2 * e / D = -z := by linarith only [clip_zero h]
  have he' : |2 * e / D| ≤ 1 := by rw [he, abs_neg]; exact hz
  rw [abs_div, abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 2), abs_of_pos hd,
    div_le_iff₀ hd, one_mul] at he'
  exact he'

private theorem weak_faces_of_beam
    (hits : ∀ g : Square → Square, Continuous g →
      (∀ q, (|(q.1 : ℝ)| = 1 → ((g q).1 : ℝ) = q.1) ∧
            (|(q.2 : ℝ)| = 1 → ((g q).2 : ℝ) = q.2)) →
      ∃ q, ((g q).1 : ℝ) = 0 ∧ ((g q).2 : ℝ) = 0) : Miranda₂ := by
  intro w wx wy f hf p face
  let loc (q : Square) := (affine w.lower.1 w.upper.1 q.1,
                           affine w.lower.2 w.upper.2 q.2)
  have inside (q : Square) : loc q ∈ w.points :=
    ⟨affine_mem wx.le (abs_le.mpr q.1.2), affine_mem wy.le (abs_le.mpr q.2.2)⟩
  have loc_cont : Continuous loc := by unfold loc affine; fun_prop
  have fcont : Continuous (fun q => f (loc q)) := hf.comp_continuous loc_cont inside
  let e₁ (q : Square) := (f (loc q)).1 - p.1
  let e₂ (q : Square) := (f (loc q)).2 - p.2
  let D (q : Square) := max |e₁ q| |e₂ q|
  have c₁ : Continuous e₁ := fcont.fst.sub continuous_const
  have c₂ : Continuous e₂ := fcont.snd.sub continuous_const
  have cD : Continuous D := c₁.abs.max c₂.abs
  by_contra miss
  have positive (q : Square) : 0 < D q := by
    by_contra! small
    have zero₁ := abs_eq_zero.mp (le_antisymm ((le_max_left _ _).trans small) (abs_nonneg (e₁ q)))
    have zero₂ := abs_eq_zero.mp (le_antisymm ((le_max_right _ _).trans small) (abs_nonneg (e₂ q)))
    exact miss ⟨loc q, inside q, Prod.ext (sub_eq_zero.mp zero₁) (sub_eq_zero.mp zero₂)⟩
  let g (q : Square) := (clip (q.1.val + 2 * e₁ q / D q),
                         clip (q.2.val + 2 * e₂ q / D q))
  have cg : Continuous g :=
    (clip_cont.comp ((continuous_subtype_val.comp continuous_fst).add
      ((continuous_const.mul c₁).div cD (fun q => (positive q).ne')))).prodMk
    (clip_cont.comp ((continuous_subtype_val.comp continuous_snd).add
      ((continuous_const.mul c₂).div cD (fun q => (positive q).ne'))))
  have boundary (q : Square) : (|(q.1 : ℝ)| = 1 → ((g q).1 : ℝ) = q.1) ∧
      (|(q.2 : ℝ)| = 1 → ((g q).2 : ℝ) = q.2) := by
    obtain ⟨xl,xu,yl,yu⟩ := face (loc q) (inside q)
    constructor
    · intro h
      apply preserves (positive q) h
      · intro lo; exact sub_nonpos.mpr (xl (by dsimp [loc,affine]; rw [lo]; ring))
      · intro hi; exact sub_nonneg.mpr (xu (by dsimp [loc,affine]; rw [hi]; ring))
    · intro h
      apply preserves (positive q) h
      · intro lo; exact sub_nonpos.mpr (yl (by dsimp [loc,affine]; rw [lo]; ring))
      · intro hi; exact sub_nonneg.mpr (yu (by dsimp [loc,affine]; rw [hi]; ring))
  obtain ⟨q, hx, hy⟩ := hits g cg boundary
  have bx := zero_cost (abs_le.mpr q.1.2) (positive q) hx
  have by' := zero_cost (abs_le.mpr q.2.2) (positive q) hy
  have hm : 2 * D q ≤ D q := by
    change 2 * max |e₁ q| |e₂ q| ≤ D q
    rcases le_total |e₁ q| |e₂ q| with h | h
    · rw [max_eq_right h]; exact by'
    · rw [max_eq_left h]; exact bx
  linarith only [positive q, hm]

/-- November's exact winding theorem discharges the planar topological input. -/
theorem miranda : Miranda₂ := by
  apply weak_faces_of_beam
  intro g cg faces
  apply YM.QCD.Sq.beam g cg
  intro q i
  cases i
  · exact (faces q).1
  · exact (faces q).2

end NovemberSquare

/-- Note 14's two-coordinate, arbitrary-depth shooting theorem. -/
theorem theoremS₂ : TheoremS₂ := shooting_of_miranda NovemberSquare.miranda

universe u

/-- The two-coordinate trajectory theorem under its original assembly hypotheses. -/
theorem corollaryS₂ : CorollaryS₂.{u} := corollary_of_miranda NovemberSquare.miranda

end L1October

#print axioms L1October.NovemberSquare.miranda
#print axioms L1October.theoremS₂
#print axioms L1October.corollaryS₂

import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
# The two-color coefficient of the linear fluctuation, Xu §5

The scalar argument is the real transfer along the displacement. Only
the unit-separation multiplier is inverted. A linear map on the transfer
patch includes the direction and any rescaling of the patch.
-/

noncomputable section
open Set
open scoped ContDiff ENat
namespace XuGap

def rootFactor (v : ℂ) (t : ℝ) : ℂ :=
  v * (Complex.exp ((↑(t/2) : ℂ) * Complex.I) +
    Complex.exp (-(↑(t/2) : ℂ) * Complex.I))

theorem root_cos (v : ℂ) (t : ℝ) :
    rootFactor v t = 2 * v * (Real.cos (t/2) : ℂ) := by
  rw [Complex.ofReal_cos]
  unfold rootFactor Complex.cos
  ring

theorem root_derivative (v ξ : ℂ) :
    rootFactor v 0 = 2 * v ∧ HasDerivAt (fun z : ℂ => z^2 - ξ) (rootFactor v 0) v := by
  have h : rootFactor v 0 = 2 * v := by simp [root_cos]
  refine ⟨h, ?_⟩
  rw [h]
  simpa using ((hasDerivAt_id' v).pow 2).sub_const ξ

theorem root_lower (v : ℂ) {t : ℝ} (ht : |t| ≤ 1) :
    7/4 * ‖v‖ ≤ ‖rootFactor v t‖ := by
  have h : 7/8 ≤ Real.cos (t/2) := by
    refine le_trans ?_ Real.one_sub_sq_div_two_le_cos
    have hs := (abs_le.mp ht)
    nlinarith [mul_nonneg (sub_nonneg.mpr hs.2) (sub_nonneg.mpr hs.1)]
  rw [root_cos, norm_mul, norm_mul, Complex.norm_real,
    Real.norm_of_nonneg (by linarith : 0 ≤ Real.cos (t/2))]
  have h2 : ‖(2:ℂ)‖ = 2 := by norm_num
  rw [h2]
  nlinarith [mul_le_mul_of_nonneg_left h (norm_nonneg v)]

theorem root_inverse {v : ℂ} (hv : v ≠ 0) {t : ℝ} (ht : |t| ≤ 1) :
    rootFactor v t ≠ 0 ∧ (rootFactor v t)⁻¹ * rootFactor v t = 1 ∧
      ‖(rootFactor v t)⁻¹‖ ≤ (7/4 * ‖v‖)⁻¹ := by
  have hp : 0 < 7/4 * ‖v‖ := by positivity
  have h := root_lower v ht
  have hn := norm_pos_iff.mp (hp.trans_le h)
  refine ⟨hn,inv_mul_cancel₀ hn,?_⟩
  rw [norm_inv]
  simpa only [one_div] using one_div_le_one_div_of_le hp h

theorem root_smooth {v : ℂ} (hv : v ≠ 0) {t : ℝ} (ht : |t| ≤ 1) :
    ContDiffAt ℝ ∞ (fun s => (rootFactor v s)⁻¹) t := by
  refine ContDiffAt.inv (f := rootFactor v) ?_ (root_inverse hv ht).1
  rw [show rootFactor v = (fun s => 2 * v * (Real.cos (s/2) : ℂ)) from funext (root_cos v)]
  exact contDiffAt_const.mul (Complex.ofRealCLM.contDiff.contDiffAt.comp t
    ((contDiffAt_id.div_const (2:ℝ)).cos))

theorem inverse_derivatives {v : ℂ} (hv : v ≠ 0) (j : ℕ) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ t : ℝ, |t| ≤ 1 →
      ‖iteratedFDeriv ℝ j (fun s => (rootFactor v s)⁻¹) t‖ ≤ C := by
  let f := fun s => (rootFactor v s)⁻¹
  have h : ContinuousOn (iteratedFDeriv ℝ j f) (Icc (-1:ℝ) 1) := by
    intro t ht
    have hh := root_smooth hv (abs_le.mpr ht)
    have hj : (0 : WithTop ℕ∞) + j ≤ ∞ := by
      rw [zero_add]
      exact WithTop.coe_le_coe.mpr (le_top : (j : ℕ∞) ≤ ⊤)
    exact (hh.iteratedFDeriv_right hj).continuousAt.continuousWithinAt
  obtain ⟨C,hC⟩ := isCompact_Icc.exists_bound_of_continuousOn h
  refine ⟨C, (norm_nonneg _).trans (hC 0 (by simp)), fun t ht => hC _ (abs_le.mp ht)⟩

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem inverse_patch {v : ℂ} (hv : v ≠ 0) (j : ℕ) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ (w : E →L[ℝ] ℝ) (k : E), |w k| < 1 →
      ‖iteratedFDeriv ℝ j (fun p => (rootFactor v (w p))⁻¹) k‖ ≤ C * ‖w‖^j := by
  obtain ⟨C,hC,hb⟩ := inverse_derivatives hv j
  refine ⟨C,hC,?_⟩
  intro w k hk
  let f := fun s => (rootFactor v s)⁻¹
  let s := Ioo (-1:ℝ) 1
  have hs : IsOpen s := isOpen_Ioo
  have hd : ContDiffOn ℝ ∞ f s := fun t ht =>
    (root_smooth hv (abs_lt.mpr ht).le).contDiffWithinAt
  have hw := hs.preimage w.continuous
  have hx : w k ∈ s := abs_lt.mp hk
  have hx' : k ∈ w ⁻¹' s := hx
  have he := w.iteratedFDerivWithin_comp_right hd hs.uniqueDiffOn hw.uniqueDiffOn hx
    (i := j) (WithTop.coe_le_coe.mpr (le_top : (j : ℕ∞) ≤ ⊤))
  rw [iteratedFDerivWithin_of_isOpen j hw hx', iteratedFDerivWithin_of_isOpen j hs hx] at he
  change ‖iteratedFDeriv ℝ j (f ∘ w) k‖ ≤ _
  rw [he]
  refine (ContinuousMultilinearMap.norm_compContinuousLinearMap_le _ _).trans ?_
  simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin]
  exact mul_le_mul_of_nonneg_right (hb (w k) hk.le) (by positivity)

/-- The linear terms of the two-site split on a transfer, before inversion. -/
theorem two_site_phases {V : Type*} [AddCommGroup V] [Module ℂ V] (v : ℂ) (r t : ℝ)
    (a : V) :
    v • (Complex.exp ((↑(r*t/2) : ℂ) * Complex.I) • a +
      Complex.exp (-(↑(r*t/2) : ℂ) * Complex.I) • a) =
      (2 * v * (Real.cos (r*t/2) : ℂ)) • a := by
  rw [← root_cos, rootFactor, mul_smul, add_smul]

/-- The domain of inversion is independent of the endpoint distance. -/
theorem root_extract {V : Type*} [AddCommGroup V] [Module ℂ V] {v : ℂ}
    (hv : v ≠ 0) {w : E →L[ℝ] ℝ} (hw : ‖w‖ ≤ 1) {k : E} (hk : ‖k‖ ≤ 1)
    (a T : V) (h : rootFactor v (w k) • a = T) : a = (rootFactor v (w k))⁻¹ • T := by
  have hkw : |w k| ≤ 1 := by
    rw [← Real.norm_eq_abs]
    exact (w.le_opNorm k).trans ((mul_le_mul hw hk (norm_nonneg _) zero_le_one).trans
      (by norm_num))
  rw [← h, ← mul_smul, (root_inverse hv hkw).2.1, one_smul]

#print axioms XuGap.two_site_phases
#print axioms XuGap.root_extract
#print axioms XuGap.root_cos
#print axioms XuGap.root_derivative
#print axioms XuGap.root_lower
#print axioms XuGap.root_inverse
#print axioms XuGap.root_smooth
#print axioms XuGap.inverse_derivatives
#print axioms XuGap.inverse_patch

end XuGap

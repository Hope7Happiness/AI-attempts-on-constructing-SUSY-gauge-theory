import Shooting
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! # A conditional physical calibration at one trial

The inputs are measured rows. Constructing them from the signed Wilson law
and verifying the response estimates are scientific suppliers. Products in
the determinants are products of individually integrated rows. -/

set_option autoImplicit false
noncomputable section
namespace L1Shooting.Physical

abbrev Pair := ℝ × ℝ

/-- Oriented determinant of two columns of projected amplitudes. -/
def det (a b : Pair) : ℝ := a.1 * b.2 - a.2 * b.1

/-- At a single regulator/history, these are the two projections of each
complete unnormalized source column. In the physical dictionary c uses χ,
tau uses the divergence of T and d uses the crossed centered derivatives
of c. The S divergence column is d − 2 tau. -/
structure WardRows where
  c : Pair
  tau : Pair
  d : Pair

namespace WardRows

def W (a : WardRows) : ℝ := det a.c a.d
def delta (a : WardRows) : ℝ := det a.c a.tau
def P (a : WardRows) : ℝ := det a.tau a.d
def auxiliary (a : WardRows) : ℝ := 2 * a.P / a.W
def mass (a : WardRows) : ℝ := a.P / a.delta
def mixing (a : WardRows) : ℝ := 2 - a.W / a.delta

/-- Signed residual with a reference mixing b and mass m in the original units. -/
def referenceRow (a : WardRows) (b m : ℝ) : Pair :=
  (a.d.1 + m * a.c.1 - b * a.tau.1, a.d.2 + m * a.c.2 - b * a.tau.2)

theorem det_c_reference (a : WardRows) (b m : ℝ) :
    det a.c (a.referenceRow b m) = a.W - b * a.delta := by
  unfold det referenceRow W delta det
  ring

theorem det_tau_reference (a : WardRows) (b m : ℝ) :
    det a.tau (a.referenceRow b m) = a.P - m * a.delta := by
  unfold det referenceRow P delta det
  ring

theorem auxiliary_zero_iff (a : WardRows) (hw : a.W ≠ 0) :
    a.auxiliary = 0 ↔ a.P = 0 := by
  simp [auxiliary, hw]

theorem mass_zero_iff (a : WardRows) (hd : a.delta ≠ 0) :
    a.mass = 0 ↔ a.P = 0 := by
  simp [mass, hd]

/-- Cramer's rule in the original sign convention s + A tau + m c = 0. -/
theorem fitted_rows (a : WardRows) (hd : a.delta ≠ 0) :
    (a.d.1 - 2 * a.tau.1) + a.mixing * a.tau.1 + a.mass * a.c.1 = 0 ∧
    (a.d.2 - 2 * a.tau.2) + a.mixing * a.tau.2 + a.mass * a.c.2 = 0 := by
  constructor <;> unfold mass mixing <;> field_simp [hd] <;>
    unfold W delta P det <;> ring

/-- Convert a W-relative chart guard into a positive determinant and an
absolute residual budget H ≤ s δ. This sufficient oriented chart uses b>0. -/
private theorem relative_budget (a : WardRows) {b C s H : ℝ}
    (hw : 0 < a.W) (hb : 0 < b) (hc : C < 1) (hs : 0 ≤ s)
    (hchart : |a.W - b * a.delta| ≤ C * a.W)
    (hbudget : b * H ≤ s * ((1 - C) * a.W)) :
    0 < a.delta ∧ H ≤ s * a.delta := by
  have hbound : (1 - C) * a.W ≤ b * a.delta := by
    linarith [(abs_le.mp hchart).2]
  have hpos := mul_pos (sub_pos.mpr hc) hw
  have hd : 0 < a.delta := pos_of_mul_pos_right (hpos.trans_le hbound) hb.le
  have hscaled := hbudget.trans (mul_le_mul_of_nonneg_left hbound hs)
  have hcost : H ≤ s * a.delta := by
    apply (mul_le_mul_iff_right₀ hb).mp
    calc
      b * H ≤ s * (b * a.delta) := hscaled
      _ = b * (s * a.delta) := by ring
  exact ⟨hd, hcost⟩

/-- Division-free sufficient lower-face test. In applications C bounds
|det(c,r)|/W, H bounds |det(tau,r)|, r = d + m c − b tau. -/
theorem lower_face_of_relative_rows (a : WardRows) (b m C s H : ℝ)
    (hw : 0 < a.W) (hb : 0 < b) (hc : C < 1) (hs : 0 ≤ s)
    (hchart : |det a.c (a.referenceRow b m)| ≤ C * a.W)
    (herror : |det a.tau (a.referenceRow b m)| ≤ H)
    (hbudget : b * H ≤ s * ((1 - C) * a.W)) (hm : m ≤ -s) :
    0 < a.delta ∧ a.auxiliary ≤ 0 := by
  rw [a.det_c_reference] at hchart
  rw [a.det_tau_reference] at herror
  obtain ⟨hd, hcost⟩ := relative_budget a hw hb hc hs hchart hbudget
  have hp : a.P ≤ 0 := by
    linarith [(abs_le.mp herror).2, mul_le_mul_of_nonneg_right hm hd.le]
  exact ⟨hd, div_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonneg_of_nonpos (by norm_num) hp) hw.le⟩

theorem upper_face_of_relative_rows (a : WardRows) (b m C s H : ℝ)
    (hw : 0 < a.W) (hb : 0 < b) (hc : C < 1) (hs : 0 ≤ s)
    (hchart : |det a.c (a.referenceRow b m)| ≤ C * a.W)
    (herror : |det a.tau (a.referenceRow b m)| ≤ H)
    (hbudget : b * H ≤ s * ((1 - C) * a.W)) (hm : s ≤ m) :
    0 < a.delta ∧ 0 ≤ a.auxiliary := by
  rw [a.det_c_reference] at hchart
  rw [a.det_tau_reference] at herror
  obtain ⟨hd, hcost⟩ := relative_budget a hw hb hc hs hchart hbudget
  have hp : 0 ≤ a.P := by
    linarith [(abs_le.mp herror).1, mul_le_mul_of_nonneg_right hm hd.le]
  exact ⟨hd, div_nonneg (mul_nonneg (by norm_num) hp) hw.le⟩
end WardRows

/-- One family assigns the *whole* blocked history to each (β,m).
Gauge, signed partition and Ward readouts have that same domain. -/
structure Calibration (History : Type*) where
  atTrial : Pair → History
  stiffness : History → ℝ
  target : ℝ
  partition : History → ℝ
  rows : History → WardRows

namespace Calibration
variable {History : Type*}

def gauge (D : Calibration History) (p : Pair) : ℝ := D.stiffness (D.atTrial p) - D.target
def ward (D : Calibration History) (p : Pair) : ℝ := (D.rows (D.atTrial p)).auxiliary
def PhysicalZero (D : Calibration History) (B : Box) (p : Pair) : Prop :=
  p ∈ B.carrier ∧ D.stiffness (D.atTrial p) = D.target ∧
    0 < D.partition (D.atTrial p) ∧ 0 < (D.rows (D.atTrial p)).W ∧
    (D.rows (D.atTrial p)).delta ≠ 0 ∧ (D.rows (D.atTrial p)).mass = 0

/-- Chart identification at one trial, including singular-candidate exclusion. -/
theorem physicalZero_iff (D : Calibration History) (B : Box) (p : Pair)
    (hadmit : p ∈ B.carrier → 0 < D.partition (D.atTrial p) ∧ 0 < (D.rows (D.atTrial p)).W)
    (hregular : p ∈ B.carrier → D.gauge p = 0 → D.ward p = 0 →
      (D.rows (D.atTrial p)).delta ≠ 0) :
    D.PhysicalZero B p ↔ p ∈ B.carrier ∧ D.gauge p = 0 ∧ D.ward p = 0 := by
  constructor
  · rintro ⟨hp, hg, _, hw, hd, hm⟩
    exact ⟨hp, sub_eq_zero.mpr hg, ((D.rows (D.atTrial p)).auxiliary_zero_iff hw.ne').mpr
      (((D.rows (D.atTrial p)).mass_zero_iff hd).mp hm)⟩
  · rintro ⟨hp, hg, hf⟩
    obtain ⟨hz, hw⟩ := hadmit hp
    have hd := hregular hp hg hf
    have hP := ((D.rows (D.atTrial p)).auxiliary_zero_iff hw.ne').mp hf
    exact ⟨hp, sub_eq_zero.mp hg, hz, hw, hd, ((D.rows (D.atTrial p)).mass_zero_iff hd).mpr hP⟩

/-- For existence alone, signs of the Ward residual on the gauge graph's
two mass endpoints suffice. No Ward own-gain or crossed budget is assumed. -/
theorem exists_physicalZero_on_graph (D : Calibration History) (B : Box)
    {μ₁ ε₁₂ : ℝ} (h : FirstRow B μ₁ ε₁₂ D.gauge) (hc : ContinuousOn D.ward B.carrier)
    (lo : ∀ x ∈ Set.Icc B.xl B.xu, D.gauge (x, B.yl) = 0 → D.ward (x, B.yl) ≤ 0)
    (hi : ∀ x ∈ Set.Icc B.xl B.xu, D.gauge (x, B.yu) = 0 → 0 ≤ D.ward (x, B.yu))
    (hadmit : ∀ p ∈ B.carrier, 0 < D.partition (D.atTrial p) ∧ 0 < (D.rows (D.atTrial p)).W)
    (hregular : ∀ p ∈ B.carrier, D.gauge p = 0 → D.ward p = 0 →
      (D.rows (D.atTrial p)).delta ≠ 0) :
    ∃ p, D.PhysicalZero B p := by
  obtain ⟨p, hp, hg, hf⟩ := h.exists_root_on_graph D.ward hc lo hi
  exact ⟨p, (D.physicalZero_iff B p (hadmit p) (hregular p)).mpr ⟨hp, hg, hf⟩⟩

/-- The determinant guard is only required at simultaneous candidate zeros.
No positivity of delta, injectivity of atTrial, or claim of a physical
realization of the supplied data is built into the result. -/
theorem existsUnique_physicalZero (D : Calibration History) (B : Box)
    {μ₁ μ₂ ε₁₂ ε₂₁ : ℝ} (h : Bounds B μ₁ μ₂ ε₁₂ ε₂₁ D.gauge D.ward)
    (hK : ε₁₂ * ε₂₁ < μ₁ * μ₂)
    (hadmit : ∀ p ∈ B.carrier, 0 < D.partition (D.atTrial p) ∧ 0 < (D.rows (D.atTrial p)).W)
    (hregular : ∀ p ∈ B.carrier, D.gauge p = 0 → D.ward p = 0 →
      (D.rows (D.atTrial p)).delta ≠ 0) :
    ∃! p, D.PhysicalZero B p := by
  obtain ⟨p, hp, unique⟩ := h.existsUnique_root hK
  exact ⟨p, (D.physicalZero_iff B p (hadmit p) (hregular p)).mpr hp,
    fun q hq => unique q ((D.physicalZero_iff B q (hadmit q) (hregular q)).mp hq)⟩
end Calibration
end L1Shooting.Physical

#print axioms L1Shooting.Physical.WardRows.det_c_reference
#print axioms L1Shooting.Physical.WardRows.det_tau_reference
#print axioms L1Shooting.Physical.WardRows.fitted_rows
#print axioms L1Shooting.Physical.WardRows.lower_face_of_relative_rows
#print axioms L1Shooting.Physical.WardRows.upper_face_of_relative_rows
#print axioms L1Shooting.Physical.Calibration.physicalZero_iff
#print axioms L1Shooting.Physical.Calibration.exists_physicalZero_on_graph
#print axioms L1Shooting.Physical.Calibration.existsUnique_physicalZero

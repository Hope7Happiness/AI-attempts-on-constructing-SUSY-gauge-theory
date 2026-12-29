import ScatterCriterion
import FieldApplication

/-!
# A smooth periodic window equal to one on any prescribed short chart
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
open MeasureTheory Filter Topology
open XuGap.ActualFiniteSU2OverlapU01 (SU2 Mat2 fundamental traceReal collar cutoffBump gaugeHaar
  linkMeasure plaquetteWeight)
open XuGap.ActualU1GaugeAdmissionU01 (fund_mul fund_inv fund_unitaryL fund_norm_one fundamental_chord_sq)
open XuGap.NativePTransitions947 (Mat)
open TopologicalSpace
open scoped CompactlySupported
variable {n : ℕ} [NeZero n] {β C : ℝ} {A : Config n}
open XuGap.ActualFiniteSU2OverlapU01 (Link)
variable {M : ℕ} {ρ : ℝ} {U : Config n}
variable {S : MagneticScales} {b : Micro S} {p : PatchChoice}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
local instance (n : ℕ) : IsProbabilityMeasure (linkMeasure n) := by unfold linkMeasure; infer_instance
open XuGap.MagneticMixedDerivatives947 (MagCoord)
variable {f g : MagCoord → ℝ} {K : ℕ}
variable {h : C(UnitBox,ℝ)} {r : ℝ}
variable {Y : Boxes S} {l : ℕ → ℕ}
variable {I : Type*} {w : I → C(UnitBox,ℝ)} {a : ∀ i, 0 ≤ w i}
variable (L : CutLimits Y l a) (i : I) (m : ℕ)
variable {χ : MagCoord → ℝ}
open scoped ContDiff
open Real
variable {z : MagCoord} {R : ℝ}

def chartWindow (ρ R : ℝ) (z y : MagCoord) :=
  ∏ i : Fin 4, smoothTransition ((cos ((y i - z i)*(2*π)) - cos (R*(2*π))) /
    (cos (ρ*(2*π)) - cos (R*(2*π))))

theorem plateau_smooth (ρ R : ℝ) (z : MagCoord) : ContDiff ℝ ∞ (chartWindow ρ R z) := by
  exact contDiff_prod fun i _ => smoothTransition.contDiff.comp
    (((Real.contDiff_cos.comp (((contDiff_apply ℝ ℝ i).sub contDiff_const).mul
      contDiff_const)).sub contDiff_const).div_const _)

theorem plateau_periodic (ρ R : ℝ) (z : MagCoord) : isPeriodic (chartWindow ρ R z) := by
  intro y k
  refine prod_congr rfl fun i _ => ?_
  rw [shiftedPoint,show (y i + ↑(k i)-z i)*(2*π) =
    (y i-z i)*(2*π) + ↑(k i)*(2*π) by ring,cos_add_int_mul_two_pi]

theorem window_nonneg (ρ R : ℝ) (z : MagCoord) : 0 ≤ chartWindow ρ R z :=
  fun _ => prod_nonneg fun _ _ => smoothTransition.nonneg _

theorem chart_cos (a : 0 ≤ ρ) (b : ρ < R) (d : R < 1/2) :
    cos (R*(2*π)) < cos (ρ*(2*π)) := by
  have p := a.trans_lt b
  exact strictAntiOn_cos
    (show ρ*(2*π) ∈ Set.Icc 0 π from ⟨by positivity,by nlinarith [pi_pos]⟩)
    (show R*(2*π) ∈ Set.Icc 0 π from ⟨by positivity,by nlinarith [pi_pos]⟩)
    (mul_lt_mul_of_pos_right b (by positivity))

theorem chart_lower {s : ℝ} (d : ρ < 1/2) (k : ℤ) (h : |s-(k:ℝ)| ≤ ρ) :
    cos (ρ*(2*π)) ≤ cos (s*(2*π)) := by
  have p := (abs_nonneg _).trans h
  have e : cos (|s-(k:ℝ)| *(2*π)) = cos (s*(2*π)) := by
    rw [←show |(s-(k:ℝ))*(2*π)| = |s-(k:ℝ)| *(2*π) by rw [abs_mul,abs_of_pos (by positivity : 0 < 2*π)],cos_abs,sub_mul,cos_sub_int_mul_two_pi]
  rw [←e]
  exact strictAntiOn_cos.antitoneOn
    (show |s-(k:ℝ)| *(2*π) ∈ Set.Icc 0 π from ⟨by positivity,by nlinarith [pi_pos]⟩)
    (show ρ*(2*π) ∈ Set.Icc 0 π from ⟨by positivity,by nlinarith [pi_pos]⟩)
    (mul_le_mul_of_nonneg_right h (by positivity))

theorem window_full (a : 0 < ρ) (b : ρ < R) (d : R < 1/2) {y : MagCoord}
    {k : Fin 4 → ℤ} (u : liftBox ρ z y k) : chartWindow ρ R z y = 1 := by
  apply prod_eq_one
  intro i _
  exact smoothTransition.one_of_one_le ((one_le_div₀ (sub_pos.mpr (chart_cos a.le b d))).mpr
    (sub_le_sub (chart_lower (b.trans d) (k i) (u i)) le_rfl))

theorem window_support (a : 0 < ρ) (b : ρ < R) (d : R < 1/2) :
    tsupport (chartWindow ρ R z) ⊆ tsupport (cellBump R z) := by
  apply closure_mono
  intro y e
  refine prod_ne_zero_iff.mpr fun i hi => ?_
  have t := prod_ne_zero_iff.mp (show chartWindow ρ R z y ≠ 0 from e) i hi
  have p := sub_pos.mpr (chart_cos a.le b d)
  refine (smoothTransition.pos_of_pos ?_).ne'
  by_contra! q
  exact t (smoothTransition.zero_of_nonpos (div_nonpos_of_nonpos_of_nonneg q p.le))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.plateau_smooth
#print axioms XuGap.MagneticGrid.plateau_periodic
#print axioms XuGap.MagneticGrid.window_nonneg
#print axioms XuGap.MagneticGrid.chart_cos
#print axioms XuGap.MagneticGrid.chart_lower
#print axioms XuGap.MagneticGrid.window_full
#print axioms XuGap.MagneticGrid.window_support

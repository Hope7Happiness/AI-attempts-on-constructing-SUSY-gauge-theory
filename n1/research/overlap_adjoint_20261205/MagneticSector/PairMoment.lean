import PairSpread

/-!
# Integrated displacement and the one-site variance in the pure sector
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

def differenceSq (h : C(UnitBox,ℝ)) : C(PairBox,ℝ) :=
  ⟨fun z => (h z.1 - h z.2)^2,
    ((h.continuous.comp continuous_fst).sub (h.continuous.comp continuous_snd)).pow 2⟩

def sampleBox (n : ℕ) (h : C(UnitBox,ℝ)) (i : Site n) := h (location (i,0))

def meanVariance (b : Micro S) (h : C(UnitBox,ℝ)) : ℝ :=
  (fourIntegral b)⁻¹ * ∫ U, varianceDensity b (sampleBox b.side h) U ∂linkMeasure b.side

theorem integrate_spread (b : Micro S) (h : C(UnitBox,ℝ)) :
    (∫ U, spreadDensity b (sampleBox b.side h) U ∂linkMeasure b.side) =
      cellEval b (differenceSq h) := by
  simp_rw [spread_expand]
  exact integrate_cells b (fun i j => (h (location i) - h (location j))^2)

theorem mean_nonneg (b : Micro S) (h : C(UnitBox,ℝ)) : 0 ≤ meanVariance b h :=
  mul_nonneg (inv_nonneg.mpr (four_integral_nonneg _)) (integral_nonneg fun _ =>
    mul_nonneg (gauge_positive _ _) (variance_positive _ _))

theorem mean_spread_bounds (b : Micro S) (h : C(UnitBox,ℝ)) :
    2 * meanVariance b h ≤ (sectorLaw b).val (differenceSq h) ∧
    (sectorLaw b).val (differenceSq h) ≤ 4 * meanVariance b h := by
  let f := sampleBox b.side h
  have a := variance_integrable b f
  have p := spread_integrable b f
  have x := integral_mono (a.const_mul 2) p (fun U => (spread_bounds b f U).1)
  have y := integral_mono p (a.const_mul 4) (fun U => (spread_bounds b f U).2)
  rw [integral_const_mul,show f = sampleBox b.side h from rfl,integrate_spread] at x y
  have g : 0 ≤ (fourIntegral b)⁻¹ := inv_nonneg.mpr (four_integral_nonneg _)
  change 2 * ((fourIntegral b)⁻¹ * _) ≤ (fourIntegral b)⁻¹ * cellEval b (differenceSq h) ∧
    (fourIntegral b)⁻¹ * cellEval b (differenceSq h) ≤ 4 * ((fourIntegral b)⁻¹ * _)
  rw [mul_left_comm 2,mul_left_comm 4]
  exact ⟨mul_le_mul_of_nonneg_left x g,mul_le_mul_of_nonneg_left y g⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.integrate_spread
#print axioms XuGap.MagneticGrid.mean_nonneg
#print axioms XuGap.MagneticGrid.mean_spread_bounds

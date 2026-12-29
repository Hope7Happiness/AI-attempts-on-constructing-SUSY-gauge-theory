import WideHaar

/-!
# Two Haar patch integrals in the original unrenormalized gauge law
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
open scoped Matrix.L2OpNorm
variable {n : ℕ} [NeZero n] {β C : ℝ} {A : Config n}
open XuGap.ActualFiniteSU2OverlapU01 (Link)
variable {M : ℕ} {ρ : ℝ} {U : Config n}
variable {S : MagneticScales} {b : Micro S} {p : PatchChoice}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
local instance (n : ℕ) : IsProbabilityMeasure (linkMeasure n) := by unfold linkMeasure; infer_instance

def sectorFloor (M n : ℕ) (β C v : ℝ) :=
  fineVolume M n * (gaugeFloor n β (C+4*(M:ℝ)⁻¹*n) * v)

theorem sector_pos (m : 0 < M) {v : ℝ} (a : 0 < v) :
    0 < sectorFloor M n β C v :=
  mul_pos (fine_volume_pos m) (mul_pos (gaugeFloor_pos _ _ _) a)

theorem sector_integral (m : 0 < M) (v : ℝ) (a : 0 ≤ v) (y : Column b)
    (V : Config b.side) (u : chartSide V C)
    (g : (C+4*(M:ℝ)⁻¹*b.side)*(b.side:ℝ)⁻¹^2 ≤ 1/960)
    (z : ∀ A ∈ patch V ((M:ℝ)⁻¹/b.side), twistedGauge b.β A ≠ 0 → v ≤ y.test A) :
    sectorFloor M b.side b.β C v ≤ y.integral := by
  have e := gaugeFloor_pos b.side b.β (C+4*(M:ℝ)⁻¹*b.side)
  refine (mul_le_mul_of_nonneg_right (ball_volume m V) (mul_nonneg e.le a)).trans
    (patch_integral _ _ _ _ (density_integrable y) (density_nonneg y) ?_)
  intro A h
  have q := gauge_margin b.nonneg g (expanded_chart u h)
  have t := e.trans_le q
  exact mul_le_mul q (z A h t.ne') a t.le

theorem vacuum_integral (m : 0 < M)
    (g : (0+4*(M:ℝ)⁻¹*b.side)*(b.side:ℝ)⁻¹^2 ≤ 1/960)
    (t : flatLate (meshCost 0 (M:ℝ)⁻¹ b.side) vacuumPath b.side) :
    sectorFloor M b.side b.β 0 (emptyFloor b.side) ≤ b.vac.integral :=
  sector_integral m _ (empty_floor_pos _).le b.vac 1 (flat_chart _) g
    (fun _ h e => flat_ball (by positivity) e h t)

theorem marked_integral (m : 0 < M)
    (g : (chartPrice p.s+4*(M:ℝ)⁻¹*b.side)*(b.side:ℝ)⁻¹^2 ≤ 1/960)
    (t : wideTime p.s (meshCost (chartPrice p.s) (M:ℝ)⁻¹ b.side) b.side (3^p.j)) :
    sectorFloor M b.side b.β (chartPrice p.s) (markedFloor p b.side b.mass) ≤
      (b.pair (3^p.j)).integral :=
  sector_integral m _ (marked_floor_pos p _ (micro_mass b).2).le (b.pair (3^p.j))
    (reference p.s.ε b.side) (reference_chart p.s _) g
    (fun _ h e => marked_ball p (by positivity) e h t b.mass)

theorem vacuum_upper (b : Micro S) : b.vac.integral ≤ (Real.exp b.β)^(6*b.side^4) := by
  have a (U : Config b.side) : b.vac.density U ≤ (Real.exp b.β)^(6*b.side^4) :=
    (density_bound b.vac U).trans_eq (mul_one _)
  simpa only [integral_const,measureReal_univ_eq_one,one_smul] using
    integral_mono (density_integrable b.vac) (integrable_const _) a

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.sector_pos
#print axioms XuGap.MagneticGrid.sector_integral
#print axioms XuGap.MagneticGrid.vacuum_integral
#print axioms XuGap.MagneticGrid.marked_integral
#print axioms XuGap.MagneticGrid.vacuum_upper

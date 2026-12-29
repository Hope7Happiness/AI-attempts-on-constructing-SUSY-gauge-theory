import ScatterGauge

/-!
# Measure separation by all eight real circle components on the periodic cube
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

def circles (x : UnitBox) (i : Fin 4) (j : Bool) := circleMode i j x

def pairDistance (z : PairBox) := dist (circles z.1) (circles z.2)

def circleSites (n : ℕ) (i : Site n) := circles (location (i,0))

theorem circles_continuous : Continuous circles :=
  continuous_pi fun i => continuous_pi fun j => (circleMode i j).continuous

theorem distance_continuous : Continuous pairDistance :=
  (circles_continuous.comp continuous_fst).dist (circles_continuous.comp continuous_snd)

theorem distance_positive (z : PairBox) :
    0 < pairDistance z ↔ z ∈ distinctSites := by
  change 0 < dist (circles z.1) (circles z.2) ↔ z.1.val - z.2.val ∉ periods
  rw [dist_pos,same_modes]
  exact not_congr (show circles z.1 = circles z.2 ↔ _ from
    ⟨fun t i s => congrFun (congrFun t i) s,fun t => funext fun i => funext (t i)⟩)

def sliceValue (r : ℝ) (z : PairBox) := if r < pairDistance z then (1:ℝ) else 0

omit [NeZero n] in
theorem sampled_cut (i j : RootColor n) (r : ℝ) :
    sliceValue r (location i,location j) = farEnd (circleSites n) r i.1 j.1 := rfl

theorem slice_bounds (r : ℝ) (z : PairBox) : 0 ≤ sliceValue r z ∧ sliceValue r z ≤ 1 := by
  unfold sliceValue
  split <;> norm_num

theorem slice_sym (r : ℝ) (z : PairBox) : sliceValue r z.swap = sliceValue r z := by
  simp only [sliceValue,pairDistance,Prod.fst_swap,Prod.snd_swap,dist_comm (circles z.2)]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.circles_continuous
#print axioms XuGap.MagneticGrid.distance_continuous
#print axioms XuGap.MagneticGrid.distance_positive
#print axioms XuGap.MagneticGrid.sampled_cut
#print axioms XuGap.MagneticGrid.slice_bounds
#print axioms XuGap.MagneticGrid.slice_sym

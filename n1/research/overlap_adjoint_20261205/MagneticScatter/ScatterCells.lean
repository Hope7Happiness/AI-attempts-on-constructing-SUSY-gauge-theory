import ScatterBracket

/-!
# Positive interpolation transfers both relative and additive center errors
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
open scoped ContDiff
variable {ι : Type*} {s : Filter ι} {D : ι → Micro S} {ξ : ℂ}
open Metric
variable {x δ : ℕ → ℝ}
variable {k : ℕ → MagCoord × MagCoord → ℂ}
variable {z₀ : MagCoord × MagCoord}
variable {m : ℕ}

def cellReading (b : Micro S) (m : ℕ) (i j : FlatSite (m+3)) :=
  testPair b (meshCell (m+3) (meshPoint i)) (meshCell (m+3) (meshPoint j))

def cellPrices (b : Micro S) {m : ℕ} (a c : FlatSite (m+3) → ℝ) (u v : ℝ) :=
  ∀ i j, a i ≠ 0 → c j ≠ 0 →
    u * cellVolume S (m+3)^2 ≤ cellReading b m i j ∧
      cellReading b m i j ≤ v * cellVolume S (m+3)^2

theorem interpolated_volume (S : MagneticScales) (a c : FlatSite (m+3) → ℝ) (u : ℝ) :
    u * profileValue S (interpolate a) (interpolate c) =
    ∑ i, ∑ j, a i*c j*(u * cellVolume S (m+3)^2) := by
  have e : 2 < m+3 := by omega
  simp only [profileValue,interpolate_mass e,sum_mul]
  simp only [mul_sum]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  ring

theorem interpolate_prices {a c : FlatSite (m+3) → ℝ} {u v : ℝ}
    (p : 0 ≤ a) (q : 0 ≤ c) (h : cellPrices b a c u v) :
    u * profileValue S (interpolate a) (interpolate c) ≤
      testPair b (interpolate a) (interpolate c) ∧
    testPair b (interpolate a) (interpolate c) ≤ v * profileValue S (interpolate a) (interpolate c) := by
  have t (i j : FlatSite (m+3)) :
      a i*c j*(u * cellVolume S (m+3)^2) ≤ a i*c j*cellReading b m i j ∧
      a i*c j*cellReading b m i j ≤ a i*c j*(v * cellVolume S (m+3)^2) := by
    by_cases s : a i = 0
    · simp [s]
    by_cases r : c j = 0
    · simp [r]
    have k : 0 ≤ a i * c j := mul_nonneg (p i) (q j)
    exact ⟨mul_le_mul_of_nonneg_left (h i j s r).1 k,mul_le_mul_of_nonneg_left (h i j s r).2 k⟩
  rw [interpolated_volume,interpolated_volume,test_weighted]
  exact ⟨sum_le_sum fun i _ => sum_le_sum fun j _ => (t i j).1,
    sum_le_sum fun i _ => sum_le_sum fun j _ => (t i j).2⟩

theorem test_between (U : Sampler f) (V : Sampler g) (pf : isPeriodic f) (pg : isPeriodic g)
    (hf : 0 ≤ f) (hg : 0 ≤ g) {u v : ℝ}
    (h : ∀ B : Bool, cellPrices b (m:=m) (U.coeff B) (V.coeff B) u v) :
    u * sampledMass S U V false m ≤ testPair b f g ∧
      testPair b f g ≤ v * sampledMass S U V true m := by
  have t (B : Bool) := interpolate_prices (fun i => hf _) (fun i => hg _) (h B)
  have q := sampled_bounds U V pf pg hf hg m b
  exact ⟨(t false).1.trans q.1,q.2.trans (t true).2⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.interpolated_volume
#print axioms XuGap.MagneticGrid.interpolate_prices
#print axioms XuGap.MagneticGrid.test_between

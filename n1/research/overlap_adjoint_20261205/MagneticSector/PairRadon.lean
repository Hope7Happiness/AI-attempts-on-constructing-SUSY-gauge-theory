import PairBallLaw

/-!
# The limiting positive array is a Borel measure on the fixed pair of boxes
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

variable {z : PairBall}

def pairFunctional (z : PairBall) : C_c(PairBox,ℝ) →ₗ[ℝ] ℝ where
  toFun h := z.val h.toContinuousMap
  map_add' f g := map_add z.val f.toContinuousMap g.toContinuousMap
  map_smul' c f := map_smul z.val c f.toContinuousMap

theorem functional_nonneg (p : lawfulPair z) (h : C_c(PairBox,ℝ)) (a : 0 ≤ h) :
    0 ≤ pairFunctional z h := p.1 _ (fun x => a x)

def pairMeasure (p : lawfulPair z) : Measure PairBox :=
  RealRMK.rieszMeasure (functional_nonneg p)

theorem pair_representation (p : lawfulPair z) (x : C(PairBox,ℝ)) :
    (∫ t, x t ∂pairMeasure p) = z.val x :=
  RealRMK.integral_rieszMeasure (functional_nonneg p) ⟨x,HasCompactSupport.of_compactSpace x⟩

theorem pair_finite (p : lawfulPair z) : IsFiniteMeasure (pairMeasure p) := by
  let f : C_c(PairBox,ℝ) := ⟨1,HasCompactSupport.of_compactSpace _⟩
  exact ⟨(RealRMK.rieszMeasure_le_of_eq_one (functional_nonneg p) (f:=f)
    (fun _ => zero_le_one) isCompact_univ (fun _ _ => rfl)).trans_lt ENNReal.ofReal_lt_top⟩

theorem measure_mass (p : lawfulPair z) :
    (pairMeasure p).real Set.univ = z.val 1 ∧ 0 ≤ z.val 1 ∧ z.val 1 ≤ 1 := by
  refine ⟨?_,p.1 _ zero_le_one,p.2.2⟩
  simpa only [ContinuousMap.one_apply,integral_const,smul_eq_mul,mul_one] using
    pair_representation p 1

theorem pair_probability (p : lawfulPair z) (a : z.val 1 = 1) :
    IsProbabilityMeasure (pairMeasure p) := by
  letI := pair_finite p
  have h := (measure_mass p).1.trans a
  exact ⟨(ENNReal.toReal_eq_one_iff _).mp h⟩

theorem measure_exchange (p : lawfulPair z) (x : C(PairBox,ℝ)) :
    (∫ t, x t.swap ∂pairMeasure p) = ∫ t, x t ∂pairMeasure p := by
  rw [pair_representation p,←p.2.1 x]
  exact pair_representation p (flipPair x)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.functional_nonneg
#print axioms XuGap.MagneticGrid.pair_representation
#print axioms XuGap.MagneticGrid.pair_finite
#print axioms XuGap.MagneticGrid.measure_mass
#print axioms XuGap.MagneticGrid.pair_probability
#print axioms XuGap.MagneticGrid.measure_exchange

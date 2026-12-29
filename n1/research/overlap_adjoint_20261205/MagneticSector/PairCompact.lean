import PairPartition

/-!
# Weak compactness on the entire continuous pair-test space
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

abbrev UnitBox := Set.Icc (0 : MagCoord) 1
abbrev PairBox := UnitBox × UnitBox
abbrev PairDual := WeakDual ℝ C(PairBox,ℝ)
abbrev PairBall := {z : PairDual // WeakDual.toNormedDual z ∈ Metric.closedBall 0 1}

theorem pair_compact : CompactSpace PairBall :=
  isCompact_iff_compactSpace.mp (WeakDual.isCompact_closedBall ℝ (0 : NormedSpace.Dual ℝ
    C(PairBox,ℝ)) 1)

theorem pair_countable : FirstCountableTopology PairBall := by
  letI := pair_compact
  obtain ⟨u,hu⟩ := exists_dense_seq C(PairBox,ℝ)
  let f : PairBall → ℕ → ℝ := fun z i => z.val (u i)
  have c : Continuous f := continuous_pi fun i =>
    (WeakDual.eval_continuous (𝕜:=ℝ) (u i)).comp continuous_subtype_val
  have a : Function.Injective f := by
    intro v w e
    apply Subtype.ext
    apply WeakDual.toNormedDual.injective
    apply ContinuousLinearMap.ext
    intro x
    have h := hu.equalizer (WeakDual.toNormedDual v.val).continuous
      (WeakDual.toNormedDual w.val).continuous e
    exact congrFun h x
  exact (c.isClosedEmbedding a).isEmbedding.firstCountableTopology

theorem pair_evaluation (h : C(PairBox,ℝ)) : Continuous (fun z : PairBall => z.val h) :=
  (WeakDual.eval_continuous (𝕜:=ℝ) h).comp continuous_subtype_val

theorem pair_functional_bound (z : PairBall) (h : C(PairBox,ℝ)) : |z.val h| ≤ ‖h‖ := by
  have a := z.prop
  rw [Metric.mem_closedBall,dist_zero_right] at a
  have b := (WeakDual.toNormedDual z.val).le_opNorm h
  rw [WeakDual.toNormedDual_apply,Real.norm_eq_abs] at b
  exact b.trans (mul_le_of_le_one_left (norm_nonneg _) a)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.pair_compact
#print axioms XuGap.MagneticGrid.pair_countable
#print axioms XuGap.MagneticGrid.pair_evaluation
#print axioms XuGap.MagneticGrid.pair_functional_bound

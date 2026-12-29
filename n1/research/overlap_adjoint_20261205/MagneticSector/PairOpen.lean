import PairDichotomy

/-!
# Separating any pair of distinct torus points by two smooth periodic bump functions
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
variable {Y : Boxes S} {l : ℕ → ℕ} (L : SectorLimits Y l)
open Metric
open scoped ContDiff
variable {x y : MagCoord}

def distinctSites := {z : PairBox | (z.1.val,z.2.val) ∈ offPeriods}

theorem distinct_open : IsOpen distinctSites :=
  period_open.preimage ((continuous_subtype_val.comp continuous_fst).prodMk
    (continuous_subtype_val.comp continuous_snd))

theorem lift_near {z : Fin 4 → ℤ} (h : liftBox ρ x y z) (p : 0 ≤ ρ) :
    dist (shiftedPoint y (-z)) x ≤ ρ := by
  rw [dist_pi_le_iff p]
  intro i
  rw [Real.dist_eq,shiftedPoint,Pi.neg_apply,Int.cast_neg,
    show y i + -(z i:ℝ) - x i = y i-x i-(z i:ℝ) by ring]
  exact h i

theorem distinct_lift (a d : Fin 4 → ℤ)
    (h : (shiftedPoint x a,shiftedPoint y d) ∈ offPeriods) :
    (x,y) ∈ offPeriods := by
  rintro ⟨z,hz⟩
  apply h
  refine ⟨z+a-d,?_⟩
  change (fun i => ((z+a-d) i:ℝ)) = shiftedPoint x a - shiftedPoint y d
  funext i
  have t : (z i:ℝ) = x i-y i := congrFun hz i
  simp only [Pi.sub_apply,Pi.add_apply,Int.cast_sub,Int.cast_add,shiftedPoint,t]
  ring

theorem distinct_bumps (h : (x,y) ∈ offPeriods) (s : 0 < ρ) :
    ∃ δ : ℝ, 0 < δ ∧ δ < ρ ∧ δ < 1/2 ∧
      tsupport (cellBump δ x) ×ˢ tsupport (cellBump δ y) ⊆ offPeriods := by
  obtain ⟨ε,a,b⟩ := Metric.isOpen_iff.mp period_open _ h
  obtain ⟨r,u,v⟩ := exists_between (lt_min a (lt_min s (by norm_num : (0:ℝ)<1/2)))
  have q := lt_min_iff.mp v
  obtain ⟨k,j⟩ := lt_min_iff.mp q.2
  refine ⟨r,u,k,j,?_⟩
  rintro ⟨w,t⟩ ⟨hw,ht⟩
  obtain ⟨i,c⟩ := cell_support u j hw
  obtain ⟨l,e⟩ := cell_support u j ht
  apply distinct_lift (-i) (-l)
  apply b
  rw [Metric.mem_ball,Prod.dist_eq]
  exact (max_le (lift_near c u.le) (lift_near e u.le)).trans_lt q.1

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.distinct_open
#print axioms XuGap.MagneticGrid.lift_near
#print axioms XuGap.MagneticGrid.distinct_lift
#print axioms XuGap.MagneticGrid.distinct_bumps

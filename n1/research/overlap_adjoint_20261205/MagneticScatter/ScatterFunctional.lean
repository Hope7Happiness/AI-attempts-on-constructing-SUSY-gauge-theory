import ScatterIntegral

/-!
# Continuous test readings of the separated array using the original denominator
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

def cutCells (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) : C(PairBox,ℝ) →ₗ[ℝ] ℝ where
  toFun v := cellSum b fun i j =>
    sliceWindow h r (location i,location j) * v (location i,location j)
  map_add' u v := by
    simp only [cellSum,ContinuousMap.add_apply,mul_add,add_mul,sum_add_distrib]
  map_smul' c v := by
    simp only [cellSum,ContinuousMap.smul_apply,smul_eq_mul,RingHom.id_apply,mul_sum]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring

def cutRead (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) :=
  (b.mass^2 / b.vac.integral) • cutCells b h r

theorem cut_read_eval (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) (v : C(PairBox,ℝ)) :
    cutRead b h r v = b.mass^2 / b.vac.integral * cellSum b (fun i j =>
      sliceWindow h r (location i,location j) * v (location i,location j)) := rfl

theorem cut_read_one (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) :
    cutRead b h r 1 = outsideMass b h r := by
  rw [cut_read_eval,outside_mass_eq,div_mul_eq_mul_div]
  simp only [ContinuousMap.one_apply,mul_one]

theorem cut_read_nonnegative (b : Micro S) (a : 0 ≤ h) (r : ℝ)
    {v : C(PairBox,ℝ)} (p : 0 ≤ v) : 0 ≤ cutRead b h r v :=
  mul_nonneg (div_nonneg (sq_nonneg _) (vac_nonneg _))
    (cellSum_pos _ _ fun _ _ => mul_nonneg (slice_positive a _ _) (p _))

theorem cut_read_mono (b : Micro S) (a : 0 ≤ h) (r : ℝ) {u v : C(PairBox,ℝ)}
    (p : u ≤ v) : cutRead b h r u ≤ cutRead b h r v := by
  have t := cut_read_nonnegative b a r (sub_nonneg.mpr p)
  rwa [map_sub,sub_nonneg] at t

theorem cut_read_bound (b : Micro S) (a : 0 ≤ h) (r : ℝ) (v : C(PairBox,ℝ)) :
    |cutRead b h r v| ≤ ‖v‖ * outsideMass b h r := by
  rw [←cut_read_one]
  have p : v ≤ ‖v‖ • (1:C(PairBox,ℝ)) := by
    intro z
    simpa using (Real.le_norm_self _).trans (v.norm_coe_le_norm z)
  have q : -v ≤ ‖v‖ • (1:C(PairBox,ℝ)) := by
    intro z
    simpa using (Real.le_norm_self _).trans ((-v).norm_coe_le_norm z)
  have t := cut_read_mono b a r p
  have u := cut_read_mono b a r q
  rw [map_smul,smul_eq_mul] at t
  rw [map_neg,map_smul,smul_eq_mul] at u
  exact abs_le.mpr ⟨neg_le.mp u,t⟩

theorem cut_read_sym (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) (v : C(PairBox,ℝ)) :
    cutRead b h r (flipPair v) = cutRead b h r v := by
  rw [cut_read_eval,cut_read_eval,cellSum,cellSum,sum_comm]
  apply congrArg (fun c : ℝ => b.mass^2 / b.vac.integral * c)
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [cell_symmetric b j i,←slice_exchange h r (location j,location i)]
  rfl

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cut_read_eval
#print axioms XuGap.MagneticGrid.cut_read_one
#print axioms XuGap.MagneticGrid.cut_read_nonnegative
#print axioms XuGap.MagneticGrid.cut_read_mono
#print axioms XuGap.MagneticGrid.cut_read_bound
#print axioms XuGap.MagneticGrid.cut_read_sym

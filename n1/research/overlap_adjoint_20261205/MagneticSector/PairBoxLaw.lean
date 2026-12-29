import PairCompact

/-!
# Continuous tests on both sites before an ordered limit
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

def location (i : RootColor n) : UnitBox := ⟨unitSite i.1,by
  have z (x : Fin n) : 0 ≤ (x.val:ℝ)/n ∧ (x.val:ℝ)/n ≤ 1 :=
    ⟨by positivity, (div_le_one (Nat.cast_pos.mpr (Nat.zero_lt_of_lt x.isLt))).mpr (by exact_mod_cast x.isLt.le)⟩
  constructor
  · intro j
    fin_cases j <;> exact (z _).1
  · intro j
    fin_cases j <;> exact (z _).2⟩

def cellEval (b : Micro S) : C(PairBox,ℝ) →ₗ[ℝ] ℝ where
  toFun h := cellSum b fun i j => h (location i,location j)
  map_add' f g := by
    simp only [cellSum,ContinuousMap.add_apply,add_mul,Finset.sum_add_distrib]
  map_smul' a h := by
    simp only [cellSum,ContinuousMap.smul_apply,smul_eq_mul,mul_assoc,Finset.mul_sum,
      RingHom.id_apply]

def flipPair (h : C(PairBox,ℝ)) : C(PairBox,ℝ) :=
  h.comp ⟨Prod.swap,continuous_swap⟩

theorem cell_symmetric_test (b : Micro S) (h : C(PairBox,ℝ)) :
    cellEval b (flipPair h) = cellEval b h := by
  change cellSum b (fun i j => h (location j,location i)) = cellSum b _
  unfold cellSum
  rw [sum_comm]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [cell_symmetric]

theorem cell_one (b : Micro S) : cellEval b 1 = fourIntegral b := rfl

theorem cell_nonneg (b : Micro S) {h : C(PairBox,ℝ)} (p : 0 ≤ h) : 0 ≤ cellEval b h :=
  cellSum_pos _ _ (fun _ _ => p _)

theorem cell_eval_bound (b : Micro S) (h : C(PairBox,ℝ)) :
    |cellEval b h| ≤ ‖h‖*fourIntegral b := by
  apply cellSum_bound
  intro i j
  rw [←Real.norm_eq_abs]
  exact h.norm_coe_le_norm _

def pairedTest (a : Continuous f) (d : Continuous g) : C(PairBox,ℝ) :=
  ⟨fun v => f v.1.val * g v.2.val,(a.comp (continuous_subtype_val.comp continuous_fst)).mul
    (d.comp (continuous_subtype_val.comp continuous_snd))⟩

theorem paired_read (e : Even b.side) (a : Continuous f) (d : Continuous g) :
    normalizedMass b f g =
      ((b.mass^2 * cellEval b (pairedTest a d) / b.vac.integral : ℝ):ℂ) := by
  rw [source_cells e]
  rfl

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cell_symmetric_test
#print axioms XuGap.MagneticGrid.cell_one
#print axioms XuGap.MagneticGrid.cell_nonneg
#print axioms XuGap.MagneticGrid.cell_eval_bound
#print axioms XuGap.MagneticGrid.paired_read

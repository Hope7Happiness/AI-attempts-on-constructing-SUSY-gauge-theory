import ScatterLocal

/-!
# Finite smooth majorants of a sharp distance shell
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
variable {χ : MagCoord → ℝ}

structure ShellProbe where
  left : MagCoord → ℝ
  right : MagCoord → ℝ
  tests : cutProfiles left right
  price : ℝ
  pos : 0 < price

def ShellProbe.read (p : ShellProbe) :=
  pairedTest p.tests.1.continuous p.tests.2.1.continuous

theorem shell_positive (p : ShellProbe) (z : PairBox) : 0 ≤ p.price * p.read z :=
  mul_nonneg p.pos.le (mul_nonneg (p.tests.2.2.2.2.1 _) (p.tests.2.2.2.2.2.1 _))

theorem shell_point (v : PairBox) (a : 0 < pairDistance v) :
    ∃ p : ShellProbe, 1 < p.price * p.read v := by
  obtain ⟨δ,u,_,d,e⟩ := distinct_bumps ((distance_positive v).mp a) one_pos
  have q : 0 < pairedBump v.1.val v.2.val δ v :=
    mul_pos (cell_center u d _) (cell_center u d _)
  refine ⟨⟨_,_,cut_profiles e,2/pairedBump v.1.val v.2.val δ v,div_pos (by norm_num) q⟩,?_⟩
  change 1 < 2/pairedBump v.1.val v.2.val δ v * pairedBump v.1.val v.2.val δ v
  rw [div_mul_cancel₀ _ q.ne']
  norm_num

theorem finite_majorant (a : 0 < r) :
    ∃ P : Finset ShellProbe, ∀ v : PairBox, r < pairDistance v →
      1 ≤ ∑ p ∈ P, p.price * p.read v := by
  let U (p : ShellProbe) := {v : PairBox | 1 < p.price * p.read v}
  have o (p : ShellProbe) : IsOpen (U p) :=
    isOpen_lt continuous_const (continuous_const.mul p.read.continuous)
  have c : IsCompact {v : PairBox | r ≤ pairDistance v} :=
    (isClosed_le continuous_const distance_continuous).isCompact
  obtain ⟨P,b⟩ := c.elim_finite_subcover U o fun v hv =>
    Set.mem_iUnion.mpr (shell_point v (a.trans_le hv))
  refine ⟨P,fun v e => ?_⟩
  obtain ⟨p,t,u⟩ := Set.mem_iUnion₂.mp (b e.le)
  exact le_trans (le_of_lt u) (single_le_sum (f:=fun p : ShellProbe => p.price * p.read v)
    (fun p _ => shell_positive p v) t)

theorem majorize_read (b : Micro S) (a : 0 ≤ h) (P : Finset ShellProbe)
    (q : ∀ v : PairBox, r < pairDistance v → 1 ≤ ∑ p ∈ P, p.price * p.read v) :
    outsideMass b h r ≤ ∑ p ∈ P, p.price * cutRead b h r p.read := by
  let v : C(PairBox,ℝ) := ∑ p ∈ P, p.price • p.read
  have s : cutRead b h r v = ∑ p ∈ P, p.price * cutRead b h r p.read := by
    simp only [v,map_sum,map_smul,smul_eq_mul]
  rw [←s,←cut_read_one,cut_read_eval,cut_read_eval]
  refine mul_le_mul_of_nonneg_left (sum_le_sum fun i _ => sum_le_sum fun j _ =>
    mul_le_mul_of_nonneg_right ?_ (cell_positive b i j))
    (div_nonneg (sq_nonneg _) (vac_nonneg _))
  by_cases w : r < pairDistance (location i,location j)
  · apply mul_le_mul_of_nonneg_left _ (slice_positive a _ _)
    simpa only [v,ContinuousMap.sum_apply,ContinuousMap.smul_apply,smul_eq_mul,
      ContinuousMap.one_apply] using q _ w
  simp [sliceWindow,sliceValue,w]

theorem outside_finite_majorant (a : 0 ≤ h) (k : readsWindow χ h) (p : 0 < r) :
    ∃ P : Finset ShellProbe, ∀ S : MagneticScales, ∀ b : Micro S, Even b.side →
      outsideMass b h r ≤ ∑ v ∈ P, v.price *
        (normalizedMass b (χ*v.left) (χ*v.right)).re := by
  obtain ⟨P,q⟩ := finite_majorant p
  refine ⟨P,fun S b e => (majorize_read b a P q).trans ?_⟩
  exact sum_le_sum fun v _ => mul_le_mul_of_nonneg_left
    (cut_product_le e k a r v.tests.1.continuous v.tests.2.1.continuous
      v.tests.2.2.2.2.1 v.tests.2.2.2.2.2.1) v.pos.le

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.shell_positive
#print axioms XuGap.MagneticGrid.shell_point
#print axioms XuGap.MagneticGrid.finite_majorant
#print axioms XuGap.MagneticGrid.majorize_read
#print axioms XuGap.MagneticGrid.outside_finite_majorant

import ScatterSelection

/-!
# The finite or divergent limit of each positive cut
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
variable (L : CutLimits Y l a) (i : I) (m : ℕ)

def CutLimits.measure (L : CutLimits Y l a) (i : I) (m : ℕ) :=
  pairMeasure (cut_law_end L i m)

theorem limit_cut_test (v : C(PairBox,ℝ)) :
    Tendsto (fun t => (cutLaw (L.readAt t) (a i) (cutRadius m)).val v) inOrder
      (𝓝 ((L.ends i m).val v)) :=
  ((pair_evaluation v).tendsto _).comp (cut_tendsto L i m)

def cutShare (L : CutLimits Y l a) (i : I) (m : ℕ) := (L.ends i m).val 1

theorem share_interval : 0 ≤ cutShare L i m ∧ cutShare L i m ≤ 1 :=
  (measure_mass (cut_law_end L i m)).2

theorem limit_cut_finite (v : C(PairBox,ℝ)) (q : cutShare L i m < 1) :
    Tendsto (fun t => cutRead (L.readAt t) (w i) (cutRadius m) v) inOrder
      (𝓝 ((L.ends i m).val v/(1-cutShare L i m))) := by
  have e := (limit_cut_test L i m v).div
    ((tendsto_const_nhds (x:=(1:ℝ))).sub (limit_cut_test L i m 1)) (sub_pos.mpr q).ne'
  exact e.congr fun _ => (cut_invert _ (a i) _ _).symm

theorem limit_cut_total (q : cutShare L i m < 1) :
    Tendsto (fun t => outsideMass (L.readAt t) (w i) (cutRadius m)) inOrder
      (𝓝 (cutShare L i m/(1-cutShare L i m))) :=
  (limit_cut_finite L i m 1 q).congr fun _ => cut_read_one _ _ _

theorem limit_cut_infinite (v : C(PairBox,ℝ)) (q : cutShare L i m = 1)
    (p : 0 < (L.ends i m).val v) :
    Tendsto (fun t => cutRead (L.readAt t) (w i) (cutRadius m) v) inOrder atTop := by
  have s := limit_cut_test L i m 1
  unfold cutShare at q
  rw [q] at s
  refine tendsto_atTop.2 fun r => ?_
  have u := (tendsto_const_nhds (x:=r)).mul ((tendsto_const_nhds (x:=(1:ℝ))).sub s)
  filter_upwards [u.eventually_lt (limit_cut_test L i m v) (by simpa using p)] with t b
  rw [cut_invert _ (a i)]
  exact (le_div_iff₀ (sub_pos.mpr (cut_law_share _ _ _).2)).mpr b.le

theorem share_finite_iff :
    cutShare L i m < 1 ↔ ∃ R : ℝ, ∀ᶠ t in inOrder,
      outsideMass (L.readAt t) (w i) (cutRadius m) ≤ R := by
  refine ⟨fun e => ⟨_,((limit_cut_total L i m e).eventually
    (gt_mem_nhds (lt_add_one _))).mono fun _ h => le_of_lt h⟩,?_⟩
  rintro ⟨R,p⟩
  refine lt_of_le_of_ne (share_interval L i m).2 fun h => ?_
  have j : 0 < (L.ends i m).val 1 := zero_lt_one.trans_eq h.symm
  obtain ⟨t,u,v⟩ := (p.and ((limit_cut_infinite L i m 1 h j).eventually (eventually_gt_atTop R))).exists
  rw [cut_read_one] at v
  exact (not_lt_of_ge u) v

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.limit_cut_test
#print axioms XuGap.MagneticGrid.share_interval
#print axioms XuGap.MagneticGrid.limit_cut_finite
#print axioms XuGap.MagneticGrid.limit_cut_total
#print axioms XuGap.MagneticGrid.limit_cut_infinite
#print axioms XuGap.MagneticGrid.share_finite_iff

import ScatterPrices

/-!
# The one-site criterion on the original history without extracting any subsequence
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

def originalEscape (D : ι → Micro S) (s : Filter ι) :=
  ∃ (i : shortCharts) (r c : ℝ), 0 < r ∧ 0 < c ∧
    ∀ᶠ t in s, c ≤ escapeMass (D t) (shortWeight i) r

theorem escape_bound (e : ∀ᶠ t in s, Even (D t).side) (h : shortValue D s ξ)
    (i : shortCharts) (a : 0 < r) :
    ∃ P : Finset ShellProbe, ∀ δ : ℝ, 0 < δ → ∀ᶠ t in s,
      2 * escapeMass (D t) (shortWeight i) r ≤ 5 * (ξ.re * shellPrice S i P + δ) := by
  obtain ⟨P,k⟩ := price_bound i a
  refine ⟨P,fun δ u => ?_⟩
  filter_upwards [e,(prices_limit h i P).eventually
    (gt_mem_nhds (lt_add_of_pos_right _ u))] with t b q
  exact (k S _ b).trans (mul_le_mul_of_nonneg_left q.le (by norm_num))

theorem strict_escape_lower [s.NeBot] (e : ∀ᶠ t in s, Even (D t).side) (h : shortValue D s ξ)
    (p : originalEscape D s) :
    ∃ (i : shortCharts) (P : Finset ShellProbe) (c : ℝ), 0 < c ∧
      0 < shellPrice S i P ∧ 2 * c / (5 * shellPrice S i P) ≤ ξ.re := by
  obtain ⟨i,r,c,u,v,b⟩ := p
  obtain ⟨P,k⟩ := price_bound i u
  have z : 2*c ≤ 5 * (ξ.re * shellPrice S i P) := by
    apply ge_of_tendsto (tendsto_const_nhds.mul (prices_limit h i P))
    filter_upwards [b,e] with t q a
    exact (mul_le_mul_of_nonneg_left q (by norm_num : (0:ℝ) ≤ 2)).trans (k S _ a)
  have t : 0 < shellPrice S i P := by
    by_contra! d
    have w := mul_nonpos_of_nonneg_of_nonpos (short_real e h).2 d
    linarith only [w,z,v]
  refine ⟨i,P,c,v,t,(div_le_iff₀ (by positivity)).mpr ?_⟩
  linarith only [z]

theorem escape_from_value (e : ∀ᶠ t in s, Even (D t).side) (h : shortValue D s ξ)
    (a : 0 < ξ.re) : originalEscape D s := by
  obtain ⟨p⟩ := patch_choice
  obtain ⟨f,g,_,_,_,_,_,u,z,_,_,_,v,_⟩ := short_finite_witness p
  obtain ⟨i,r,C,k,l,q⟩ := reading_bound u.1.continuous u.2.1.continuous u.2.2.2.2.2.2 z
  obtain ⟨c,x,y⟩ := exists_between (mul_pos a (show 0 < profileValue S f g from v S))
  refine ⟨i,r,c/C,k,div_pos x l,?_⟩
  filter_upwards [e,(short_limit_re h u z).eventually (lt_mem_nhds y)] with t b d
  rw [div_le_iff₀ l,mul_comm]
  exact d.le.trans ((Complex.re_le_norm _).trans (q S _ b))

theorem scalar_escape_iff [s.NeBot] (e : ∀ᶠ t in s, Even (D t).side) (h : shortValue D s ξ) :
    (ξ ≠ 0 ↔ originalEscape D s) ∧ (0 < ξ.re ↔ originalEscape D s) := by
  obtain ⟨z,p⟩ := short_real e h
  have q : originalEscape D s → 0 < ξ.re := by
    intro t
    obtain ⟨_,_,c,c₀,u,b⟩ := strict_escape_lower e h t
    exact lt_of_lt_of_le (by positivity) b
  exact ⟨⟨fun t => escape_from_value e h
      (p.lt_of_ne fun d => t (Complex.ext d.symm z)),fun t a => (q t).ne (by rw [a]; rfl)⟩,
    ⟨escape_from_value e h,q⟩⟩

theorem escape_null (e : ∀ᶠ t in s, Even (D t).side) (h : shortValue D s 0)
    (i : shortCharts) (a : 0 < r) :
    Tendsto (fun t => escapeMass (D t) (shortWeight i) r) s (𝓝 0) := by
  obtain ⟨P,k⟩ := price_bound i a
  have q := (tendsto_const_nhds (x:=(5:ℝ)/2)).mul (prices_limit h i P)
  rw [Complex.zero_re,zero_mul,mul_zero] at q
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds q
    (Eventually.of_forall fun t => (integrated_escape _ (short_weight i) a.le).1) ?_
  filter_upwards [e] with t b
  linarith only [k S _ b]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.escape_bound
#print axioms XuGap.MagneticGrid.strict_escape_lower
#print axioms XuGap.MagneticGrid.escape_from_value
#print axioms XuGap.MagneticGrid.scalar_escape_iff
#print axioms XuGap.MagneticGrid.escape_null

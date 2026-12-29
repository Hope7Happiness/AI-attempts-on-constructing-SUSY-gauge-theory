import ScatterLimits

/-!
# Upper bounds at every positive separation and one positive lower bound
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

theorem cut_decreasing (b : Micro S) (a : 0 ≤ h) {q : ℝ} (p : r ≤ q) :
    outsideMass b h q ≤ outsideMass b h r := by
  refine div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left
    (integral_mono (cut_integrable b h q) (cut_integrable b h r) ?_) (sq_nonneg _))
      (vac_nonneg _)
  intro U
  by_cases y : twistedGauge b.β U = 0
  · simp [cutDensity,y]
  exact mul_le_mul_of_nonneg_left (outside_anti (site_window_sign y a).pos _ p)
    (gauge_positive _ _)

theorem cut_upper_bound (b : Micro S) (a : 0 ≤ h) (p : 0 < r) (q : cutRadius m < r/2) :
    2*escapeMass b h r ≤ 5*outsideMass b h (cutRadius m) := by
  have z := (integrated_escape b a (half_pos p).le).2.2
  rw [two_mul (r/2),add_halves] at z
  exact z.trans (mul_le_mul_of_nonneg_left (cut_decreasing b a q.le) (by norm_num))

theorem cut_lower_bound (b : Micro S) (a : 0 ≤ h) (m : ℕ) :
    outsideMass b h (cutRadius m) ≤ 2*escapeMass b h (cutRadius m/2) := by
  have z := (integrated_escape b a (half_pos (cut_radius_pos m)).le).2.1
  rwa [two_mul (cutRadius m/2),add_halves] at z

def boundedEscape (L : CutLimits Y l a) (i : I) :=
  ∀ r : ℝ, 0 < r → ∃ R : ℝ, ∀ᶠ t in inOrder, escapeMass (L.readAt t) (w i) r ≤ R

def positiveEscape (L : CutLimits Y l a) (i : I) :=
  ∃ r : ℝ, 0 < r ∧ ∃ c : ℝ, 0 < c ∧ ∀ᶠ t in inOrder, c ≤ escapeMass (L.readAt t) (w i) r

theorem bounded_escape_iff :
    boundedEscape L i ↔ ∀ m, cutShare L i m < 1 := by
  constructor
  · intro p m
    obtain ⟨R,h⟩ := p _ (half_pos (cut_radius_pos m))
    apply (share_finite_iff L i m).mpr
    exact ⟨2*R,h.mono fun t v => (cut_lower_bound _ (a i) m).trans
      (mul_le_mul_of_nonneg_left v (by norm_num))⟩
  intro h r p
  obtain ⟨m,q⟩ := cut_radius_small (half_pos p)
  obtain ⟨R,b⟩ := (share_finite_iff L i m).mp (h m)
  refine ⟨5*R/2,b.mono fun t v => ?_⟩
  linarith only [v,cut_upper_bound m (L.readAt t) (a i) p q]

theorem cut_pos_iff :
    0 < cutShare L i m ↔ ∃ c : ℝ, 0 < c ∧
      ∀ᶠ t in inOrder, c ≤ outsideMass (L.readAt t) (w i) (cutRadius m) := by
  constructor
  · intro p
    rcases (share_interval L i m).2.eq_or_lt with d|d
    · refine ⟨1,one_pos,?_⟩
      filter_upwards [(limit_cut_infinite L i m 1 d p).eventually (eventually_ge_atTop 1)] with t y
      rwa [cut_read_one] at y
    obtain ⟨c,u,v⟩ := exists_between (div_pos p (sub_pos.mpr d))
    exact ⟨c,u,((limit_cut_total L i m d).eventually (lt_mem_nhds v)).mono
      fun _ e => le_of_lt e⟩
  rintro ⟨c,p,q⟩
  by_contra! z
  have d : cutShare L i m < 1 := z.trans_lt one_pos
  have t := p.trans_le (ge_of_tendsto (limit_cut_total L i m d) q)
  rw [lt_div_iff₀ (sub_pos.mpr d),zero_mul] at t
  exact (not_lt_of_ge z) t

theorem positive_escape_iff : positiveEscape L i ↔ ∃ m, 0 < cutShare L i m := by
  constructor
  · rintro ⟨r,p,c,b,u⟩
    obtain ⟨m,q⟩ := cut_radius_small (half_pos p)
    refine ⟨m,(cut_pos_iff L i m).mpr ⟨2*c/5,by positivity,u.mono fun t v => ?_⟩⟩
    linarith only [v,cut_upper_bound m (L.readAt t) (a i) p q]
  rintro ⟨m,p⟩
  obtain ⟨c,u,v⟩ := (cut_pos_iff L i m).mp p
  refine ⟨_,half_pos (cut_radius_pos m),c/2,half_pos u,v.mono fun t q => ?_⟩
  linarith only [q,cut_lower_bound (L.readAt t) (a i) m]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cut_decreasing
#print axioms XuGap.MagneticGrid.cut_upper_bound
#print axioms XuGap.MagneticGrid.cut_lower_bound
#print axioms XuGap.MagneticGrid.bounded_escape_iff
#print axioms XuGap.MagneticGrid.cut_pos_iff
#print axioms XuGap.MagneticGrid.positive_escape_iff

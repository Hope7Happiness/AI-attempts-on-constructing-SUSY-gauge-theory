import ScatterTraces

/-!
# The criterion requires no upper bound on any coincident reading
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
variable {χ : MagCoord → ℝ}
open scoped ContDiff

theorem limit_unbounded_excludes {f g : MagCoord → ℝ} {c : ℝ}
    (q : Tendsto (fun t => (normalizedMass (L.readAt t) f g).re) inOrder atTop)
    (p : successivePair L f g c) : False := by
  have u := (Complex.continuous_re.tendsto _).comp (successive_limit L p)
  rw [Complex.ofReal_re] at u
  obtain ⟨_,z,b⟩ := ((u.eventually (gt_mem_nhds (lt_add_one c))).and
    (q.eventually (eventually_ge_atTop (c+1)))).exists
  exact (not_lt_of_ge b) z

theorem finite_readings_iff (k : readsWindow χ (w i)) :
    (∀ f g, cutProfiles f g → ∃ c, successivePair L (χ*f) (χ*g) c) ↔ boundedEscape L i := by
  constructor
  · intro h
    by_contra! d
    obtain ⟨x,y,δ,_,_,_,t,q⟩ := divergent_smooth L i k d one_pos
    exact limit_unbounded_excludes L q (h _ _ t).choose_spec
  intro d f g u
  exact successive_separated L i k u.1.continuous u.2.1.continuous u.2.2.2.2.2.2 d

theorem null_share (q : cutShare L i m = 0) (v : C(PairBox,ℝ)) :
    (L.ends i m).val v = 0 := by
  let μ := L.measure i m
  letI : IsFiniteMeasure μ := pair_finite (cut_law_end L i m)
  have a : μ.real Set.univ = 0 := (measure_mass (cut_law_end L i m)).1.trans q
  have u : μ = 0 := Measure.measure_univ_eq_zero.mp
    ((ENNReal.toReal_eq_zero_iff _).mp a |>.resolve_right (measure_ne_top _ _))
  have e : (∫ z, v z ∂μ) = (L.ends i m).val v := pair_representation (cut_law_end L i m) v
  rw [←e,u,integral_zero_measure]

theorem null_separated (k : readsWindow χ (w i)) (u : Continuous f) (v : Continuous g)
    (e : tsupport f ×ˢ tsupport g ⊆ offPeriods) (p : ¬ positiveEscape L i) :
    successivePair L (χ*f) (χ*g) 0 := by
  obtain ⟨m,b⟩ := profile_radius e
  have q : cutShare L i m = 0 :=
    le_antisymm (not_lt.mp fun y => p ((positive_escape_iff L i).mpr ⟨m,y⟩)) (share_interval L i m).1
  have j := successive_test L i m k u v b (q.trans_lt one_pos)
  rwa [uncutValue,null_share L i m q,zero_div] at j

theorem strict_readings_iff (k : readsWindow χ (w i)) (d : boundedEscape L i) :
    (∃ f g, cutProfiles f g ∧ ∃ c : ℝ, 0 < c ∧ successivePair L (χ*f) (χ*g) c) ↔
      positiveEscape L i := by
  constructor
  · rintro ⟨f,g,u,c,p,t⟩
    by_contra! e
    have v := null_separated L i k u.1.continuous u.2.1.continuous u.2.2.2.2.2.2 e
    exact p.ne (Complex.ofReal_injective
      (tendsto_nhds_unique (successive_limit L v) (successive_limit L t)))
  intro h
  obtain ⟨x,y,δ,_,_,_,t,q⟩ := positive_cut_smooth L i k d h one_pos
  exact ⟨_,_,t,q⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.limit_unbounded_excludes
#print axioms XuGap.MagneticGrid.finite_readings_iff
#print axioms XuGap.MagneticGrid.null_share
#print axioms XuGap.MagneticGrid.null_separated
#print axioms XuGap.MagneticGrid.strict_readings_iff

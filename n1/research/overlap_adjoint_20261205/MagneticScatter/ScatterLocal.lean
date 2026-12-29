import ScatterAtlas

/-!
# A single ordered limit for every short separated pair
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
variable (L : CutLimits Y l short_weight)

theorem short_profiles (p : shortCharts) (u : cutProfiles f g) :
    cutProfiles (shortWindow p * f) (shortWindow p * g) := by
  obtain ⟨b,c,d,e,h,k,t⟩ := u
  refine ⟨(short_smooth p).mul b,(short_smooth p).mul c,?_,?_,
    fun y => mul_nonneg (short_nonnegative p y) (h y),
    fun y => mul_nonneg (short_nonnegative p y) (k y),?_⟩
  · intro y z
    rw [Pi.mul_apply,short_periodic,d,Pi.mul_apply]
  · intro y z
    rw [Pi.mul_apply,short_periodic,e,Pi.mul_apply]
  exact (Set.prod_mono tsupport_mul_subset_right tsupport_mul_subset_right).trans t

theorem short_separated (d : ∀ p, boundedEscape L p) (u : Continuous f) (v : Continuous g)
    (e : tsupport f ×ˢ tsupport g ⊆ offPeriods) (z : commonBox f g) :
    ∃ c, successivePair L f g c := by
  obtain ⟨p,x,y⟩ := short_preserve z
  have t := successive_separated L p (reads_short p) u v e (d p)
  rwa [x,y] at t

theorem short_unbounded (d : ¬ ∀ p, boundedEscape L p) :
    ∃ f g, cutProfiles f g ∧ commonBox f g ∧
      Tendsto (fun t => (normalizedMass (L.readAt t) f g).re) inOrder atTop := by
  obtain ⟨p,q⟩ := not_forall.mp d
  obtain ⟨x,y,δ,_,_,_,u,v⟩ := divergent_smooth L p (reads_short p) q one_pos
  exact ⟨_,_,short_profiles p u,short_window_box p _ _,v⟩

theorem short_finite_iff :
    (∀ f g, cutProfiles f g → commonBox f g → ∃ c, successivePair L f g c) ↔
      ∀ p, boundedEscape L p := by
  constructor
  · intro h
    by_contra d
    obtain ⟨f,g,u,z,q⟩ := short_unbounded L d
    exact limit_unbounded_excludes L q (h f g u z).choose_spec
  intro d f g u
  exact short_separated L d u.1.continuous u.2.1.continuous u.2.2.2.2.2.2

theorem short_null (d : ¬ ∃ p, positiveEscape L p) (u : Continuous f) (v : Continuous g)
    (e : tsupport f ×ˢ tsupport g ⊆ offPeriods) (z : commonBox f g) :
    successivePair L f g 0 := by
  obtain ⟨p,x,y⟩ := short_preserve z
  have t := null_separated L p (reads_short p) u v e (fun h => d ⟨p,h⟩)
  rwa [x,y] at t

theorem short_positive_iff (d : ∀ p, boundedEscape L p) :
    (∃ f g, cutProfiles f g ∧ commonBox f g ∧
      ∃ c : ℝ, 0 < c ∧ successivePair L f g c) ↔ ∃ p, positiveEscape L p := by
  constructor
  · rintro ⟨f,g,u,z,c,p,t⟩
    by_contra h
    have v := short_null L h u.1.continuous u.2.1.continuous u.2.2.2.2.2.2 z
    exact p.ne (Complex.ofReal_injective
      (tendsto_nhds_unique (successive_limit L v) (successive_limit L t)))
  rintro ⟨p,h⟩
  obtain ⟨f,g,u,q⟩ := (strict_readings_iff L p (reads_short p) (d p)).mpr h
  exact ⟨_,_,short_profiles p u,short_window_box p _ _,q⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.short_profiles
#print axioms XuGap.MagneticGrid.short_separated
#print axioms XuGap.MagneticGrid.short_unbounded
#print axioms XuGap.MagneticGrid.short_finite_iff
#print axioms XuGap.MagneticGrid.short_null
#print axioms XuGap.MagneticGrid.short_positive_iff

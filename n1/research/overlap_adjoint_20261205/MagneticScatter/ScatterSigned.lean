import ScatterSlope

/-!
# The scalar obtained from the intervals applies to the original signed columns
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
open Metric
variable {x δ : ℕ → ℝ}
variable {k : ℕ → MagCoord × MagCoord → ℂ}
variable {z₀ : MagCoord × MagCoord}
variable {m : ℕ}

theorem slope_complex {y : ℝ} (h : cellEnvelope D s x) (k : Tendsto x atTop (𝓝 y))
    (e : tsupport f ×ˢ tsupport g ⊆ offPeriods) (cf : Continuous f) (cg : Continuous g)
    (pf : isPeriodic f) (pg : isPeriodic g) (hf : 0 ≤ f) (hg : 0 ≤ g) :
    Tendsto (fun t => rawRead (D t) (rawMass (D t) f) (rawMass (D t) g))
      s (𝓝 (↑(y * (profileMass S f * profileMass S g)):ℂ)) := by
  apply (Complex.continuous_ofReal.continuousAt.tendsto.comp
    (slope_readings h k cf cg pf pg hf hg e)).congr'
  filter_upwards with t
  simp only [Function.comp_def,testPair,read_original _ _ _ hf hg,Complex.ofReal_re]

theorem slope_second {y : ℝ} (h : cellEnvelope D s x) (k : Tendsto x atTop (𝓝 y))
    (sep : tsupport f ×ˢ tsupport g ⊆ offPeriods) (cf : Continuous f) (cg : Continuous g) (pf : isPeriodic f)
    (pg : isPeriodic g) (hf : ∀ x, 0 ≤ f x) :
    Tendsto (fun t => rawRead (D t) (rawMass (D t) f) (rawMass (D t) g))
      s (𝓝 (↑(y * (profileMass S f * profileMass S g)):ℂ)) := by
  have ha : isPeriodic (-g) := fun x y => congrArg Neg.neg (pg x y)
  have d₁ : tsupport f ×ˢ tsupport (halfProbe g) ⊆ offPeriods :=
    fun _ h => sep ⟨h.1,(half_support g).1 h.2⟩
  have d₂ : tsupport f ×ˢ tsupport (halfProbe (-g)) ⊆ offPeriods :=
    fun _ h => sep ⟨h.1,(half_support g).2 h.2⟩
  have u := slope_complex h k d₁ cf (half_cont cg) pf (half_periodic pg) hf (fun _ => le_max_right _ _)
  have q := slope_complex h k d₂ cf (half_cont cg.neg) pf (half_periodic ha) hf (fun _ => le_max_right _ _)
  rw [half_mass S cg,mul_sub,mul_sub,Complex.ofReal_sub]
  apply (u.sub q).congr'
  filter_upwards with t
  rw [half_column _ g,_root_.map_sub (rawRead (D t) (rawMass (D t) f))]

theorem slope_signed {y : ℝ} (h : cellEnvelope D s x) (k : Tendsto x atTop (𝓝 y))
    (sep : tsupport f ×ˢ tsupport g ⊆ offPeriods) (cf : Continuous f) (cg : Continuous g) (pf : isPeriodic f)
    (pg : isPeriodic g) :
    Tendsto (fun t => rawRead (D t) (rawMass (D t) f) (rawMass (D t) g))
      s (𝓝 (↑(y * (profileMass S f * profileMass S g)):ℂ)) := by
  have ha : isPeriodic (-f) := fun x y => congrArg Neg.neg (pf x y)
  have d₁ : tsupport (halfProbe f) ×ˢ tsupport g ⊆ offPeriods :=
    fun _ h => sep ⟨(half_support f).1 h.1,h.2⟩
  have d₂ : tsupport (halfProbe (-f)) ×ˢ tsupport g ⊆ offPeriods :=
    fun _ h => sep ⟨(half_support f).2 h.1,h.2⟩
  have u := slope_second h k d₁ (half_cont cf) cg (half_periodic pf) pg (fun _ => le_max_right _ _)
  have q := slope_second h k d₂ (half_cont cf.neg) cg (half_periodic ha) pg (fun _ => le_max_right _ _)
  rw [half_mass S cf,sub_mul,mul_sub,Complex.ofReal_sub]
  apply (u.sub q).congr'
  filter_upwards with t
  rw [half_column _ f,_root_.map_sub (rawRead (D t)),LinearMap.sub_apply]


theorem slope_unit {y : ℝ} (h : cellEnvelope D s x) (k : Tendsto x atTop (𝓝 y))
    (u : UnitProfiles S) : Tendsto (fun t => u.read (D t)) s (𝓝 (y:ℂ)) := by
  have z := slope_signed h k u.separated u.cf u.cg u.pf u.pg
  rw [u.unit,mul_one] at z
  exact z

theorem slope_normalized {y : ℝ} (h : cellEnvelope D s x) (k : Tendsto x atTop (𝓝 y))
    (e : ∀ᶠ t in s, Even (D t).side) (b : tsupport f ×ˢ tsupport g ⊆ offPeriods)
    (cf : Continuous f) (cg : Continuous g) (pf : isPeriodic f) (pg : isPeriodic g) :
    Tendsto (fun t => normalizedMass (D t) f g) s (𝓝 ((y:ℂ) * (profileValue S f g:ℂ))) := by
  rw [←Complex.ofReal_mul]
  exact (slope_signed h k b cf cg pf pg).congr' (e.mono fun t u =>
    (normalized_mass (D t) u f g).symm)

theorem slope_short_value {y : ℝ} (h : cellEnvelope D s x) (k : Tendsto x atTop (𝓝 y))
    (e : ∀ᶠ t in s, Even (D t).side) : shortValue D s (y:ℂ) :=
  fun _ _ u _ => slope_normalized h k e u.2.2.2.2.2.2 u.1.continuous u.2.1.continuous
    u.2.2.1 u.2.2.2.1

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.slope_complex
#print axioms XuGap.MagneticGrid.slope_second
#print axioms XuGap.MagneticGrid.slope_signed
#print axioms XuGap.MagneticGrid.slope_unit
#print axioms XuGap.MagneticGrid.slope_normalized
#print axioms XuGap.MagneticGrid.slope_short_value

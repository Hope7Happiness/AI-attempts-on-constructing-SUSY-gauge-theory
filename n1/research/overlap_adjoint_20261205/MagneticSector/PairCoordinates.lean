import PairMoment

/-!
# Eight fixed real coordinates separate every distinct pair on the periodic box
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
open Real

def circleMode (i : Fin 4) (s : Bool) : C(UnitBox,ℝ) :=
  ⟨fun x => if s then cos (x.val i * (2*π)) else sin (x.val i * (2*π)),by
    cases s
    · exact Real.continuous_sin.comp
        (((continuous_apply i).comp continuous_subtype_val).mul continuous_const)
    · exact Real.continuous_cos.comp
        (((continuous_apply i).comp continuous_subtype_val).mul continuous_const)⟩

theorem same_modes {p q : UnitBox} :
    p.val-q.val ∈ periods ↔ ∀ i s, circleMode i s p = circleMode i s q := by
  constructor
  · rintro ⟨k,e⟩ i s
    have r : (k i:ℝ) = p.val i - q.val i := congrFun e i
    have a : p.val i * (2*π) = q.val i * (2*π) + k i * (2*π) := by rw [r];ring
    cases s
    · change sin (p.val i * (2*π)) = sin (q.val i * (2*π))
      rw [a,sin_add_int_mul_two_pi]
    · change cos (p.val i * (2*π)) = cos (q.val i * (2*π))
      rw [a,cos_add_int_mul_two_pi]
  intro h
  have a (i) : ∃ k : ℤ, (k:ℝ) = p.val i - q.val i := by
    have u : cos (p.val i * (2*π)) = cos (q.val i * (2*π)) := h i true
    have v : sin (p.val i * (2*π)) = sin (q.val i * (2*π)) := h i false
    have w : cos ((p.val i-q.val i) * (2*π)) = 1 := by
      rw [sub_mul,cos_sub,u,v,←sq,←sq,cos_sq_add_sin_sq]
    obtain ⟨k,t⟩ := (cos_eq_one_iff _).mp w
    exact ⟨k,mul_right_cancel₀ (by positivity : (2:ℝ)*π ≠ 0) t⟩
  choose k e using a
  exact ⟨k,funext e⟩

theorem site_support : distinctSites = ⋃ i, ⋃ s, Function.support (differenceSq (circleMode i s)) := by
  ext z
  change ¬z.1.val - z.2.val ∈ periods ↔ _
  rw [same_modes]
  simp only [Set.mem_iUnion,Function.mem_support,differenceSq,ContinuousMap.coe_mk,
    ne_eq,sq_eq_zero_iff,sub_eq_zero]
  push_neg
  rfl

theorem spread_detects {μ : Measure PairBox} [IsFiniteMeasure μ] :
    0 < μ distinctSites ↔
      ∃ i s, 0 < ∫ z, differenceSq (circleMode i s) z ∂μ := by
  have h (i s) := integral_pos_iff_support_of_nonneg (μ:=μ)
    (f:=differenceSq (circleMode i s)) (fun _ => sq_nonneg _)
    ((differenceSq (circleMode i s)).continuous.integrable_of_hasCompactSupport
       (HasCompactSupport.of_compactSpace _))
  simp only [h,site_support,pos_iff_ne_zero,ne_eq,measure_iUnion_null_iff]
  push_neg
  rfl

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.same_modes
#print axioms XuGap.MagneticGrid.site_support
#print axioms XuGap.MagneticGrid.spread_detects

import ScatterCells

/-!
# On every separated compact set only an eventual cell interval is needed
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

def cellEnvelope (D : ι → Micro S) (s : Filter ι) (x : ℕ → ℝ) : Prop :=
  ∀ F : Set (MagCoord × MagCoord), IsCompact F → F ⊆ offPeriods →
    ∃ δ : ℕ → ℝ, Tendsto δ atTop (𝓝 0) ∧ ∀ᶠ m in atTop, ∀ᶠ t in s,
      ∀ i j : FlatSite (m+3), (meshPoint i,meshPoint j) ∈ F →
        ((1 - δ m)*x m - δ m) * cellVolume S (m+3)^2 ≤ cellReading (D t) m i j ∧
        cellReading (D t) m i j ≤ ((1 + δ m)*x m + δ m) * cellVolume S (m+3)^2

theorem sample_slope (h : cellEnvelope D s x) (U : Sampler f) (V : Sampler g)
    (pf : isPeriodic f) (pg : isPeriodic g) (hf : 0 ≤ f) (hg : 0 ≤ g)
    (e : tsupport f ×ˢ tsupport g ⊆ offPeriods) :
    ∃ δ : ℕ → ℝ, Tendsto δ atTop (𝓝 0) ∧
      meshBracket s (fun t => testPair (D t) f g) x δ
        (sampledMass S U V false) (sampledMass S U V true) := by
  obtain ⟨ρ,p,d⟩ := buffer_exists e
  have c : IsCompact (cthickening ρ (nearProfile f ×ˢ nearProfile g)) :=
    ((near_compact f).prod (near_compact g)).cthickening
  obtain ⟨δ,b,r⟩ := h _ c d
  refine ⟨δ,b,?_⟩
  filter_upwards [r,mesh_resolution.eventually (gt_mem_nhds one_pos),
    mesh_resolution.eventually (gt_mem_nhds p)] with m y t u
  filter_upwards [y] with l w
  apply test_between U V pf pg hf hg
  intro B i j a z
  exact w i j (buffer_point (f:=f) (g:=g) t.le u.le i j
    (U.within B _ (meshPoint i)) (V.within B _ (meshPoint j)) a z)

theorem envelope_limit [s.NeBot] (h : cellEnvelope D s x) :
    ∃ y : ℝ, Tendsto x atTop (𝓝 y) := by
  obtain ⟨p⟩ := patch_choice
  obtain ⟨f,g,_,_,_,_,_,u,_,_,_,_,v,_⟩ := short_finite_witness p
  obtain ⟨cf,cg,pf,pg,hf,hg,e⟩ := u
  obtain ⟨U⟩ := sampler_exists cf.continuous
  obtain ⟨V⟩ := sampler_exists cg.continuous
  obtain ⟨δ,d,b⟩ := sample_slope h U V pf pg hf hg e
  have t (B : Bool) := sampled_limit U V S B cf.continuous cg.continuous pf pg
  exact ⟨_,slope_limit b (t false) (t true) (v S) d⟩

theorem slope_readings {y : ℝ} (h : cellEnvelope D s x) (k : Tendsto x atTop (𝓝 y))
    (cf : Continuous f) (cg : Continuous g) (pf : isPeriodic f) (pg : isPeriodic g)
    (hf : 0 ≤ f) (hg : 0 ≤ g) (e : tsupport f ×ˢ tsupport g ⊆ offPeriods) :
    Tendsto (fun t => testPair (D t) f g) s (𝓝 (y * profileValue S f g)) := by
  obtain ⟨U⟩ := sampler_exists cf
  obtain ⟨V⟩ := sampler_exists cg
  obtain ⟨δ,d,b⟩ := sample_slope h U V pf pg hf hg e
  have t (B : Bool) := sampled_limit U V S B cf cg pf pg
  exact bracket_limit b (t false) (t true) d k

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.sample_slope
#print axioms XuGap.MagneticGrid.envelope_limit
#print axioms XuGap.MagneticGrid.slope_readings

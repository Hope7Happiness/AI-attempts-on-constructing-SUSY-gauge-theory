import ScatterScale
import ScatterSupport
import ScatterCover

/-!
# True inner limits at every retained late period, followed by the large-period limit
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

def successivePair (L : CutLimits Y l a) (f g : MagCoord → ℝ) (c : ℝ) :=
  ∃ p : ℕ → ℝ, Tendsto p atTop (𝓝 c) ∧ ∀ᶠ k in atTop,
    Tendsto (fun j => normalizedMass (L.readAt (k,j)) f g) atTop (𝓝 (p k:ℂ))

theorem successive_limit {v : ℝ} (p : successivePair L f g v) :
    Tendsto (fun t => normalizedMass (L.readAt t) f g) inOrder (𝓝 (v:ℂ)) := by
  obtain ⟨d,h,u⟩ := p
  intro s z
  obtain ⟨t,e,o,b⟩ := mem_nhds_iff.mp z
  apply Filter.mem_curry_iff.mpr
  filter_upwards [u,((Complex.continuous_ofReal.tendsto v).comp h).eventually
    (o.eventually_mem b)] with i r q
  filter_upwards [r.eventually (o.eventually_mem q)] with j j₀
  exact e j₀

def uncutValue (v : PairBall) (q : C(PairBox,ℝ)) := v.val q / (1-v.val 1)

theorem uncut_limit {α : Type*} {u : α → PairBall} {v : PairBall} {s : Filter α}
    (p : Tendsto u s (𝓝 v)) (e : v.val 1 < 1) (q : C(PairBox,ℝ)) :
    Tendsto (fun t => uncutValue (u t) q) s (𝓝 (uncutValue v q)) :=
  (((pair_evaluation q).tendsto v).comp p).div (tendsto_const_nhds.sub
    (((pair_evaluation 1).tendsto v).comp p)) (sub_pos.mpr e).ne'

theorem successive_test (k : readsWindow χ (w i)) (u : Continuous f) (v : Continuous g)
    (s : ∀ z : PairBox, f z.1.val * g z.2.val ≠ 0 → cutRadius m < pairDistance z)
    (d : cutShare L i m < 1) :
    successivePair L (χ*f) (χ*g) (uncutValue (L.ends i m) (pairedTest u v)) := by
  have p := tendsto_pi_nhds.mp (tendsto_pi_nhds.mp L.last i) m
  refine ⟨fun t => uncutValue (L.rows (L.ψ t) i m) (pairedTest u v),
    uncut_limit p d _,?_⟩
  filter_upwards [(((pair_evaluation 1).tendsto _).comp p).eventually (gt_mem_nhds d)] with t h
  have b := tendsto_pi_nhds.mp (tendsto_pi_nhds.mp (L.first (L.ψ t)) i) m
  apply ((Complex.continuous_ofReal.tendsto _).comp (uncut_limit b h (pairedTest u v))).congr
  intro j
  have e : Even (L.readAt (t,j)).side := fixed_even _ _ _
  rw [cut_product e k u v s,cut_invert _ (a i)]
  rfl

theorem successive_separated (k : readsWindow χ (w i)) (u : Continuous f) (v : Continuous g)
    (e : tsupport f ×ˢ tsupport g ⊆ offPeriods) (p : boundedEscape L i) :
    ∃ c, successivePair L (χ*f) (χ*g) c := by
  obtain ⟨m,z⟩ := profile_radius e
  exact ⟨_,successive_test L i m k u v z ((bounded_escape_iff L i).mp p m)⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.successive_limit
#print axioms XuGap.MagneticGrid.uncut_limit
#print axioms XuGap.MagneticGrid.successive_test
#print axioms XuGap.MagneticGrid.successive_separated

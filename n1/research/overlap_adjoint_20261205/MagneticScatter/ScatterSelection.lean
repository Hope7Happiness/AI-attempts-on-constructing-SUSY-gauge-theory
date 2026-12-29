import ScatterShare

/-!
# One cutoff selection and one period selection for a countable family of windows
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

def cutRadius (m : ℕ) : ℝ := ((m:ℝ)+1)⁻¹

theorem cut_radius_pos (m : ℕ) : 0 < cutRadius m := by unfold cutRadius; positivity

theorem cut_radius_small (p : 0 < r) : ∃ m, cutRadius m < r := by
  obtain ⟨m,h⟩ := exists_nat_gt r⁻¹
  refine ⟨m,?_⟩
  rw [cutRadius,inv_lt_comm₀ (by positivity) p]
  exact h.trans (lt_add_one _)

def allCuts (b : Micro S) (a : ∀ i, 0 ≤ w i) (i : I) (m : ℕ) :=
  cutLaw b (a i) (cutRadius m)

structure CutLimits (Y : Boxes S) (l : ℕ → ℕ) (a : ∀ i, 0 ≤ w i)
    extends SectorLimits Y l where
  rows : ℕ → I → ℕ → PairBall
  ends : I → ℕ → PairBall
  first : ∀ k, Tendsto (fun j => allCuts (Y.fixed (l k) (φ j)) a) atTop (𝓝 (rows k))
  last : Tendsto (fun i => rows (ψ i)) atTop (𝓝 ends)

theorem select_cuts [Countable I] (Y : Boxes S) (l : ℕ → ℕ) (a : ∀ i, 0 ≤ w i) :
    Nonempty (CutLimits Y l a) := by
  letI := pair_compact
  letI := pair_countable
  obtain ⟨J,t⟩ := on_stages Y
  let f (k j : ℕ) := (pairStage (Y.fixed (l k) j), allCuts (Y.fixed (l k) j) a)
  obtain ⟨v,z,φ,ψ,p,q,d,e,g⟩ := ordered_selection f
    (stages ×ˢ (Set.univ : Set (I → ℕ → PairBall))) (compact_stages.prod isCompact_univ)
    (fun k => (eventually_ge_atTop J).mono fun j h => ⟨(t (l k) j h).2.2.2.2,Set.mem_univ _⟩)
  exact ⟨⟨⟨φ,ψ,p,q,fun k => (v k).1,z.1,fun k =>
    ⟨(d k).1.1,(continuous_fst.tendsto _).comp (d k).2⟩,
    ⟨e.1,(continuous_fst.tendsto _).comp g⟩⟩,fun k => (v k).2,z.2,
    fun k => (continuous_snd.tendsto _).comp (d k).2,(continuous_snd.tendsto _).comp g⟩⟩

variable (L : CutLimits Y l a)

def CutLimits.readAt (L : CutLimits Y l a) (t : ℕ × ℕ) := L.toSectorLimits.stage t

theorem cut_tendsto (i : I) (m : ℕ) :
    Tendsto (fun t => cutLaw (L.readAt t) (a i) (cutRadius m)) inOrder (𝓝 (L.ends i m)) := by
  have p : Tendsto (fun t => allCuts (L.readAt t) a) inOrder (𝓝 L.ends) :=
    through_order (fun k => L.first (L.ψ k)) L.last
  exact tendsto_pi_nhds.mp (tendsto_pi_nhds.mp p i) m

theorem cut_law_end (i : I) (m : ℕ) : lawfulPair (L.ends i m) := by
  have e (k) := tendsto_pi_nhds.mp (tendsto_pi_nhds.mp (L.first k) i) m
  apply lawful_limit (tendsto_pi_nhds.mp (tendsto_pi_nhds.mp L.last i) m)
  exact Eventually.of_forall fun k => lawful_limit (e (L.ψ k))
    (Eventually.of_forall fun j => cut_lawful _ _ _)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cut_radius_pos
#print axioms XuGap.MagneticGrid.cut_radius_small
#print axioms XuGap.MagneticGrid.select_cuts
#print axioms XuGap.MagneticGrid.cut_tendsto
#print axioms XuGap.MagneticGrid.cut_law_end

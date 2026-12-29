import PairShares

/-!
# One ordered subsequence for every continuous two-site reading, with no terminal estimates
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

abbrev PairStage := ℝ × PairBall
def pairStage (b : Micro S) : PairStage := ((jointLaw b).val 1,sectorLaw b)

def stages : Set PairStage := Set.Icc 0 1 ×ˢ {z | lawfulPair z ∧ z.val 1 = 1}

theorem compact_stages : IsCompact stages := by
  letI := pair_compact
  refine isCompact_Icc.prod (IsClosed.isCompact ?_)
  change IsClosed ({z : PairBall | lawfulPair z} ∩ {z | z.val 1 = 1})
  refine IsClosed.inter ?_ (isClosed_eq (pair_evaluation 1) continuous_const)
  change IsClosed ({z : PairBall | ∀ x : C(PairBox,ℝ), 0 ≤ x → 0 ≤ z.val x} ∩
    ({z | ∀ x : C(PairBox,ℝ), z.val (flipPair x) = z.val x} ∩ {z | z.val 1 ≤ 1}))
  simp only [Set.setOf_forall]
  refine IsClosed.inter (isClosed_iInter fun x => isClosed_iInter fun _ =>
    isClosed_le continuous_const (pair_evaluation x)) ?_
  exact IsClosed.inter (isClosed_iInter fun x => isClosed_eq
    (pair_evaluation (flipPair x)) (pair_evaluation x)) (isClosed_le (pair_evaluation 1)
      continuous_const)

theorem on_stages (Y : Boxes S) :
    ∃ J : ℕ, ∀ l j : ℕ, J ≤ j →
    let b := Y.fixed l j
    0 < b.vac.integral ∧ 0 < fourIntegral b ∧ 0 < (pairStage b).1 ∧
    (pairStage b).1 < 1 ∧ pairStage b ∈ stages := by
  obtain ⟨p⟩ := patch_choice
  obtain ⟨M,m,J,t⟩ := fixed_time p Y
  refine ⟨J,fun l j h => ?_⟩
  have a := raw_sector_margins (b:=Y.fixed l j) (p:=p) m (t l j h)
  obtain ⟨x,y⟩ := pair_share_pos (fixed_even Y l j) p a.1 a.2.1
  have z := (joint_vacuum a.1).2.2
  exact ⟨a.1,x,y,z,⟨y.le,z.le⟩,sector_lawful _,sector_unit x⟩

structure SectorLimits (Y : Boxes S) (l : ℕ → ℕ) where
  φ : ℕ → ℕ
  ψ : ℕ → ℕ
  fine : StrictMono φ
  large : StrictMono ψ
  finite : ℕ → PairStage
  out : PairStage
  inner : ∀ i, finite i ∈ stages ∧ Tendsto
    (fun j => pairStage (Y.fixed (l i) (φ j))) atTop (𝓝 (finite i))
  outer : out ∈ stages ∧ Tendsto (fun i => finite (ψ i)) atTop (𝓝 out)

theorem select_sector (Y : Boxes S) (l : ℕ → ℕ) : Nonempty (SectorLimits Y l) := by
  letI := pair_countable
  obtain ⟨J,t⟩ := on_stages Y
  obtain ⟨f,y,φ,ψ,p,q,h,a⟩ := ordered_selection
    (fun i j => pairStage (Y.fixed (l i) j)) stages compact_stages
    (fun i => (eventually_ge_atTop J).mono fun j r => (t (l i) j r).2.2.2.2)
  exact ⟨⟨φ,ψ,p,q,f,y,h,a⟩⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.compact_stages
#print axioms XuGap.MagneticGrid.on_stages
#print axioms XuGap.MagneticGrid.select_sector

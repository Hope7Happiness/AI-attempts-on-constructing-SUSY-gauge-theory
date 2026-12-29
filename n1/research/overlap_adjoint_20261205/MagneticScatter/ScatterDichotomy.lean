import ScatterNeutral

/-!
# Noncollapse on any cofinal set already forces a positive limit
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
open scoped ContDiff
variable {ι : Type*} {s : Filter ι} {D : ι → Micro S} {ξ : ℂ}
variable {x : ℕ → ℝ} {k : ℕ → MagCoord × MagCoord → ℂ}
variable {G E F T I J α : Type*} [Group G] [MeasurableSpace G]
    [NormedAddCommGroup E] [NormedSpace ℂ E] [FiniteDimensional ℂ E]
    [NormedAddCommGroup F] [NormedSpace ℂ F] [FiniteDimensional ℂ F]
    [AddCommGroup T] [Module ℂ T] {l₀ : Filter α}
    {P : Separated I E} {Q : Separated J F}
    {M₀ : MovingProbes P l₀} {N₀ : MovingProbes Q l₀}
    {R₀ : NeutralRing G E F T} {m₀ : E →ₗ[ℂ] ℂ}

def collapsed (D : ι → Micro S) (s : Filter ι) :=
  ∀ i : shortCharts, ∀ r : ℝ, 0 < r →
    Tendsto (fun t => escapeMass (D t) (shortWeight i) r) s (𝓝 0)

theorem collapse_excludes [s.NeBot] (p : collapsed D s) (q : originalEscape D s) : False := by
  obtain ⟨i,r,c,a,b,h⟩ := q
  exact (not_lt_of_ge (ge_of_tendsto (p i r a) h)) b

theorem collapse_iff [s.NeBot] (e : ∀ᶠ t in s, Even (D t).side) (h : shortValue D s ξ) :
    collapsed D s ↔ ξ = 0 := by
  constructor
  · intro b
    by_contra a
    exact collapse_excludes b ((scalar_escape_iff e h).1.mp a)
  intro p i r u
  rw [p] at h
  exact escape_null e h _ u

theorem positive_cofinal [s.NeBot] (e : ∀ᶠ t in s, Even (D t).side) (h : shortValue D s ξ)
    (c : ¬ collapsed D s) :
    ξ.im = 0 ∧ ξ ≠ 0 ∧ 0 < ξ.re ∧ originalEscape D s ∧
    ∃ (i : shortCharts) (P : Finset ShellProbe) (d : ℝ), 0 < d ∧
      0 < shellPrice S i P ∧ 2*d/(5*shellPrice S i P) ≤ ξ.re := by
  have z := mt (collapse_iff e h).mpr c
  have p := (scalar_escape_iff e h).1.mp z
  exact ⟨(short_real e h).1,z,(scalar_escape_iff e h).2.mpr p,p,strict_escape_lower e h p⟩

variable [s.NeBot] [l₀.NeBot] [MeasurableMul G] [NormedSpace ℝ E] [NormedSpace ℝ F]

theorem common_dichotomy (L : LocalComparison R₀ M₀ N₀ m₀ ξ D s k)
    (e : ∀ᶠ t in s, Even (D t).side) :
    (ξ = 0 ∧ collapsed D s) ∨
    (ξ.im = 0 ∧ ξ ≠ 0 ∧ 0 < ξ.re ∧ originalEscape D s ∧
      ∃ (i : shortCharts) (P : Finset ShellProbe) (d : ℝ), 0 < d ∧
        0 < shellPrice S i P ∧ 2*d/(5*shellPrice S i P) ≤ ξ.re) := by
  have h := (common_limits L e).1
  by_cases c : collapsed D s
  · exact .inl ⟨(collapse_iff e h).mp c,c⟩
  exact .inr (positive_cofinal e h c)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.collapse_excludes
#print axioms XuGap.MagneticGrid.collapse_iff
#print axioms XuGap.MagneticGrid.positive_cofinal
#print axioms XuGap.MagneticGrid.common_dichotomy

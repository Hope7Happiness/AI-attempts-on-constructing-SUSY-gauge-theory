import ScatterCenters

/-!
# Common physical and magnetic fields with unit tests on the unchanged sequence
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

structure LocalComparison (R₀ : NeutralRing G E F T) (M₀ : MovingProbes P l₀) (N₀ : MovingProbes Q l₀)
    (m₀ : E →ₗ[ℂ] ℂ) (ξ : ℂ) (D : ι → Micro S) (s : Filter ι)
    (k : ℕ → MagCoord × MagCoord → ℂ) where
  centers : measuredCells D s k
  motion : CoverMotion M₀ atTop k
  commonTest : G → I → α → ℂ
  field : G → α → E
  contact : α → E
  common : ∀ g i, Tendsto (fun r => commonTest g i r - M₀.read r i (field g r)) l₀ (𝓝 0)
  rotated : ∀ g i, Tendsto (fun r => commonTest g i r - M₀.read r i (R₀.act g (contact r))) l₀ (𝓝 0)
  periodic : ∀ g, ∀ ε : ℝ, 0 < ε → ∀ᶠ r in l₀, ∃ y : UnitProfiles S,
    ∀ᶠ t in s, ‖y.read (D t) - (ξ + m₀ (field g r))‖ ≤ ε
  move : J → I
  ward : ∀ j v, ∀ᶠ r in l₀, N₀.read r j (R₀.q v) = -M₀.read r (move j) v
  chiral : ∀ g j, ∀ᶠ r in l₀, commonTest g (move j) r = 0
  shells : ∀ y, Nonempty (ClosedShell M₀ (R₀.b y) m₀)

variable [s.NeBot] [l₀.NeBot] (L : LocalComparison R₀ M₀ N₀ m₀ ξ D s k)

include L in
omit [FiniteDimensional ℂ E] [FiniteDimensional ℂ F] [l₀.NeBot] in
theorem sample_periodic {y : ℝ} (h : cellEnvelope D s x) (a : Tendsto x atTop (𝓝 y)) (g : G) :
    Tendsto (fun r => (y:ℂ) - ξ - m₀ (L.field g r)) l₀ (𝓝 0) := by
  refine Metric.tendsto_nhds.mpr ?_
  intro ε hε
  filter_upwards [L.periodic g (ε/2) (half_pos hε)] with r u
  obtain ⟨w,e⟩ := u
  rw [dist_zero_right,sub_sub]
  exact (le_of_tendsto ((slope_unit h a w).sub_const _).norm e).trans_lt (half_lt_self hε)

variable [MeasurableMul G] [NormedSpace ℝ E] [NormedSpace ℝ F]

include L in
theorem common_value {y : ℝ} (h : cellEnvelope D s x) (a : Tendsto x atTop (𝓝 y)) :
    (y:ℂ) = ξ := by
  let c : PeriodicComparison R₀ M₀ N₀ m₀ ξ (y:ℂ) :=
    { a := L.commonTest
      u := L.field
      d := L.contact
      common := L.common
      rotated := L.rotated
      periodic := sample_periodic L h a
      move := L.move
      ward := L.ward
      chiral := L.chiral }
  exact c.equal L.shells

include L in
theorem common_limits (e : ∀ᶠ t in s, Even (D t).side) :
    shortValue D s ξ ∧
      ∀ f g, Continuous f → Continuous g → isPeriodic f → isPeriodic g →
        tsupport f ×ˢ tsupport g ⊆ offPeriods →
        Tendsto (fun t => normalizedMass (D t) f g) s (𝓝 (ξ * (profileValue S f g:ℂ))) := by
  obtain ⟨z,p⟩ := offPeriods_connected.nonempty
  have h := cell_envelope L.motion L.centers p
  obtain ⟨y,t⟩ := envelope_limit h
  rw [←common_value L h t]
  exact ⟨slope_short_value h t e,fun _ _ a b u v d => slope_normalized h t e d a b u v⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.sample_periodic
#print axioms XuGap.MagneticGrid.common_value
#print axioms XuGap.MagneticGrid.common_limits

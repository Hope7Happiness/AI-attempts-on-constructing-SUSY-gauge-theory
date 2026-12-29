import ScatterSigned

/-!
# The compact derivative condition eliminates every separated position in the error band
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
variable {E α : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] [FiniteDimensional ℂ E]
    {l₀ : Filter α} {P : Separated I E} {N : MovingProbes P l₀}

def measuredCells (D : ι → Micro S) (s : Filter ι)
    (k : ℕ → MagCoord × MagCoord → ℂ) :=
  ∀ F : Set (MagCoord × MagCoord), IsCompact F → F ⊆ offPeriods →
    ∃ δ : ℕ → ℝ, Tendsto δ atTop (𝓝 0) ∧ ∀ᶠ m in atTop, ∀ᶠ t in s,
      ∀ i j : FlatSite (m+3), (meshPoint i,meshPoint j) ∈ F →
        let y := (k m (meshPoint i,meshPoint j)).re
        |cellReading (D t) m i j - y * cellVolume S (m+3)^2| ≤
          δ m * (1 + |y|) * cellVolume S (m+3)^2

def exactCenters (D : ι → Micro S) (s : Filter ι)
    (k : ℕ → MagCoord × MagCoord → ℂ) :=
  ∀ F : Set (MagCoord × MagCoord), IsCompact F → F ⊆ offPeriods →
    ∀ᶠ m in atTop, ∀ i j : FlatSite (m+3), (meshPoint i,meshPoint j) ∈ F →
      Tendsto (fun t => meshRead (D t) m (meshPoint i,meshPoint j)) s
        (𝓝 (k m (meshPoint i,meshPoint j) * ((cellVolume S (m+3):ℂ)^2)))

theorem measured_of_exact (h : exactCenters D s k) : measuredCells D s k := by
  intro F a b
  have r : Tendsto (fun m : ℕ => ((m+3:ℕ):ℝ)⁻¹) atTop (𝓝 0) := mesh_resolution
  refine ⟨_,r,?_⟩
  filter_upwards [h F a b] with m u
  refine eventually_all.mpr fun i => eventually_all.mpr fun j => ?_
  by_cases w : (meshPoint i,meshPoint j) ∈ F
  · have z := (Complex.continuous_re.tendsto _).comp (u i j w)
    simp only [Function.comp_def,←Complex.ofReal_pow,Complex.mul_re,Complex.ofReal_re,
      Complex.ofReal_im,mul_zero,sub_zero] at z
    have d : 0 < cellVolume S (m+3) := by
      have t := S.period_pos
      unfold cellVolume
      positivity
    filter_upwards [Metric.tendsto_nhds.mp z
      (((m+3:ℕ):ℝ)⁻¹ * (1 + |(k m (meshPoint i,meshPoint j)).re|) * cellVolume S (m+3)^2)
      (by positivity)] with t q _
    rw [Real.dist_eq] at q
    exact q.le
  exact Eventually.of_forall fun _ y => False.elim (w y)

theorem absolute_interval {q x δ c : ℝ} (h : |q-x*c| ≤ δ*(1+|x|)*c)
    (u : 0 ≤ q) (v : 0 ≤ c) :
    ((1-δ)*|x|-δ)*c ≤ q ∧ q ≤ ((1+δ)*|x|+δ)*c := by
  have b := (abs_abs_sub_abs_le_abs_sub q (x*c)).trans h
  rw [abs_of_nonneg u,abs_mul,abs_of_nonneg v,abs_le] at b
  constructor <;> linarith only [b.1,b.2]

theorem cell_envelope [l₀.NeBot] (a : CoverMotion N atTop k) (h : measuredCells D s k)
    (z : z₀ ∈ offPeriods) : cellEnvelope D s (fun m => |(k m z₀).re|) := by
  intro F c u
  obtain ⟨δ,d,t⟩ := h F c u
  refine ⟨δ,d,?_⟩
  filter_upwards [t,constant_compact a z c u] with m b y
  filter_upwards [b] with v e i j p
  have q := e i j p
  dsimp only at q
  rw [y _ p] at q
  have pos := test_positive (D v) (mesh_nonneg (by omega : 2 < m+3) (meshPoint i))
    (mesh_nonneg (by omega : 2 < m+3) (meshPoint j))
  exact absolute_interval q pos (sq_nonneg _)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.measured_of_exact
#print axioms XuGap.MagneticGrid.absolute_interval
#print axioms XuGap.MagneticGrid.cell_envelope

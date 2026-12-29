import WideThreshold

/-!
# A strictly positive normalized magnetic two-source integral at every sufficiently fine spacing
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
open scoped Matrix.L2OpNorm
variable {n : ℕ} [NeZero n] {β C : ℝ} {A : Config n}
open XuGap.ActualFiniteSU2OverlapU01 (Link)
variable {M : ℕ} {ρ : ℝ} {U : Config n}
variable {S : MagneticScales} {b : Micro S} {p : PatchChoice}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
local instance (n : ℕ) : IsProbabilityMeasure (linkMeasure n) := by unfold linkMeasure; infer_instance

open Real

def fineNumerator (b : Micro S) (K : ℕ) :=
  ∫ U, sourceDensity b (gridProbe b.side 0 K) (gridProbe b.side π K) U ∂linkMeasure b.side

theorem original_finite (m : 0 < M) (t : fineTime p M b.side) (e : Even b.side) :
    0 < (pfVacuum b).re ∧ (pfVacuum b).im = 0 ∧
    0 < (fineNumerator b (3^p.j)).re ∧ (fineNumerator b (3^p.j)).im = 0 ∧
    0 < finiteRatio b p M ∧
    finiteRatio b p M ≤ (normalizedMass b (unitProbe (3^p.j) 0) (unitProbe (3^p.j) π)).re ∧
    (normalizedMass b (unitProbe (3^p.j) 0) (unitProbe (3^p.j) π)).im = 0 := by
  have h := raw_sector_margins (b:=b) (p:=p) m t
  rw [pfVacuum,(pf_integrable b e).2,fineNumerator,(source_integral b e _).2,
    normalized_probes b e,Complex.ofReal_re,Complex.ofReal_re,Complex.ofReal_im,Complex.ofReal_im,
    Complex.ofReal_re,Complex.ofReal_im]
  exact ⟨h.1,rfl,h.2.1,rfl,h.2.2.1,h.2.2.2,rfl⟩

theorem magnetic_positive (Y : Boxes S) (p : PatchChoice) :
    ∃ M : ℕ, 0 < M ∧ ∃ J : ℕ, ∀ l j : ℕ, J ≤ j →
    let b := Y.fixed l j
    0 < (pfVacuum b).re ∧ (pfVacuum b).im = 0 ∧
    0 < (fineNumerator b (3^p.j)).re ∧ (fineNumerator b (3^p.j)).im = 0 ∧
    0 < finiteRatio b p M ∧
    finiteRatio b p M ≤ (normalizedMass b (unitProbe (3^p.j) 0) (unitProbe (3^p.j) π)).re ∧
    (normalizedMass b (unitProbe (3^p.j) 0) (unitProbe (3^p.j) π)).im = 0 := by
  obtain ⟨M,m,J,h⟩ := fixed_time p Y
  exact ⟨M,m,J,fun l j t => original_finite (b:=Y.fixed l j) m (h l j t) (fixed_even Y l j)⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.original_finite
#print axioms XuGap.MagneticGrid.magnetic_positive

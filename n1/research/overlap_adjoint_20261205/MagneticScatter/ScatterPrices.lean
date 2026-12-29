import ScatterWitness

/-!
# Explicit finite comparison on the prescribed net before subselection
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

def profileValue (S : MagneticScales) (f g : MagCoord → ℝ) :=
  profileMass S f * profileMass S g

def shortValue (D : ι → Micro S) (s : Filter ι) (ξ : ℂ) :=
  ∀ f g, cutProfiles f g → commonBox f g →
    Tendsto (fun t => normalizedMass (D t) f g) s (𝓝 (ξ * (profileValue S f g:ℂ)))

theorem short_sign (u : cutProfiles f g) (e : Even b.side) :
    (normalizedMass b f g).im = 0 ∧ 0 ≤ (normalizedMass b f g).re := by
  rw [paired_read e u.1.continuous u.2.1.continuous,Complex.ofReal_im,Complex.ofReal_re]
  exact ⟨rfl,div_nonneg (mul_nonneg (sq_nonneg _) (cell_nonneg b fun _ =>
    mul_nonneg (u.2.2.2.2.1 _) (u.2.2.2.2.2.1 _))) (vac_nonneg _)⟩

theorem short_limit_re (h : shortValue D s ξ) (u : cutProfiles f g) (z : commonBox f g) :
    Tendsto (fun t => (normalizedMass (D t) f g).re) s (𝓝 (ξ.re * profileValue S f g)) := by
  simpa only [Function.comp_def,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,
    mul_zero,sub_zero] using (Complex.continuous_re.tendsto _).comp (h f g u z)

theorem short_real [s.NeBot] (e : ∀ᶠ t in s, Even (D t).side) (h : shortValue D s ξ) :
    ξ.im = 0 ∧ 0 ≤ ξ.re := by
  obtain ⟨p⟩ := patch_choice
  obtain ⟨f,g,_,_,_,_,_,u,z,_,_,_,v,_⟩ := short_finite_witness p
  have a : 0 < profileValue S f g := v S
  have i := (Complex.continuous_im.tendsto _).comp (h f g u z)
  have q : ξ.im * profileValue S f g = 0 := by
    simp only [Function.comp_def,Complex.mul_im,Complex.ofReal_re,Complex.ofReal_im,
      mul_zero,zero_add] at i
    exact tendsto_nhds_unique_of_eventuallyEq i tendsto_const_nhds
      (e.mono fun t b => (short_sign u b).1)
  exact ⟨(mul_eq_zero.mp q).resolve_right a.ne',
    nonneg_of_mul_nonneg_left (ge_of_tendsto (short_limit_re h u z)
      (e.mono fun t b => (short_sign u b).2)) a⟩

def shellPrice (S : MagneticScales) (i : shortCharts) (P : Finset ShellProbe) :=
  ∑ p ∈ P, p.price * profileValue S (shortWindow i * p.left) (shortWindow i * p.right)

def shellPayment (b : Micro S) (i : shortCharts) (P : Finset ShellProbe) :=
  ∑ p ∈ P, p.price *
    (normalizedMass b (shortWindow i * p.left) (shortWindow i * p.right)).re

theorem prices_limit (h : shortValue D s ξ) (i : shortCharts) (P : Finset ShellProbe) :
    Tendsto (fun t => shellPayment (D t) i P) s (𝓝 (ξ.re * shellPrice S i P)) := by
  rw [shellPrice,mul_sum]
  apply tendsto_finset_sum
  intro p _
  rw [mul_left_comm ξ.re]
  exact tendsto_const_nhds.mul (short_limit_re h (short_profiles i p.tests)
    (short_window_box i _ _))

theorem price_bound (i : shortCharts) (u : 0 < r) :
    ∃ P : Finset ShellProbe, ∀ S : MagneticScales, ∀ b : Micro S, Even b.side →
      2 * escapeMass b (shortWeight i) r ≤ 5 * shellPayment b i P := by
  obtain ⟨P,a⟩ := outside_finite_majorant (short_weight i) (reads_short i) (half_pos u)
  refine ⟨P,fun S b d => ?_⟩
  have t := (integrated_escape b (short_weight i) (half_pos u).le).2.2
  rw [two_mul (r/2),add_halves] at t
  exact t.trans (mul_le_mul_of_nonneg_left (a S b d) (by norm_num))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.short_sign
#print axioms XuGap.MagneticGrid.short_limit_re
#print axioms XuGap.MagneticGrid.short_real
#print axioms XuGap.MagneticGrid.prices_limit
#print axioms XuGap.MagneticGrid.price_bound

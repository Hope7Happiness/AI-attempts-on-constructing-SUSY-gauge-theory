import ScatterMinimum

/-!
# The exact trigonometric cut and the integrated one-source criterion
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

def outsideMass (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) :=
  b.mass^2 * (∫ U, cutDensity b h r U ∂linkMeasure b.side) / b.vac.integral

def escapeMass (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) :=
  b.mass^2 * (∫ U, escapeDensity b h r U ∂linkMeasure b.side) / b.vac.integral

theorem outside_mass_eq (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) :
    outsideMass b h r = b.mass^2 * cellSum b (fun i j =>
      sliceWindow h r (location i,location j)) / b.vac.integral := by
  rw [outsideMass,show cutDensity b h r = _ from funext (density_sites b h r)]
  rw [integrate_cells b (fun i j => sliceWindow h r (location i,location j))]

theorem outside_mass_nonnegative (b : Micro S) (a : 0 ≤ h) (r : ℝ) : 0 ≤ outsideMass b h r :=
  div_nonneg (mul_nonneg (sq_nonneg _) (integral_nonneg (density_nonnegative b a r)))
    (vac_nonneg _)

theorem integrated_escape (b : Micro S) (a : 0 ≤ h) (p : 0 ≤ r) :
    0 ≤ escapeMass b h r ∧ outsideMass b h (2*r) ≤ 2*escapeMass b h r ∧
      2*escapeMass b h (2*r) ≤ 5*outsideMass b h r := by
  have u := minimum_integrable b a p
  have v := minimum_integrable b a (mul_nonneg (by norm_num : (0:ℝ) ≤ 2) p)
  have m := integral_mono (cut_integrable b h (2*r)) (u.const_mul 2)
    (fun U => (minimum_comparison b a p U).2.1)
  have z := integral_mono (v.const_mul 2) ((cut_integrable b h r).const_mul 5)
    (fun U => (minimum_comparison b a p U).2.2)
  rw [integral_const_mul] at m
  rw [integral_const_mul,integral_const_mul] at z
  refine ⟨div_nonneg (mul_nonneg (sq_nonneg _) (integral_nonneg fun U =>
    (minimum_comparison b a p U).1)) (vac_nonneg _),?_,?_⟩
  · rw [escapeMass,outsideMass,←mul_div_assoc,mul_left_comm 2 (b.mass^2)]
    exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left m (sq_nonneg _)) (vac_nonneg _)
  rw [escapeMass,outsideMass,←mul_div_assoc,←mul_div_assoc,mul_left_comm 2 (b.mass^2),
    mul_left_comm 5 (b.mass^2)]
  exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left z (sq_nonneg _)) (vac_nonneg _)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.outside_mass_eq
#print axioms XuGap.MagneticGrid.outside_mass_nonnegative
#print axioms XuGap.MagneticGrid.integrated_escape

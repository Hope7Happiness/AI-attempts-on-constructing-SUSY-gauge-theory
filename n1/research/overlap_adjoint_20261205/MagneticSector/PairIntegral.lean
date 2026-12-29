import PairCeiling

/-!
# All real magnetic source readings from one symmetric finite positive array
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
open XuGap.MagneticMixedDerivatives947 (MagCoord)
variable {f g : MagCoord → ℝ} {K : ℕ}

def pairCell (b : Micro S) (i j : RootColor b.side) : Column b where
  test U := pairEntry U i j
  scale := 1
  meas := measurable_reading (fun v => ‖bareEntry (plusKet b.side) v i j‖)
    (continuous_const.inner ((continuous_pair i).comp (continuous_pair j))).norm
  bound U := by
    obtain ⟨_,a,e⟩ := plus_choice b.side
    obtain ⟨_,r,d⟩ := fine_choice U
    rw [pairEntry,e,d]
    exact ⟨norm_nonneg _,entry_bound a r _ _⟩

theorem cell_symmetric (b : Micro S) (i j : RootColor b.side) :
    (pairCell b i j).integral = (pairCell b j i).integral :=
  integral_congr_ae (Eventually.of_forall fun U => congrArg (twistedGauge b.β U * ·)
    (pair_symmetric U i j))

theorem cell_zero (b : Micro S) (i : RootColor b.side) :
    (pairCell b i i).integral = 0 := by
  simp [Column.integral,Column.density,pairCell,pair_repeat]

theorem cell_positive (b : Micro S) (i j : RootColor b.side) :
    0 ≤ (pairCell b i j).integral := integral_nonneg (density_nonneg _)

def cellSum (b : Micro S) (h : RootColor b.side → RootColor b.side → ℝ) :=
  ∑ i, ∑ j, h i j * (pairCell b i j).integral

theorem integrate_cells (b : Micro S) (h : RootColor b.side → RootColor b.side → ℝ) :
    (∫ U, ∑ i, ∑ j, h i j * (pairCell b i j).density U ∂linkMeasure b.side) = cellSum b h := by
  have a (i j) : Integrable (fun U => h i j * (pairCell b i j).density U) (linkMeasure b.side) :=
    (density_integrable _).const_mul _
  rw [integral_finset_sum _ (fun i _ => integrable_finset_sum _ (fun j _ => a i j))]
  refine sum_congr rfl fun i _ => ?_
  rw [integral_finset_sum _ (fun j _ => a i j)]
  exact sum_congr rfl fun j _ => integral_const_mul _ _

theorem evaluate_cells (e : Even b.side) (f g : Site b.side → ℝ) :
    (∫ U, sourceDensity b f g U ∂linkMeasure b.side) =
      ((b.mass^2 * cellSum b (fun i j => f i.1*g j.1) : ℝ):ℂ) := by
  rw [←integrate_cells,←integral_const_mul,←integral_complex_ofReal]
  apply integral_congr_ae
  filter_upwards with U
  rw [source_density b e,reading_sum,←Complex.ofReal_mul]
  congr 1
  rw [mul_left_comm,Finset.mul_sum]
  congr 1
  refine sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine sum_congr rfl fun j _ => ?_
  exact mul_left_comm _ _ _

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cell_symmetric
#print axioms XuGap.MagneticGrid.cell_zero
#print axioms XuGap.MagneticGrid.cell_positive
#print axioms XuGap.MagneticGrid.integrate_cells
#print axioms XuGap.MagneticGrid.evaluate_cells

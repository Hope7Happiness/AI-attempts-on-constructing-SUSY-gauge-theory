import ScatterEmbedding

/-!
# Integration of site separation against the original gauge weight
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

def cutDensity (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) (U : Config b.side) :=
  twistedGauge b.β U * outsidePair (windowWeight U h) (circleSites b.side) r

def escapeDensity (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) (U : Config b.side) :=
  twistedGauge b.β U * leastOutside (windowWeight U h) (circleSites b.side) r

def sliceWindow (h : C(UnitBox,ℝ)) (r : ℝ) (z : PairBox) :=
  sliceValue r z * (h z.1*h z.2)

theorem slice_positive (a : 0 ≤ h) (r : ℝ) (z : PairBox) : 0 ≤ sliceWindow h r z :=
  mul_nonneg (slice_bounds _ _).1 (mul_nonneg (a _) (a _))

theorem slice_exchange (h : C(UnitBox,ℝ)) (r : ℝ) (z : PairBox) :
    sliceWindow h r z.swap = sliceWindow h r z := by
  rw [sliceWindow,slice_sym,sliceWindow,mul_comm (h z.1)]
  rfl

theorem density_sites (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) (U : Config b.side) :
    cutDensity b h r U =
      ∑ i, ∑ j, sliceWindow h r (location i,location j) * (pairCell b i j).density U := by
  let v := fun i j => farEnd (circleSites b.side) r i j * (sampleBox b.side h i*sampleBox b.side h j)
  have m : outsidePair (windowWeight U h) (circleSites b.side) r =
      ∑ i, ∑ j, v i j * siteWeight U i j := by
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    exact (mul_assoc _ _ _).symm
  rw [cutDensity,m,sum_sites,mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_sum]
  exact sum_congr rfl fun j _ => mul_left_comm _ (v i.1 j.1) _

theorem cut_integrable (b : Micro S) (h : C(UnitBox,ℝ)) (r : ℝ) :
    Integrable (cutDensity b h r) (linkMeasure b.side) := by
  rw [show cutDensity b h r = _ from funext (density_sites b h r)]
  exact integrable_finset_sum _ fun i _ => integrable_finset_sum _ fun j _ =>
    (density_integrable (pairCell b i j)).const_mul _

theorem density_nonnegative (b : Micro S) (a : 0 ≤ h) (r : ℝ) (U : Config b.side) :
    0 ≤ cutDensity b h r U := by
  rw [density_sites]
  exact sum_nonneg fun _ _ => sum_nonneg fun _ _ =>
    mul_nonneg (slice_positive a _ _) (density_nonneg _ _)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.slice_positive
#print axioms XuGap.MagneticGrid.slice_exchange
#print axioms XuGap.MagneticGrid.density_sites
#print axioms XuGap.MagneticGrid.cut_integrable
#print axioms XuGap.MagneticGrid.density_nonnegative

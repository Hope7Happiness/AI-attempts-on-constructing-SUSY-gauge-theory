import ScatterWindow
import ScatterBall

/-!
# From all four fermion slots to one row per original site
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

def siteWeight (U : Config n) (i j : Site n) :=
  ∑ α : Fin 3, ∑ γ : Fin 3, pairEntry U (i,α) (j,γ)

theorem site_nonnegative (U : Config n) (i j : Site n) : 0 ≤ siteWeight U i j :=
  sum_nonneg fun _ _ => sum_nonneg fun _ _ => norm_nonneg _

theorem site_exchange (U : Config n) (i j : Site n) : siteWeight U i j = siteWeight U j i := by
  rw [siteWeight,siteWeight,sum_comm]
  exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => pair_symmetric _ _ _

theorem sum_sites (U : Config n) (q : Site n → Site n → ℝ) :
    ∑ i, ∑ j, q i j * siteWeight U i j =
      ∑ i : RootColor n, ∑ j : RootColor n, q i.1 j.1 * pairEntry U i j := by
  rw [Fintype.sum_prod_type (f:=fun i : RootColor n =>
    ∑ j : RootColor n, q i.1 j.1 * pairEntry U i j)]
  refine sum_congr rfl fun i _ => ?_
  simp only [siteWeight,mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun α _ => (Fintype.sum_prod_type (fun j : RootColor n =>
    q i j.1 * pairEntry U (i,α) j)).symm

theorem actual_site_form (U : Config n) (f g : Site n → ℝ) :
    siteForm (siteWeight U) f g = configurationPair U f g := by
  rw [config_sum]
  exact sum_sites U (fun i j => f i*g j)

theorem actual_site_sign (t : twistedGauge β U ≠ 0) : PairSign (siteWeight U) := by
  refine ⟨site_nonnegative _,site_exchange _,fun f => ?_⟩
  rw [←form_one,actual_site_form,actual_site_form,actual_site_form]
  exact config_covariance t f

def windowWeight (U : Config n) (h : C(UnitBox,ℝ)) :=
  windowPair (siteWeight U) (sampleBox n h)

theorem site_window_sign (t : twistedGauge β U ≠ 0) (a : 0 ≤ h) :
    PairSign (windowWeight U h) :=
  window_covariance (actual_site_sign t) (fun i => a (location (i,0)))

theorem window_marginal (U : Config n) (h : C(UnitBox,ℝ)) (i : Site n) :
    oneEnd (windowWeight U h) i = sampleBox n h i *
      configurationPair U (Pi.single i 1) (sampleBox n h) := by
  rw [←actual_site_form,form_basis,mul_sum]
  exact sum_congr rfl fun j _ => (mul_assoc _ _ _)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.site_nonnegative
#print axioms XuGap.MagneticGrid.site_exchange
#print axioms XuGap.MagneticGrid.sum_sites
#print axioms XuGap.MagneticGrid.actual_site_form
#print axioms XuGap.MagneticGrid.actual_site_sign
#print axioms XuGap.MagneticGrid.site_window_sign
#print axioms XuGap.MagneticGrid.window_marginal

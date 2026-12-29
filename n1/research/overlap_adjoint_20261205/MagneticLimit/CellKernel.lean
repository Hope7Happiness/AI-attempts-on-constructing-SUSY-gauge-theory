import CellSequence

/-!
# Weak Dirac equation for all four modes and coercivity for all smooth twisted tests
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators
set_option maxHeartbeats 1200000
set_option maxRecDepth 4000

open Finset
open XuGap.ActualFiniteSU2OverlapU01 (Config Site Op Slot SU2 advance coord)
open XuGap.ActualMagneticSignedPaths (Step stepVector opposite stepVector_opposite opposite_opposite)
open XuGap.ActualNativeTorusWeight (torusShift torusShift_add torusShift_zero)
open XuGap.ActualNativeSpinColorLift
open XuGap.ActualMagneticPathTransport (displacement)
open XuGap.ActualNativeFinitePath (gridPath)
open XuGap.ActualNativeHaarWeights (Index indexLength)
open XuGap.MagneticSpin947 (Spin)
open XuGap.ActualNativeBandKernel (KOp KOp_weighted_summable KOp_weighted_uniform)
variable {n : ℕ} [NeZero n] {A : Config n} {δ D B C r : ℝ} {u v : Fields n}
open XuGap.NativePTransitions947 (Vec)
open XuGap.MagneticMixedDerivatives947 (e)
variable {m : ℕ} [NeZero m] {ε : ℝ}
open Module Submodule
variable {s : Selection} {K : ℕ} {F : Op n} {G : Op (n*m)}
open MeasureTheory Filter Topology
open XuGap.NativeGridCells947 (Position corner gridCell unitCell unitMeasure gridCell_cover
  gridCell_corner_distance gridCell_subset unitMeasure_probability)
open XuGap.NativeGridStep947 (step step_on_cell step_memLp step_norm_sq_integral)
local instance : IsProbabilityMeasure unitMeasure := unitMeasure_probability
open XuGap.ActualFiniteSU2OverlapU01 (gammaSpin)
open XuGap.NativeGridStep947 (step_sampling_error)
variable {f : Vec → Fiber}
theorem continuum_test (s : Selection) (h : ContDiff ℝ 2 f) (a : periodicColor f) :
    limitingProjection s (physicalField (dirac_smooth s.ε h).continuous) = 0 ∧
    ‖physicalField h.continuous-limitingProjection s (physicalField h.continuous)‖ ≤
      96/s.ε * ‖physicalField (dirac_smooth s.ε h).continuous‖ := by
  obtain ⟨P,v,w,t,u,z,b,c⟩ := strong_sequence s h a
  refine ⟨tendsto_nhds_unique (projected_limit t z) ?_,?_⟩
  · exact tendsto_const_nhds.congr fun i => (b i).symm
  exact le_of_tendsto_of_tendsto' (u.sub (projected_limit t u)).norm
    (z.norm.const_mul (96/s.ε)) c

theorem weak_kernel {x : CellSpace} (q : x ∈ continuumSpace s)
    (h : ContDiff ℝ 2 f) (a : periodicColor f) :
    ⟪x,physicalField (dirac_smooth s.ε h).continuous⟫_ℂ = 0 := by
  have t := limit_inner s x (physicalField (dirac_smooth s.ε h).continuous)
  rw [show limitingProjection s x = x from fixed_iff.mp q,
    (continuum_test s h a).1,inner_zero_right] at t
  exact t

theorem smooth_kernel (s : Selection) (h : ContDiff ℝ 2 f)
    (a : periodicColor f) (q : harmonic s.ε f) :
    physicalField h.continuous ∈ continuumSpace s := by
  have b : physicalField (dirac_smooth s.ε h).continuous = 0 := by
    apply Lp.ext
    filter_upwards [field_eval (dirac_smooth s.ε h).continuous,Lp.coeFn_zero
      (E:=Fiber) (p:=2) (μ:=unitMeasure)] with x t u
    rw [t,u]
    exact PiLp.ext (fun j => q x j)
  have r := (continuum_test s h a).2
  rw [b,norm_zero,mul_zero,norm_le_zero_iff,sub_eq_zero] at r
  exact fixed_iff.mpr r.symm

theorem continuum_complement (s : Selection) (h : ContDiff ℝ 2 f) (a : periodicColor f)
    (q : physicalField h.continuous ∈ (continuumSpace s)ᗮ) :
    s.ε/96 * ‖physicalField h.continuous‖ ≤
      ‖physicalField (dirac_smooth s.ε h).continuous‖ := by
  let x := physicalField h.continuous
  have e := ((continuumSpace s).mem_orthogonal x).mp q _ (fixed_iff.mpr (limit_fixed s x))
  have t := limit_inner s (limitingProjection s x) x
  rw [limit_fixed,e] at t
  have z := inner_self_eq_zero.mp t.symm
  have r := (continuum_test s h a).2
  rw [z,sub_zero] at r
  have p := s.shift.1
  exact (mul_le_mul_of_nonneg_left r (by positivity : 0 ≤ s.ε/96)).trans_eq
    (by field_simp; ring)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.continuum_test
#print axioms XuGap.MagneticGrid.weak_kernel
#print axioms XuGap.MagneticGrid.smooth_kernel
#print axioms XuGap.MagneticGrid.continuum_complement

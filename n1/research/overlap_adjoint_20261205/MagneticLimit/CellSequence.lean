import CellOrthogonal

/-!
# Passing smooth test columns and their images through the same grid limit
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
theorem chain_test_limit (n : ℕ) [NeZero n] {v : ℕ → CellSpace} {x : CellSpace}
    (L : ℝ) (q : ∀ j : ℕ, ‖v j-x‖ ≤ L/((n*3^j:ℕ):ℝ)) :
    Tendsto v atTop (𝓝 x) := by
  rw [Metric.tendsto_atTop]
  intro ε p
  obtain ⟨N,a⟩ := exists_nat_gt (L/ε)
  obtain ⟨i,b⟩ := pow_unbounded_of_one_lt N (by decide : 1<(3:ℕ))
  refine ⟨i,fun j c => ?_⟩
  rw [dist_eq_norm]
  have t := b.le.trans ((Nat.pow_le_pow_right (by decide) c).trans
    (Nat.le_mul_of_pos_left _ (NeZero.pos n)))
  have k := (div_lt_iff₀ p).mp (a.trans_le (Nat.cast_le.mpr t))
  have hn := NeZero.pos n
  exact (q j).trans_lt ((div_lt_iff₀ (by positivity)).mpr (by rwa [mul_comm]))

theorem strong_sequence (s : Selection) (h : ContDiff ℝ 2 f) (a : periodicColor f) :
    ∃ (P : ℕ → CellSpace →L[ℂ] CellSpace) (v w : ℕ → CellSpace),
      Tendsto P atTop (𝓝 (limitingProjection s)) ∧
      Tendsto v atTop (𝓝 (physicalField h.continuous)) ∧
      Tendsto w atTop (𝓝 (physicalField (dirac_smooth s.ε h).continuous)) ∧
      (∀ j, P j (w j) = 0) ∧ (∀ j, ‖v j-P j (v j)‖ ≤ (96/s.ε)*‖w j‖) := by
  obtain ⟨n,b,t⟩ := grid_start s
  haveI : NeZero n := ⟨b.ne'⟩
  obtain ⟨L,_,u⟩ := sample_price (h.of_le (by norm_num))
  obtain ⟨R,_,r⟩ := strong_action s (referencePrice s) h a
  refine ⟨chainProjection s n,fun j => cellLift (n*3^j) (sample (n*3^j) f),
    fun j => cellLift (n*3^j) (scaledDirac (referenceOccupied s (n*3^j)) f),?_,
    chain_test_limit n L (fun j => u (n*3^j)),chain_test_limit n R
      (fun j => r _ _ (reference_control (grid_product t (3^j)))),
    fun j => scaled_orthogonal _ _,fun j => scaled_lower (reference_control (grid_product t (3^j))) f⟩
  rw [←limit_identification t]
  exact chain_converges t

theorem projected_limit {P : ℕ → CellSpace →L[ℂ] CellSpace} {T : CellSpace →L[ℂ] CellSpace}
    {v : ℕ → CellSpace} {x : CellSpace} (p : Tendsto P atTop (𝓝 T))
    (q : Tendsto v atTop (𝓝 x)) :
    Tendsto (fun j => P j (v j)) atTop (𝓝 (T x)) := by
  have c : Continuous (fun z : (CellSpace →L[ℂ] CellSpace) × CellSpace => z.1 z.2) :=
    continuous_fst.clm_apply continuous_snd
  exact (c.tendsto _).comp (p.prodMk_nhds q)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.chain_test_limit
#print axioms XuGap.MagneticGrid.strong_sequence
#print axioms XuGap.MagneticGrid.projected_limit

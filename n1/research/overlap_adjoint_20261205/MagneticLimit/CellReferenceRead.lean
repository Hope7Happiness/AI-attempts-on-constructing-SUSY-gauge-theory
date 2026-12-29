import CellUniform

/-!
# Original normalized Wilson reading on a cofinal family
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
variable {x y : CellSpace}
open scoped ComplexConjugate
open scoped ENNReal
variable {h k : C(UnitBox,ℝ)}
open Matrix
open XuGap.ActualMagneticGraphBound XuGap.ActualMagneticGraphClosure
variable {d : Band A B} {β : ℝ}
open XuGap.MagneticFock947
def probeBox (K : ℕ) (r : ℝ) : C(UnitBox,ℝ) :=
  ⟨fun z => unitProbe K r z, (unit_continuous K r).comp continuous_subtype_val⟩

omit [NeZero n] in
theorem probe_grid (K : ℕ) (r : ℝ) :
    sampleBox n (probeBox K r) = gridProbe n r K := by
  ext i
  exact (at_site _ _ _).symm

def referenceBand (h : gridRange s n) :=
  fineBand (reference_gauge h 1 zero_le_one).ne' (centerLoops_pos s).le (center_loops s n)

theorem cofinal_ready (p : s.J ≤ K) (N : ℕ) :
    ∃ n : ℕ, 0 < n ∧ N ≤ n ∧ gridRange s n ∧ ready s (fineCost*centerLoops s) n K := by
  have k : 0 < K := by exact_mod_cast s.hJ.trans_le p
  obtain ⟨L,h⟩ := ready_after s (fineCost*centerLoops s)
  let j := referenceStart s+N+L+1
  have d : j ≤ 4*j*K :=
    (Nat.le_mul_of_pos_left _ (by decide : 0<(4:ℕ))).trans (Nat.le_mul_of_pos_right _ k)
  refine ⟨4*j*K,by unfold j;positivity,by omega,⟨by omega,j,K,rfl,p⟩,?_⟩
  exact h _ (by omega) j K rfl p

theorem reference_margin (h : gridRange s n)
    (g : ready s (fineCost*centerLoops s) n K) :
    ∃ u v, PairedRead (referenceBand h).F u v ∧
      ∃ b : ℝ, modeRead (probeBox K 0) (probeBox K Real.pi) u v = b ∧ 1/32 ≤ b := by
  have hn : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
  have q := own_center (reference s.ε n) (by positivity : 0 < (n:ℝ)⁻¹^4)
  obtain ⟨_,_,_,_,_,_,zz,_⟩ := native_pair s g (referenceBand h) q
  obtain ⟨u,hu,v,hv,a,b,t,y,z⟩ := zz
  obtain ⟨r,m,e,_⟩ := z
  exact ⟨u,v,⟨hu,hv,a,b,t,y⟩,r,by rw [modeRead,probe_grid,probe_grid];exact m,e⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.probe_grid
#print axioms XuGap.MagneticGrid.cofinal_ready
#print axioms XuGap.MagneticGrid.reference_margin

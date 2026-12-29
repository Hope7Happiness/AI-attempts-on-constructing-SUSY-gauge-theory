import FieldRead
import WideThreshold

/-!
# One onset for the coarse and fine choices of period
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
open XuGap.ActualNativePhysicalSignMatrix (FullIndex)
variable {p : PatchChoice} {W : ℝ}
open XuGap.MagneticMixedDerivatives947 (MagCoord)
variable {ρ : ℝ} {M : ℕ}
open XuGap.ActualFiniteSU2OverlapU01 (linkMeasure)
variable {S : MagneticScales} {b : Micro S}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
def fineAccurate (p : PatchChoice) (h k : C(UnitBox,ℝ)) (ε : ℝ) (M n : ℕ) :=
  fineTime p M n ∧ chartAccuracy p.s (meshCost (chartPrice p.s) (M:ℝ)⁻¹ n) n h k ε

theorem read_onset (p : PatchChoice) (h k : C(UnitBox,ℝ)) (e : 0 < ε) :
    ∃ M : ℕ, 0 < M ∧ ∃ J : ℕ, ∀ i l : ℕ, J ≤ l →
      fineAccurate p h k ε M (32*3^i*3^l) := by
  obtain ⟨M,m,a,t,g,z,y⟩ := ball_tolerance p.s _ (chart_positive p.s).le h k e
  obtain ⟨N,u⟩ := eventually_atTop.mp y
  obtain ⟨J,r⟩ := marked_after p a
  obtain ⟨X,x⟩ := flat_after a
  obtain ⟨Y,w⟩ := small_lift (M:ℝ)⁻¹ (chartPrice p.s)
  obtain ⟨W,d⟩ := small_lift (M:ℝ)⁻¹ 0
  obtain ⟨L,v⟩ := side_delay (W+X+Y+N+referenceStart p.s)
  refine ⟨M,m,max J L,?_⟩
  intro i l b
  have q := v i l (by omega)
  exact ⟨⟨d _ (by omega),w _ (by omega),x _ (by omega),r i l (by omega)⟩,
    by omega,t,g,z,u _ (by omega)⟩

theorem boxes_onset (p : PatchChoice) (h k : C(UnitBox,ℝ)) (e : 0 < ε) :
    ∃ M : ℕ, 0 < M ∧ ∃ J : ℕ, ∀ (S : MagneticScales) (Y : Boxes S)
      (l j : ℕ), J ≤ j → fineAccurate p h k ε M (Y.fixed l j).side := by
  obtain ⟨M,m,L,a⟩ := read_onset p h k e
  refine ⟨M,m,L,?_⟩
  intro S Y l j t
  change fineAccurate p h k ε M (S.n*(3^Y.k)^(Y.N j))
  rw [Y.side,←pow_mul,mul_assoc,←pow_add]
  apply a
  have z : j ≤ Y.N j := Y.deeper.id_le j
  exact (t.trans z).trans ((Nat.le_mul_of_pos_left _ Y.kpos).trans (Nat.le_add_left _ _))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.read_onset
#print axioms XuGap.MagneticGrid.boxes_onset

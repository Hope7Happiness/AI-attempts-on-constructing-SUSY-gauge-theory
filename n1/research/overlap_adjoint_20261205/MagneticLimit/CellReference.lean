import CellOperator

/-!
# A reference Wilson projection available beyond a single delay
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

def referenceOccupied (s : Selection) (n : ℕ) [NeZero n] :=
  fineOccupied (seam (reference s.ε n)) 1

def referencePrice (s : Selection) := |2*(fineCost*centerLoops s)+s.D|

def referenceStart (s : Selection) :=
  1+(ready_after s (fineCost*centerLoops s)).choose +
    (gauge_after (reference_uniform s.ε).choose).choose

def gridRange (s : Selection) (n : ℕ) : Prop :=
  referenceStart s ≤ n ∧ ∃ k K : ℕ, n = 4*k*K ∧ s.J ≤ K

omit [NeZero n] in
theorem grid_product (h : gridRange s n) (m : ℕ) [NeZero m] : gridRange s (n*m) := by
  obtain ⟨b,k,K,e,t⟩ := h
  exact ⟨b.trans (Nat.le_mul_of_pos_right n (NeZero.pos m)), k*m,K,by rw [e];ring,t⟩

theorem reference_gauge (h : gridRange s n) (β : ℝ) (p : 0 ≤ β) :
    0 < twistedGauge β (reference s.ε n) := by
  let C := (reference_uniform s.ε).choose
  have b : (gauge_after C).choose ≤ n := (Nat.le_add_left _ _).trans h.1
  exact (gaugeFloor_pos n β C).trans_le
    (gauge_margin p ((gauge_after C).choose_spec n b) ((reference_uniform s.ε).choose_spec.2 n))

theorem reference_control (h : gridRange s n) :
    ColumnControl s (referencePrice s) (referenceOccupied s n) := by
  obtain ⟨k,K,y,t⟩ := h.2
  have b : (ready_after s (fineCost*centerLoops s)).choose ≤ n := by
    have a := h.1
    unfold referenceStart at a
    omega
  have g := (ready_after s (fineCost*centerLoops s)).choose_spec n b k K y t
  have p := (reference_gauge h 1 zero_le_one).ne'
  have hn : (0:ℝ)<n := by exact_mod_cast NeZero.pos n
  have z := (centerLoops_pos s).le
  have q := control_band s g (fineBand p z (center_loops s n))
    (own_center _ (by positivity))
  rw [fine_graph] at q
  exact q

theorem grid_start (s : Selection) : ∃ n : ℕ, 0 < n ∧ gridRange s n := by
  obtain ⟨j,r⟩ := power_frequency s
  let k := referenceStart s+1
  have b : 0 < k := Nat.succ_pos _
  exact ⟨4*k*3^j,by positivity,(Nat.le_succ _).trans
    ((Nat.le_mul_of_pos_left k (by decide : 0<(4:ℕ))).trans
     (Nat.le_mul_of_pos_right _ (by positivity))),k,3^j,rfl,r⟩

def referenceProjector (s : Selection) (n : ℕ) [NeZero n] :=
  modeProjection (referenceOccupied s n)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.grid_product
#print axioms XuGap.MagneticGrid.reference_gauge
#print axioms XuGap.MagneticGrid.reference_control
#print axioms XuGap.MagneticGrid.grid_start

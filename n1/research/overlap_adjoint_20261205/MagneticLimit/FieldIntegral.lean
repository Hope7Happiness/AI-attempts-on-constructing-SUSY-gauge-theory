import FieldDensity
import LocalTerminal

/-!
# A same-chart lower bound for the original Pfaffian quotient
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
theorem cell_range (t : 2 < m) (u : FlatSite m) (z : MagCoord) :
    0 ≤ meshCell m (meshPoint u) z ∧ meshCell m (meshPoint u) z ≤ 1 := by
  refine ⟨mesh_nonneg t _ _,?_⟩
  exact (single_le_sum (f:=fun j => meshCell m (meshPoint j) z)
    (fun _ _ => mesh_nonneg t _ _) (mem_univ u)).trans_eq (mesh_sum t z)

def localFloor (b : Micro S) (p : PatchChoice) (M : ℕ) (ε : ℝ) :=
  sectorFloor M b.side b.β (chartPrice p.s) (twoFloor p b.side b.mass ε) /
    (Real.exp b.β)^(6*b.side^4)

theorem local_floor_pos (p : PatchChoice) (m₀ : 0 < M) (a : 0 < ε) (b : Micro S) :
    0 < localFloor b p M ε :=
  div_pos (sector_pos m₀ (two_floor_pos p _ (micro_mass b).2 a)) (by positivity)

theorem original_ball (b : Micro S) (e : Even b.side) (m₀ : 0 < M)
    (f : FixedLines p.s x y) (t : 2 < m) (i j : FlatSite m)
    (a : 0 < ε) (l : ε < (continuumPair (meshBox t i) (meshBox t j) x y).re)
    (z : fineAccurate p (meshBox t i) (meshBox t j) (ε/2) M b.side) :
    let q := normalizedMass b (meshCell m (meshPoint i)) (meshCell m (meshPoint j))
    0 < (pfVacuum b).re ∧ (pfVacuum b).im = 0 ∧
    0 < localFloor b p M ε ∧ localFloor b p M ε ≤ q.re ∧ q.im = 0 := by
  let U := reference p.s.ε b.side
  let Y := b.piece _ _ (cell_range t i) (cell_range t j)
  let R := twoFloor p b.side b.mass ε
  have R₀ : 0 < R := two_floor_pos p _ (micro_mass b).2 a
  have r : sectorFloor M b.side b.β (chartPrice p.s) R ≤ Y.integral := by
    refine sector_integral m₀ _ R₀.le Y U (reference_chart p.s _) z.1.2.1 ?_
    intro A h₀ t₀
    exact ball_source m₀ f a l z h₀ t₀ b.mass
  have v := (raw_sector_margins (b:=b) m₀ z.1).1
  have c := original_finite (b:=b) m₀ z.1 e
  dsimp only
  rw [normalized_mass b e,read_original b _ _ (fun w => (cell_range t i w).1)
    (fun w => (cell_range t j w).1),Complex.ofReal_re,Complex.ofReal_im]
  have w : 0 < sectorFloor M b.side b.β (chartPrice p.s) R := sector_pos m₀ R₀
  exact ⟨c.1,c.2.1,local_floor_pos p m₀ a b,
    (div_le_div_of_nonneg_left w.le v (vacuum_upper b)).trans
      (div_le_div_of_nonneg_right r v.le),rfl⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cell_range
#print axioms XuGap.MagneticGrid.local_floor_pos
#print axioms XuGap.MagneticGrid.original_ball

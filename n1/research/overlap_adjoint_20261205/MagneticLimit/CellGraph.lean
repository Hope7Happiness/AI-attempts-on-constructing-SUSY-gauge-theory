import CellPair

/-!
# Use the graph projection itself to compare oriented frames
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
theorem graph_spin_transport (d : Band A B) (v : Fields n) :
    onFields d.F (gridJ physicalJ v) = gridJ physicalJ (onFields d.F v) :=
  graph_reality d.F _ (band_graph d).1 (band_graph d).2.1 d.transport v

def graphBand (d : Band A B) : Band A (2*B) where
  H := d.F
  C₀ := 0
  w := fun _ _ => 1
  hw := fun _ _ => le_rfl
  hd := fun _ => rfl
  ht := fun _ _ _ => (one_mul _).symm.le
  hs := fun _ _ => rfl
  hh := band_idempotent d
  hH := (band_graph d).2.2.1
  hc := mul_zero _
  ch := zero_mul _
  A := ∑ i, ∑ j, ‖d.F i j‖
  b := 0
  ha := sum_nonneg fun _ _ => sum_nonneg fun _ _ => norm_nonneg _
  hb := le_rfl
  hb' := zero_lt_one
  hHr := total_row _
  hHc := hermitian_col _ (fun _ _ => rfl) _ (band_graph d).2.2.1 _ (total_row _)
  hCr := by intro i; simp
  hCc := by intro j; simp
  small := by
    have := graph_price_nonneg d
    simp only [mul_zero,zero_mul,zero_div,zero_add,add_zero]
    positivity
  transport := by rw [add_zero]; exact graph_spin_transport d
  width := d.width
  comparison := by
    intro u
    refine (norm_sub_le_norm_sub_add_norm_sub _ (bandDirac d.H u) _).trans ?_
    rw [band_sub]
    exact (add_le_add ((band_graph d).2.2.2 u) (d.comparison u)).trans_eq (by ring)

theorem exact_graph (d : Band A B) : (graphBand d).F = d.F :=
  empty_graph _ (band_graph d).2.2.1 (band_idempotent d)

theorem graph_pairing (d : Band A B)
    (h : finrank ℂ (occupied d.F) + 4 = 6*n^4)
    (j : Function.Injective (plusRead (physicalPlus n) (occupied d.F))) :
    ∃ z : ℂ, z ≠ 0 ∧ ∃ l t : State n,
    ∀ u ∈ missing d.F, ∀ v ∈ missing d.F, ‖u‖ = 1 → ‖v‖ = 1 →
    ⟪v,u⟫_ℂ = 0 → ⟪v,gridJ physicalJ u⟫_ℂ = 0 → ∀ f g : Site n → ℝ,
    barePair l t f g 1 = z * slotPair f g (asSite u) (asSite (gridJ physicalJ u))
        (asSite v) (asSite (gridJ physicalJ v)) := by
  have r : Function.Injective (plusRead (physicalPlus n) (occupied (graphBand d).F)) := by
    rw [exact_graph]; exact j
  obtain ⟨m,Z,⟨o⟩⟩ := reading_exists (graphBand d) r (graph_spin_transport d)
  obtain ⟨T⟩ := slope_exists r
  obtain ⟨_,a,_⟩ := plus_choice n
  obtain ⟨_,⟨b⟩⟩ := roster_exists (occupied d.F) (by
    rintro _ ⟨v,rfl⟩
    exact ⟨gridJ physicalJ v,graph_spin_transport d v⟩)
  have l : m + 4 = 6*n^4 := by rw [←reading_size _ Z,exact_graph];exact h
  have p := injective_det Z r
  refine ⟨Z.D.det,p,a.ket,b.ket,?_⟩
  intro u hu v hv nu nv x y f g
  rw [←exact_graph d] at hu hv
  simpa only [Complex.ofReal_one,one_pow,one_mul] using
    exact_pair o rfl T a b l p hu hv nu nv x y f g 1

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.graph_spin_transport
#print axioms XuGap.MagneticGrid.exact_graph
#print axioms XuGap.MagneticGrid.graph_pairing

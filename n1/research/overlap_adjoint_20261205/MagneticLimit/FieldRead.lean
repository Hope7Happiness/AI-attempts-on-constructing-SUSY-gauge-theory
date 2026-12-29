import FieldTolerance

/-!
# Original microscopic projector and the continuum determinant on the entire link ball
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
def chartAccuracy (s : Selection) (B : ℝ) (n : ℕ) (h k : C(UnitBox,ℝ)) (ε : ℝ) :=
  referenceStart s ≤ n ∧ ∃ δ : ℝ, 7*δ < 1 ∧
    pairError δ (max ‖h‖ ‖k‖) (14*δ) < ε ∧
    resolves n h δ ∧ resolves n k δ ∧ readRate s B*(n:ℝ)⁻¹ ≤ δ

theorem controlled_read (f : FixedLines s x y) (t : chartAccuracy s B n h k ε)
    (g : wideTime s B n K) (d : Band A B)
    (q : A ∈ patch (reference s.ε n) ((n:ℝ)⁻¹^4)) :
    ‖modeProjection d.F-limitingProjection s‖ ≤ readRate s B*(n:ℝ)⁻¹ ∧
    ∃ u v, PairedRead d.F u v ∧ ‖modeRead h k u v-continuumPair h k x y‖ < ε := by
  obtain ⟨z,t₀,r,w,h₀,k₀,p₀⟩ := t
  have e : gridRange s n := by
    obtain ⟨j,a⟩ := g.1.2.1
    exact ⟨z,j,K,a,g.1.1⟩
  have a := (ball_control g d q).1
  have b : ‖modeProjection d.F-limitingProjection s‖ ≤ readRate s B*(n:ℝ)⁻¹ :=
    mode_error e a
  obtain ⟨u,v,c⟩ := frame_control f.left f.right f.un f.vn f.uv f.uj a (b.trans p₀) r
  exact ⟨b,u,v,⟨c.left,c.right,c.un,c.vn,c.uv,c.uj⟩,
    (frame_pair_error h₀ k₀ (le_max_left _ _) (le_max_right _ _) f.un f.vn c).trans_lt w⟩

theorem centered_read (f : FixedLines s x y) (r₀ : 0 ≤ ρ) (e : twistedGauge β A ≠ 0)
    (q : A ∈ patch (reference s.ε n) (ρ/(n:ℝ)))
    (g : wideTime s (meshCost (chartPrice s) ρ n) n K)
    (t : chartAccuracy s (meshCost (chartPrice s) ρ n) n h k ε) :
    let F := fineOccupied (seam A) 1
    ColumnControl s |2*meshCost (chartPrice s) ρ n+s.D| F ∧
    (∀ u ∈ (physicalPlus n)ᗮ, s.ε/(96*n)*‖u‖ ≤ ‖u - onFields F u‖) ∧
    ‖modeProjection F-limitingProjection s‖ ≤ readRate s (meshCost (chartPrice s) ρ n)*(n:ℝ)⁻¹ ∧
    (∃ u v, PairedRead F u v) ∧
    ∀ u v, PairedRead F u v → ‖modeRead h k u v-continuumPair h k x y‖ < ε := by
  let d := centeredFine e (chart_positive s).le r₀ (reference_chart s n) q
  have hn : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
  have y₀ := own_center (reference s.ε n) (by positivity : 0 < (n:ℝ)⁻¹^4)
  have a := ball_control g d y₀
  obtain ⟨z,u,w,b,c⟩ := controlled_read f t g d y₀
  have y₁ : d.F = fineOccupied (seam A) 1 :=
    centered_projection e (chart_positive s).le r₀ (reference_chart s n) q
  dsimp only
  rw [←y₁]
  refine ⟨a.1,a.2,z,⟨u,w,b⟩,?_⟩
  obtain ⟨rank,j,_⟩ := wide_measure g (centerLoops_pos s).le (center_loops s n) d y₀
  obtain ⟨z₀,nz,_,_,l⟩ := graph_pairing d rank j
  intro u' v' b'
  have same : modeRead h k u' v' = modeRead h k u w := by
    apply mul_left_cancel₀ nz
    exact (l u' b'.left v' b'.right b'.un b'.vn b'.uv b'.uj
      (sampleBox n h) (sampleBox n k)).symm.trans (l u b.left w b.right b.un b.vn b.uv b.uj _ _)
  rwa [same]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.controlled_read
#print axioms XuGap.MagneticGrid.centered_read

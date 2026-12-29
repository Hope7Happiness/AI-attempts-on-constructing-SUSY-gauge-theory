import LocalLifts

/-!
# Both smooth supports in one lifted coordinate box of side strictly less than one half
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
open XuGap.MagneticMixedDerivatives947 (MagCoord)
open scoped ContDiff
variable {i j : Fin 4}
def commonBox (f g : MagCoord → ℝ) : Prop :=
  ∃ (z : MagCoord) (ρ : ℝ), 0 < ρ ∧ ρ < 1/4 ∧
    ∀ w ∈ tsupport f ∪ tsupport g, ∃! k, liftBox ρ z w k

theorem common_mesh (t : 2 < m) {u v : FlatSite m} (a : v-u ∉ forbiddenGrid m) :
    commonBox (meshCell m (meshPoint u)) (meshCell m (meshPoint v)) := by
  choose k h using fun i => mesh_displacement (u:=u i) (v:=v i) (allowed_axis a i)
  let z := fun i => (knot (u i) + knot (v i) - (k i:ℝ))/2
  let ρ : ℝ := 1/4-1/4*(m:ℝ)⁻¹
  have p : (0:ℝ) < (m:ℝ)⁻¹ := by positivity
  have q : (m:ℝ)⁻¹ < 1/2 := by
    rw [←one_div]
    exact one_div_lt_one_div_of_lt (by norm_num) (by exact_mod_cast t)
  have b : ρ < 1/4 := by unfold ρ; linarith only [p]
  refine ⟨z,ρ,by unfold ρ; linarith only [q],b,?_⟩
  intro w hw
  suffices ∃ j, liftBox ρ z w j by
    obtain ⟨j,hj⟩ := this
    exact ⟨j,hj,fun l hl => unique_lift (by linarith only [b]) hl hj⟩
  rcases hw with c|c
  · obtain ⟨j,d⟩ := mesh_support t c
    refine ⟨j,fun i => ?_⟩
    have e := abs_le.mp (d i)
    simp only [meshPoint] at e
    have g := abs_le.mp (h i).2
    unfold z ρ
    rw [abs_le]
    constructor <;> linarith only [e.1,e.2,g.1,g.2]
  obtain ⟨j,d⟩ := mesh_support t c
  refine ⟨j+k,fun i => ?_⟩
  have e := abs_le.mp (d i)
  simp only [meshPoint] at e
  have g := abs_le.mp (h i).2
  unfold z ρ
  rw [Pi.add_apply,Int.cast_add,abs_le]
  constructor <;> linarith only [e.1,e.2,g.1,g.2]

theorem apart_mesh (t : 2 < m) {u v : FlatSite m} (a : v-u ∉ forbiddenGrid m) :
    tsupport (meshCell m (meshPoint u)) ×ˢ tsupport (meshCell m (meshPoint v)) ⊆ offPeriods := by
  rintro ⟨w,z⟩ ⟨b,c⟩ ⟨l,h⟩
  obtain ⟨k,e,r⟩ := mesh_displacement (u:=u 0) (v:=v 0) (allowed_axis a 0)
  obtain ⟨i,p⟩ := mesh_support t b
  obtain ⟨j,q⟩ := mesh_support t c
  have d : (l 0:ℝ) = w 0-z 0 := congrFun h 0
  have x := abs_le.mp (p 0)
  have y := abs_le.mp (q 0)
  simp only [meshPoint] at x y
  let s := i 0-j 0-l 0
  have m₀ : (0:ℝ)<(m:ℝ)⁻¹ := by positivity
  have w₀ : |knot (v 0)-knot (u 0)-(s:ℝ)| ≤ 2*(m:ℝ)⁻¹ := by
    unfold s
    rw [Int.cast_sub,Int.cast_sub,abs_le]
    constructor <;> linarith only [d,x.1,x.2,y.1,y.2]
  have o := abs_le.mp w₀
  have f := abs_le.mp r
  have e₁ : (s:ℝ) < (k:ℝ)+1 := by linarith
  have e₂ : (k:ℝ) < (s:ℝ)+1 := by linarith
  have g : s < k+1 := by exact_mod_cast e₁
  have u₁ : k < s+1 := by exact_mod_cast e₂
  rw [show s = k by omega] at w₀
  linarith only [m₀,w₀,e]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.common_mesh
#print axioms XuGap.MagneticGrid.apart_mesh

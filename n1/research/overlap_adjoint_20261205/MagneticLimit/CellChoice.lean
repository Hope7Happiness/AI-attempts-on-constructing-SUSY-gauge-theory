import CellGraph

/-!
# Eliminating the choice of basis at finite width and depth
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
def modeRead (h k : C(UnitBox,ℝ)) (u v : Fields n) :=
  slotPair (sampleBox n h) (sampleBox n k) (asSite u)
    (asSite (gridJ physicalJ u)) (asSite v) (asSite (gridJ physicalJ v))

structure PairedRead (F : Op n) (u v : Fields n) : Prop where
  left : u ∈ missing F
  right : v ∈ missing F
  un : ‖u‖ = 1
  vn : ‖v‖ = 1
  uv : ⟪v,u⟫_ℂ = 0
  uj : ⟪v,gridJ physicalJ u⟫_ℂ = 0

structure FixedLines (s : Selection) (x y : CellSpace) : Prop where
  left : x ∈ continuumSpace s
  right : y ∈ continuumSpace s
  un : ‖x‖ = 1
  vn : ‖y‖ = 1
  uv : ⟪y,x⟫_ℂ = 0
  uj : ⟪y,cellPartner x⟫_ℂ = 0

theorem lines_exist (s : Selection) : ∃ x y, FixedLines s x y := by
  obtain ⟨x,a,y,b,c,d,e,f⟩ := continuum_lines s
  exact ⟨x,y,a,b,c,d,e,f⟩

theorem all_frames {v' u' : Fields n} (g : ready s B n K)
    (q : A ∈ patch (reference s.ε n) ((n:ℝ)⁻¹^4)) (p : PairedRead d.F u v)
    (t : PairedRead d.F u' v') (h k : C(UnitBox,ℝ)) :
    modeRead h k u v = modeRead h k u' v' := by
  obtain ⟨_,a,_,b,_⟩ := native_pair s g d q
  obtain ⟨z,nz,l,w,r⟩ := graph_pairing d a b
  apply mul_left_cancel₀ nz
  exact (r u p.left v p.right p.un p.vn p.uv p.uj (sampleBox n h) (sampleBox n k)).symm.trans
    (r u' t.left v' t.right t.un t.vn t.uv t.uj _ _)

def readRate (s : Selection) (B : ℝ) := convergencePrice s |2*B+s.D|

theorem arbitrary_error (a : FixedLines s x y) (g : ready s B n K)
    (q : A ∈ patch (reference s.ε n) ((n:ℝ)⁻¹^4)) (p : PairedRead d.F u v)
    (r₀ : referenceStart s ≤ n) (r₁ : 7*readRate s B < n)
    (ph : resolves n h r) (pk : resolves n k r) (bh : ‖h‖ ≤ C) (bk : ‖k‖ ≤ C) :
    ‖modeRead h k u v-continuumPair h k x y‖ ≤
      pairError r C (14*(readRate s B*(n:ℝ)⁻¹)) := by
  obtain ⟨i,t⟩ := g.2.1
  have e : gridRange s n := ⟨r₀,i,K,t,g.1⟩
  have z := mode_error e (control_band s g d q)
  have b : 7*(readRate s B*(n:ℝ)⁻¹) < 1 := by
    rw [←mul_assoc,←div_eq_mul_inv,div_lt_iff₀ (Nat.cast_pos.mpr (NeZero.pos _)),one_mul]
    exact r₁
  obtain ⟨w,l,f⟩ := frame_control a.left a.right a.un a.vn a.uv a.uj
    (control_band s g d q) z b
  rw [all_frames g q p (show PairedRead d.F w l from
    ⟨f.left,f.right,f.un,f.vn,f.uv,f.uj⟩)]
  exact frame_pair_error ph pk bh bk a.un a.vn f

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.lines_exist
#print axioms XuGap.MagneticGrid.all_frames
#print axioms XuGap.MagneticGrid.arbitrary_error

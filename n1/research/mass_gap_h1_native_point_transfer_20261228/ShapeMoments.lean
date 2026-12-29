import D4Bridge.AngularSignal
import D4Bridge.SignalRows

/-! Fixed angular shapes with no radial coefficients. Each scalar response is the actual angular moment of one shape. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
attribute [local instance] sphere_compact angularHilbert_finite poleAngles_compact
variable {I V : Type} [AddCommGroup V] [Module ℂ V] {n d : ℕ}

abbrev LocalShapes (V : Type) [AddCommGroup V] [Module ℂ V] (d n : ℕ) :=
  Fin n → ModeInput d →ₗ[ℂ] V →ₗ[ℂ] V →ₗ[ℂ] V

def shapeTable (D : LocalShapes V d n) (c : Fin n → ℝ → ℂ) :
    WilsonTable (AngularHilbert d) V := ⟨n,c,D⟩

def observedShape (D : LocalShapes V d n) (P₀ : Separated I V) (i : I)
    (v w : V) (j : Fin n) : AngleTest :=
  let L := (P₀.eval i).comp (((D j).flip v).flip w)
  ⟨fun ω => L (sphereInput d ω),
    L.toContinuousLinearMap.continuous.comp (continuous_const.prodMk (cartesianModes d).cont)⟩

theorem shape_prediction (D : LocalShapes V d n) (P₀ : Separated I V) (i : I)
    (v w : V) (c : Fin n → ℝ → ℂ) (t : ℝ) :
    (shapeTable D c).prediction (cartesianModes d) P₀ v w i t =
      ∑ j, c j t • observedShape D P₀ i v w j := by
  ext ω
  change (shapeTable D c).observed P₀ i v w t (sphereInput d ω) = _
  rw [WilsonTable.observe]
  simp only [WilsonTable.value,shapeTable,map_sum,map_smul,ContinuousMap.sum_apply,
    ContinuousMap.smul_apply,observedShape,ContinuousMap.coe_mk,LinearMap.comp_apply,
    LinearMap.flip_apply]

def angularLevel (b : Bool) : ℕ := if b then 3 else 1

def angularRow (D : LocalShapes V d n) (P₀ : Separated I V) (A₀ : SiteData I V)
    (i : I) (v w : V) (b : Bool) (z : AngleTest) : SignalRow n where
  level := angularLevel b
  weights := fun j => uniformAngle.moment z (observedShape D P₀ i v w j)
  datum := momentSignal A₀ i v w z

theorem usable_angular (D : LocalShapes V d n) (P₀ : Separated I V) (A₀ : SiteData I V)
    (i : I) (v w : V) (b : Bool) (z : AngleTest) :
    usableRow (angularRow D P₀ A₀ i v w b z) := by
  refine ⟨?_,readable_moment A₀ i v w z⟩
  cases b <;> simp [angularRow,angularLevel]

#print axioms XuGap.NativeSchwartz.LocalShapes
#print axioms XuGap.NativeSchwartz.shapeTable
#print axioms XuGap.NativeSchwartz.observedShape
#print axioms XuGap.NativeSchwartz.shape_prediction
#print axioms XuGap.NativeSchwartz.angularLevel
#print axioms XuGap.NativeSchwartz.angularRow
#print axioms XuGap.NativeSchwartz.usable_angular
end XuGap.NativeSchwartz

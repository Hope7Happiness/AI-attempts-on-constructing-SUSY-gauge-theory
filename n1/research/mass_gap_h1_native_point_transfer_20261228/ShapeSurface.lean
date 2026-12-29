import D4Bridge.ShapeMoments
import D4Bridge.RadialRows

/-! The three surface contractions use the same shapes. The odd and primitive pairs carry one extra radius. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
attribute [local instance] sphere_compact angularHilbert_finite poleAngles_compact
variable {V : Type} [AddCommGroup V] [Module ℂ V] {n d : ℕ}
def shapeN (D : LocalShapes V d n) (ω : UnitSphere₃) (s v : V) (j : Fin n) :=
  D j (sphereInput d ω) v s - D j (sphereInput d ω) s v

def shapeCurrent (D : LocalShapes V d n) (ω : UnitSphere₃) (s v : V) (j : Fin n) :=
  D j (sphereInput d ω) v s + D j (sphereInput d ω) s v

def shapeM (D : LocalShapes V d n) (ω : UnitSphere₃) (s a v w : V) (j : Fin n) :=
  shapeN D ω s w j + shapeCurrent D ω a v j

theorem shape_N (D : LocalShapes V d n) (ω : UnitSphere₃) (s v : V)
    (c : Fin n → ℝ → ℂ) (t : ℝ) :
    (shapeTable D c).gradientAt (cartesianModes d) ω s v t =
      SiteData.rate true t • ∑ j, c j t • shapeN D ω s v j := by
  simp only [WilsonTable.gradientAt, WilsonTable.value, shapeTable, shapeN, sphereInput,
    smul_sub, Finset.sum_sub_distrib, SiteData.rate, if_true]

theorem shape_current (D : LocalShapes V d n) (ω : UnitSphere₃) (s v : V)
    (c : Fin n → ℝ → ℂ) (t : ℝ) :
    (shapeTable D c).rayValue (cartesianModes d) ω s v t =
      SiteData.rate false t • ∑ j, c j t • shapeCurrent D ω s v j := by
  simp [WilsonTable.rayValue, WilsonTable.value, shapeTable, shapeCurrent, sphereInput,
    smul_add, Finset.sum_add_distrib, SiteData.rate]

theorem shape_M (D : LocalShapes V d n) (ω : UnitSphere₃) (s a v w : V)
    (c : Fin n → ℝ → ℂ) (t : ℝ) :
    (shapeTable D c).curlAt (cartesianModes d) ω s a v w t =
      SiteData.rate true t • ∑ j, c j t • shapeM D ω s a v w j := by
  rw [WilsonTable.curlAt, shape_N, shape_current]
  simp [shapeM, smul_add, Finset.sum_add_distrib, SiteData.rate]

#print axioms XuGap.NativeSchwartz.shapeN
#print axioms XuGap.NativeSchwartz.shapeCurrent
#print axioms XuGap.NativeSchwartz.shapeM
#print axioms XuGap.NativeSchwartz.shape_N
#print axioms XuGap.NativeSchwartz.shape_current
#print axioms XuGap.NativeSchwartz.shape_M
end XuGap.NativeSchwartz

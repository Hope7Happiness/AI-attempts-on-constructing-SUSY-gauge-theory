import D4Bridge.PairInsertion
import D4Bridge.CollisionSamples

/-! Read an ordered pair on the common core with the actual spacetime bump. The direction is fixed before the logarithmic radius varies. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}

variable {a w : V} {p q : Bool} {x y : Spatial}

def linearSpacetimePair (C : MultipletChart Z F) (x y : Spatial)
    (u v : J.resolution.smooth) (j : ℕ) : V →ₗ[ℂ] V →ₗ[ℂ] ℂ :=
  if hx : 0 < ‖y-x‖ then
    insertedProduct C x y (spacetimeBump (shortBump
      (mul_pos (inv_pos.mpr physicalUnit.property.1)
        (show 0 < ‖y-x‖/16 by positivity)) j)) u v
  else 0

theorem linear_spacetime_pair (C : MultipletChart Z F) (hs : SingleParity F p s)
    (ha : SingleParity F q a) (x y : Spatial) (u v : J.resolution.smooth) (j : ℕ) :
    linearSpacetimePair C x y u v j s a = coreObservation C x y p q s a u v j := by
  unfold linearSpacetimePair coreObservation
  split_ifs with hx
  · simp only [insertedProduct,LinearMap.mk₂_apply,site_insertion C x _ hs,site_insertion C y _ ha]
  rfl

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
def pairForecast (C : MultipletChart Z F) (O : WilsonTable E V) (e : ℂ × E)
    (u v : J.resolution.smooth) (t : ℝ) : V →ₗ[ℂ] V →ₗ[ℂ] ℂ :=
  LinearMap.mk₂ ℂ (fun a w => C.point (O.value a w e t) u v)
    (by intro a b w; simp only [WilsonTable.value,map_add,LinearMap.add_apply,
        smul_add,Finset.sum_add_distrib,C.point_add])
    (by intro c a w; simp only [WilsonTable.value,map_smul,LinearMap.smul_apply]
        simp_rw [smul_comm _ c,← Finset.smul_sum,C.point_scale,smul_eq_mul])
    (by intro a b w; simp only [WilsonTable.value,map_add,
        smul_add,Finset.sum_add_distrib,C.point_add])
    (by intro c a w; simp only [WilsonTable.value,map_smul]
        simp_rw [smul_comm _ c,← Finset.smul_sum,C.point_scale,smul_eq_mul])

#print axioms XuGap.NativeSchwartz.linearSpacetimePair
#print axioms XuGap.NativeSchwartz.linear_spacetime_pair
#print axioms XuGap.NativeSchwartz.pairForecast
end XuGap.NativeSchwartz

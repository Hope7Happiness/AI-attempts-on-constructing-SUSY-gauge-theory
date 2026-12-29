import CellLimit

/-!
# The range of a norm limit retains the same finite dimension
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 780000
set_option maxRecDepth 4000

open Module Submodule Filter Topology
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {T S : H →L[ℂ] H}
def fixedSpace (T : H →L[ℂ] H) := LinearMap.ker (T.toLinearMap-LinearMap.id)

theorem fixed_iff {x : H} : x ∈ fixedSpace T ↔ T x = x := by
  change T x - x = 0 ↔ _
  exact sub_eq_zero

def fixedTransfer (S T : H →L[ℂ] H) (h : ∀ x, T (T x) = T x) :
    fixedSpace S →ₗ[ℂ] fixedSpace T :=
  (T.toLinearMap.comp (fixedSpace S).subtype).codRestrict _
    (fun x => fixed_iff.mpr (h x))

theorem fixed_injection (h : ∀ x, T (T x) = T x) (a : ‖S-T‖ < 1) :
    Function.Injective (fixedTransfer S T h) := by
  rw [←LinearMap.ker_eq_bot,LinearMap.ker_eq_bot']
  intro x b
  have z : T x = 0 := congrArg Subtype.val b
  have e := (S-T).le_opNorm x
  rw [ContinuousLinearMap.sub_apply,z,sub_zero,fixed_iff.mp x.prop] at e
  by_contra t
  have p : 0 < ‖(x:H)‖ := norm_pos_iff.mpr (fun q => t (Subtype.ext q))
  exact (not_lt.mpr e) (mul_lt_of_lt_one_left p a)

theorem fixed_rank (P : Submodule ℂ H) [FiniteDimensional ℂ P]
    (h : ∀ x, T (T x) = T x) (a : ‖planeProj P-T‖ < 1) :
    FiniteDimensional ℂ (fixedSpace T) ∧ finrank ℂ (fixedSpace T) = finrank ℂ P := by
  have u (x : H) : planeProj P (planeProj P x) = planeProj P x :=
    (plane_fixes P).mpr (plane_image P x)
  have e : fixedSpace (planeProj P) = P := by
    ext
    exact fixed_iff.trans (plane_fixes P)
  haveI : FiniteDimensional ℂ (fixedSpace (planeProj P)) := e.symm ▸ ‹FiniteDimensional ℂ P›
  have t := fixed_injection u (show ‖T-planeProj P‖ < 1 by rw [norm_sub_rev]; exact a)
  haveI := FiniteDimensional.of_injective _ t
  refine ⟨this,?_⟩
  exact (le_antisymm (LinearMap.finrank_le_finrank_of_injective t)
    (LinearMap.finrank_le_finrank_of_injective (fixed_injection h a))).trans (by rw [e])

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.fixed_iff
#print axioms XuGap.MagneticGrid.fixed_injection
#print axioms XuGap.MagneticGrid.fixed_rank

import CellPlane

/-!
# Norm estimate for two projections of equal finite rank
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 780000
set_option maxRecDepth 4000

open Module Submodule Filter Topology
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {P Q : Submodule ℂ H} [FiniteDimensional ℂ P] [FiniteDimensional ℂ Q] {δ : ℝ}

theorem plane_inner {u v : H} :
    ⟪planeProj P u,v⟫_ℂ = ⟪u,planeProj P v⟫_ℂ :=
  P.inner_orthogonalProjection_left_eq_right _ _

theorem projection_cross (p : 0 ≤ δ) (h : reaches Q P δ) (x : H) :
    ‖planeProj Q (planeProj P x-x)‖ ≤ δ*‖x‖ := by
  let y := planeProj Q (planeProj P x-x)
  have t : ⟪y,y⟫_ℂ = ⟪planeProj P y-y,x⟫_ℂ := by
    rw [inner_sub_left,plane_inner (P:=P) (u:=y),←inner_sub_right]
    have u : planeProj Q y = y := (plane_fixes Q).mpr (plane_image _ _)
    exact (plane_inner (P:=Q) (u:=y) (v:=planeProj P x-x)).symm.trans (by rw [u])
  have e : ‖y‖*‖y‖ ≤ ‖y‖*(δ*‖x‖) := by
    calc
      _ = ‖⟪y,y⟫_ℂ‖ := by rw [inner_self_eq_norm_sq_to_K,norm_pow,RCLike.norm_ofReal,
          abs_of_nonneg (norm_nonneg _),sq]
      _ ≤ ‖planeProj P y-y‖*‖x‖ := by rw [t]; exact norm_inner_le_norm _ _
      _ ≤ _ := by
        rw [norm_sub_rev]
        exact (mul_le_mul_of_nonneg_right (reaches_dist h (show y ∈ Q from plane_image _ _))
          (norm_nonneg _)).trans_eq (by ring)
  by_cases a : y = 0
  · change ‖y‖ ≤ _
    rw [a,norm_zero]
    positivity
  exact le_of_mul_le_mul_left e (norm_pos_iff.mpr a)

theorem projection_distance (p : 0 ≤ δ) (a : δ ≤ 1/2)
    (e : finrank ℂ P = finrank ℂ Q) (h : reaches P Q δ) :
    ‖planeProj P-planeProj Q‖ ≤ 3*δ := by
  refine ContinuousLinearMap.opNorm_le_bound _ (by positivity) fun x => ?_
  rw [ContinuousLinearMap.sub_apply]
  refine (norm_sub_le_norm_sub_add_norm_sub _ (planeProj Q (planeProj P x)) _).trans ?_
  rw [←map_sub]
  exact (add_le_add ((reaches_dist h (plane_image P x)).trans
    (mul_le_mul_of_nonneg_left (plane_contract P x) p))
    (projection_cross (by positivity) (reaches_back p a e h) x)).trans_eq (by ring)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.plane_inner
#print axioms XuGap.MagneticGrid.projection_cross
#print axioms XuGap.MagneticGrid.projection_distance

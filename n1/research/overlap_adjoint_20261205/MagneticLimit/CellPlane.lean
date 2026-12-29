import CellTile

/-!
# Directed approximation in one common Hilbert space
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 780000
set_option maxRecDepth 4000

open Module Submodule Filter Topology
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {P Q : Submodule ℂ H} [FiniteDimensional ℂ P] [FiniteDimensional ℂ Q] {δ : ℝ}

def planeProj (P : Submodule ℂ H) [P.HasOrthogonalProjection] : H →L[ℂ] H :=
  P.subtypeL.comp P.orthogonalProjection

def reaches (P Q : Submodule ℂ H) (δ : ℝ) : Prop :=
  ∀ x ∈ P, ∃ y ∈ Q, ‖x-y‖ ≤ δ*‖x‖

theorem reaches_enlarge {P Q : Submodule ℂ H} {r : ℝ} (h : reaches P Q δ) (a : δ ≤ r) :
    reaches P Q r := by
  intro x hx
  obtain ⟨y,q,d⟩ := h x hx
  exact ⟨y,q,d.trans (mul_le_mul_of_nonneg_right a (norm_nonneg _))⟩

theorem plane_contract (P : Submodule ℂ H) [P.HasOrthogonalProjection] (x : H) :
    ‖planeProj P x‖ ≤ ‖x‖ :=
  (P.orthogonalProjection.le_opNorm x).trans
    (mul_le_of_le_one_left (norm_nonneg _) P.orthogonalProjection_norm_le)

theorem plane_image (P : Submodule ℂ H) [P.HasOrthogonalProjection] (x : H) :
    planeProj P x ∈ P := (P.orthogonalProjection x).property

theorem plane_fixes (P : Submodule ℂ H) [P.HasOrthogonalProjection] {x : H} :
    planeProj P x = x ↔ x ∈ P :=
  orthogonalProjection_eq_self_iff

omit [FiniteDimensional ℂ P] in
theorem reaches_dist (h : reaches P Q δ) {x : H} (p : x ∈ P) :
    ‖x-planeProj Q x‖ ≤ δ*‖x‖ := by
  obtain ⟨y,q,e⟩ := h x p
  change ‖x-(Q.orthogonalProjection x:H)‖ ≤ _
  rw [orthogonalProjection_minimal]
  exact (ciInf_le (bddBelow_def.mpr ⟨0,by rintro _ ⟨w,rfl⟩;exact norm_nonneg _⟩)
    (⟨y,q⟩:Q)).trans e

theorem reaches_back (p : 0 ≤ δ) (a : δ ≤ 1/2) (e : finrank ℂ P = finrank ℂ Q)
    (h : reaches P Q δ) : reaches Q P (2*δ) := by
  let L : P →ₗ[ℂ] Q := Q.orthogonalProjection.toLinearMap.comp P.subtype
  have b (u : P) : ‖(u:H) - L u‖ ≤ δ*‖(u:H)‖ := reaches_dist h u.prop
  have d (u : P) : ‖(u:H)‖ ≤ 2*‖(L u:H)‖ := by
    have y := norm_le_norm_add_norm_sub (L u:H) (u:H)
    rw [norm_sub_rev] at y
    linarith only [y,b u,mul_le_mul_of_nonneg_right a (norm_nonneg (u:H))]
  have t : Function.Injective L := by
    rw [←LinearMap.ker_eq_bot,LinearMap.ker_eq_bot']
    intro u hu
    have k := d u
    rw [hu,Submodule.coe_zero,norm_zero,mul_zero] at k
    exact Subtype.ext (norm_le_zero_iff.mp k)
  intro v hv
  obtain ⟨u,y⟩ := (LinearMap.injective_iff_surjective_of_finrank_eq_finrank e).mp t ⟨v,hv⟩
  have w : (L u:H) = v := congrArg Subtype.val y
  refine ⟨u,u.prop,?_⟩
  rw [norm_sub_rev,←w]
  exact (b u).trans ((mul_le_mul_of_nonneg_left (d u) p).trans_eq (by ring))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.reaches_enlarge
#print axioms XuGap.MagneticGrid.plane_contract
#print axioms XuGap.MagneticGrid.plane_image
#print axioms XuGap.MagneticGrid.plane_fixes
#print axioms XuGap.MagneticGrid.reaches_dist
#print axioms XuGap.MagneticGrid.reaches_back

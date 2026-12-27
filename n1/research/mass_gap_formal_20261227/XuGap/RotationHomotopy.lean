import XuGap.RotationFlux

/-!
# The second shell integration and a single primitive for the family

Use the two differentiated identities with a quadratic test times
a first derivative of f. All second derivatives of f cancel in pairs.
-/
noncomputable section
namespace XuGap
variable {V T W : Type*}
  [AddCommGroup V] [Module ℂ V] [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]
  (R : RotationFields V) (F : RotationTests T) (φ : T →ₗ[ℂ] V →ₗ[ℂ] W)

section
variable (hq : ∀ h v, φ h (R.q v) = 0)
  (hp : ∀ i h v, φ h (R.p i v) = -φ (F.p i h) v)
  (hd : ∀ i h v, φ h (R.d i v) = -φ (F.d i h) v)
include hq hp hd

set_option maxHeartbeats 800000 in
theorem RotationFields.flux_vanishes : R.flux F φ = 0 := by
  have d0 := R.dA (φ (F.g (F.pf 1))) (hq _) 0
  have d1 := R.dA (φ (F.g (F.pf 0))) (hq _) 1
  have p0 := R.pA (φ (F.g (F.df 1))) (hq _) 0
  have p1 := R.pA (φ (F.g (F.df 0))) (hq _) 1
  simp only [hd, hp, F.pg_one, F.pg_two, F.dg, F.pd, F.dd, F.pp, map_add, map_sub,
    LinearMap.add_apply, LinearMap.sub_apply] at d0 d1 p0 p1
  rw [R.flux_reduction F φ hq hp hd]
  unfold RotationFields.reducedRow
  linear_combination (norm := module) d0 - d1 - p0 + p1
end

/-- W may be the space of admissible smeared families over all shell
radii. Quotient only after forming those families. -/
theorem RotationFields.flux_primitive (qShell : Module.End ℂ W)
    (hq : ∀ h v, φ h (R.q v) = qShell (φ h v))
    (hp : ∀ i h v, φ h (R.p i v) = -φ (F.p i h) v)
    (hd : ∀ i h v, φ h (R.d i v) = -φ (F.d i h) v) :
    ∃ primitive, qShell primitive = R.flux F φ := by
  let S := LinearMap.range qShell
  let ψ : T →ₗ[ℂ] V →ₗ[ℂ] W ⧸ S :=
    LinearMap.mk₂ ℂ (fun h v => S.mkQ (φ h v))
      (by intros; simp) (by intros; simp) (by intros; simp) (by intros; simp)
  have eq (h : T) (v : V) : ψ h v = S.mkQ (φ h v) := rfl
  have z : R.flux F ψ = 0 := by
    apply R.flux_vanishes
    · intro h v
      rw [eq, hq, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
      exact ⟨φ h v, rfl⟩
    · intro i h v
      rw [eq, hp, map_neg, eq]
    · intro i h v
      rw [eq, hd, map_neg, eq]
  apply LinearMap.mem_range.mp
  change R.flux F φ ∈ S
  rw [← Submodule.Quotient.mk_eq_zero, ← Submodule.mkQ_apply]
  simpa only [RotationFields.flux, RotationFields.fluxRow, map_add, map_sub, eq] using z

#print axioms XuGap.RotationFields.flux_vanishes
#print axioms XuGap.RotationFields.flux_primitive

end XuGap

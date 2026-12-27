import XuGap.RotationTests

/-!
# The first integration by parts in the left rotation flux

The pairing is linear in the shell test and in the field. For the
reduction, take values modulo variations. The four contractions below
use ε₁₂ = 1. The same trace condition on M enters both velocities.
-/
noncomputable section
namespace XuGap
variable {V T W : Type*}
  [AddCommGroup V] [Module ℂ V] [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]
  (R : RotationFields V) (F : RotationTests T) (φ : T →ₗ[ℂ] V →ₗ[ℂ] W)

/-- The two rows of the velocity contracted with the stress flux. -/
def RotationFields.fluxRow (i : Fin 2) : W :=
  (φ (F.ξ₁ i (F.df 1)) (R.Tpp i 0) - φ (F.ξ₁ i (F.df 0)) (R.Tpp i 1)) -
  (φ (F.ξ₁ i (F.pf 1)) (R.Tpm i 0) - φ (F.ξ₁ i (F.pf 0)) (R.Tpm i 1)) +
  (φ (F.ξ₂ i (F.df 1)) (R.Tpm 0 i) - φ (F.ξ₂ i (F.df 0)) (R.Tpm 1 i)) -
  (φ (F.ξ₂ i (F.pf 1)) (R.Tmm i 0) - φ (F.ξ₂ i (F.pf 0)) (R.Tmm i 1))

def RotationFields.flux : W := R.fluxRow F φ 0 + R.fluxRow F φ 1

def RotationFields.reducedRow (i : Fin 2) : W :=
  φ (F.ξ₁ i (F.df 1)) (R.A i 0) - φ (F.ξ₁ i (F.df 0)) (R.A i 1) -
    φ (F.ξ₁ i (F.pf i)) R.v₀

variable (hq : ∀ h v, φ h (R.q v) = 0)
  (hp : ∀ i h v, φ h (R.p i v) = -φ (F.p i h) v)
  (hd : ∀ i h v, φ h (R.d i v) = -φ (F.d i h) v)
include hq hp hd

set_option maxHeartbeats 4000000 in
theorem RotationFields.flux_reduction :
    R.flux F φ = R.reducedRow F φ 0 + R.reducedRow F φ 1 := by
  have pm (h : T) (i k : Fin 2) := R.pm_block (φ h) (hq h) i k
  have mm (h : T) (i k : Fin 2) := R.mm_block (φ h) (hq h) i k
  simp only [RotationFields.flux, RotationFields.fluxRow, RotationFields.reducedRow,
    R.pp_block, pm, mm]
  simp only [RotationFields.L, RotationFields.v₀, map_add, map_sub, map_smul, hp, hd,
    F.p_z_velocity, F.p_y_velocity, F.d_z_velocity, F.d_y_velocity, F.pd, F.pp, F.dd,
    LinearMap.add_apply, LinearMap.smul_apply, eq_neg_of_add_eq_zero_left F.traceless]
  simp only [spinEpsilon, if_true, show (0:Fin 2) ≠ 1 by decide, show (1:Fin 2) ≠ 0 by decide,
    if_false, smul_zero, zero_smul]
  module

#print axioms XuGap.RotationFields.flux_reduction

end XuGap

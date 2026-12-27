import XuGap.RotationBlocks

/-!
# Jets of the cutoff on the shell, Xu Appendix B.1

Only derivatives of the cutoff are used as tests. In particular it is
never necessary to move a derivative from the cutoff across the center.
Coordinates act by multiplication on tests supported off the center.
-/
noncomputable section
namespace XuGap

structure RotationTests (T : Type*) [AddCommGroup T] [Module ℂ T] where
  p : Fin 2 → Module.End ℂ T
  d : Fin 2 → Module.End ℂ T
  z : Fin 2 → Module.End ℂ T
  y : Fin 2 → Module.End ℂ T
  pz : ∀ i k h, p i (z k h) = z k (p i h) + if i = k then h else 0
  py : ∀ i k h, p i (y k h) = y k (p i h)
  dy : ∀ i k h, d i (y k h) = y k (d i h) + if i = k then h else 0
  dz : ∀ i k h, d i (z k h) = z k (d i h)
  pf : Fin 2 → T
  df : Fin 2 → T
  pp : p 1 (pf 0) = p 0 (pf 1)
  dd : d 1 (df 0) = d 0 (df 1)
  pd : ∀ i k, p i (df k) = d k (pf i)
  M : Fin 2 → Fin 2 → ℂ
  traceless : M 0 0 + M 1 1 = 0

variable {T : Type*} [AddCommGroup T] [Module ℂ T] (F : RotationTests T)

def RotationTests.ξ₁ (i : Fin 2) : Module.End ℂ T :=
  F.M i 0 • F.z 0 + F.M i 1 • F.z 1

def RotationTests.ξ₂ (i : Fin 2) : Module.End ℂ T :=
  F.M i 0 • F.y 0 + F.M i 1 • F.y 1

/-- The quadratic g gives Mz = ε p g. -/
def RotationTests.g : Module.End ℂ T :=
  (1/2:ℂ) • (F.z 1 * F.ξ₁ 0 - F.z 0 * F.ξ₁ 1)

theorem RotationTests.p_z_velocity (i k : Fin 2) (h : T) :
    F.p i (F.ξ₁ k h) = F.ξ₁ k (F.p i h) + F.M k i • h := by
  have hi : i = 0 ∨ i = 1 := by omega
  rcases hi with rfl | rfl <;> simp [RotationTests.ξ₁, F.pz] <;> module

theorem RotationTests.d_y_velocity (i k : Fin 2) (h : T) :
    F.d i (F.ξ₂ k h) = F.ξ₂ k (F.d i h) + F.M k i • h := by
  have hi : i = 0 ∨ i = 1 := by omega
  rcases hi with rfl | rfl <;> simp [RotationTests.ξ₂, F.dy] <;> module

theorem RotationTests.p_y_velocity (i k : Fin 2) (h : T) :
    F.p i (F.ξ₂ k h) = F.ξ₂ k (F.p i h) := by
  simp [RotationTests.ξ₂, F.py]

theorem RotationTests.d_z_velocity (i k : Fin 2) (h : T) :
    F.d i (F.ξ₁ k h) = F.ξ₁ k (F.d i h) := by
  simp [RotationTests.ξ₁, F.dz]

theorem RotationTests.dg (i : Fin 2) (h : T) :
    F.d i (F.g h) = F.g (F.d i h) := by
  simp only [RotationTests.g, LinearMap.smul_apply, LinearMap.sub_apply, Module.End.mul_apply,
    map_smul, map_sub, F.dz, F.d_z_velocity]

theorem RotationTests.pg_one (h : T) :
    F.p 0 (F.g h) = F.g (F.p 0 h) - F.ξ₁ 1 h := by
  simp only [RotationTests.g, LinearMap.smul_apply, LinearMap.sub_apply, Module.End.mul_apply,
    map_smul, map_sub, F.pz, F.p_z_velocity, map_add]
  simp [RotationTests.ξ₁, eq_neg_of_add_eq_zero_left F.traceless]
  module

theorem RotationTests.pg_two (h : T) :
    F.p 1 (F.g h) = F.g (F.p 1 h) + F.ξ₁ 0 h := by
  simp only [RotationTests.g, LinearMap.smul_apply, LinearMap.sub_apply, Module.End.mul_apply,
    map_smul, map_sub, F.pz, F.p_z_velocity, map_add]
  simp [RotationTests.ξ₁, eq_neg_of_add_eq_zero_left F.traceless]
  module

#print axioms XuGap.RotationTests.p_z_velocity
#print axioms XuGap.RotationTests.d_y_velocity
#print axioms XuGap.RotationTests.p_y_velocity
#print axioms XuGap.RotationTests.d_z_velocity
#print axioms XuGap.RotationTests.dg
#print axioms XuGap.RotationTests.pg_one
#print axioms XuGap.RotationTests.pg_two

end XuGap

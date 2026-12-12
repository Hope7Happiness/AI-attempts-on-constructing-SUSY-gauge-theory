import Std

/-! Error propagation for a normalized mixed covariance, after clearing
    positive rational denominators. M is the reference self-covariance,
    G is the other self-covariance and X the measured mixed covariance. -/
namespace D05.MixedGram

def magnitude (x : Int) : Int := if 0 ≤ x then x else -x

private theorem band {a m e : Int} (h : magnitude (a-m) ≤ e) :
    m-e ≤ a ∧ a ≤ m+e := by
  unfold magnitude at h
  match (inferInstance : Decidable (0 ≤ a-m)) with
  | .isTrue pos => rw [if_pos pos] at h; constructor <;> omega
  | .isFalse neg => rw [if_neg neg] at h; constructor <;> omega

/-- The common quarter-size error gives positivity for both measured
    entries and the sharp squared-correlation floor 9/20. -/
theorem ratio_floor (M G X e : Int) (hm : 0 < M) (_he : 0 ≤ e) (hquarter : 4*e ≤ M)
    (hx : magnitude (X-M) ≤ e) (hg : magnitude (G-M) ≤ e) :
    0 < G ∧ 0 < X ∧ 9*(M*G) ≤ 20*(X*X) := by
  obtain ⟨hxl,hxu⟩ := band hx
  obtain ⟨hgl,hgu⟩ := band hg
  have hx4 : 3*M ≤ 4*X := by omega
  have hg4 : 4*G ≤ 5*M := by omega
  have hsq := Int.mul_self_le_mul_self (show 0 ≤ 3*M by omega) hx4
  have pair (k z : Int) : (k*z)*(k*z) = (k*k)*(z*z) := by ac_rfl
  rw [pair 3 M, pair 4 X, show (3:Int)*3=9 by decide, show (4:Int)*4=16 by decide] at hsq
  have hp := Int.mul_le_mul_of_nonneg_left hg4 (show 0 ≤ M by omega)
  have rearr (k z : Int) : M*(k*z) = k*(M*z) := by ac_rfl
  rw [rearr 4 G, rearr 5 M] at hp
  constructor; · omega
  constructor <;> omega

/-- The requested correlation is at least 1/2 when read as X/sqrt(M G).
    All arithmetic here is before division and square roots. -/
theorem half_correlation (M G X e : Int) (hm : 0 < M) (he : 0 ≤ e) (hquarter : 4*e ≤ M)
    (hx : magnitude (X-M) ≤ e) (hg : magnitude (G-M) ≤ e) :
    0 < G ∧ 0 < X ∧ M*G ≤ 4*(X*X) := by
  obtain ⟨hG,hX,hfloor⟩ := ratio_floor M G X e hm he hquarter hx hg
  have hp := Int.mul_nonneg (Int.le_of_lt hm) (Int.le_of_lt hG)
  constructor; · omega
  constructor <;> omega

/-- The determinant error is controlled even before assuming a positive
    Gram determinant for the physical reflected state. -/
theorem determinant_error (M G X e : Int) (hm : 0 < M) (he : 0 ≤ e) (hquarter : 4*e ≤ M)
    (hx : magnitude (X-M) ≤ e) (hg : magnitude (G-M) ≤ e) :
    magnitude (X*X-M*G) ≤ 3*(M*e) + e*e := by
  obtain ⟨hxl,hxu⟩ := band hx
  obtain ⟨hgl,hgu⟩ := band hg
  have lox := Int.mul_self_le_mul_self (show 0 ≤ M-e by omega) hxl
  have hix := Int.mul_self_le_mul_self (show 0 ≤ X by omega) hxu
  have log := Int.mul_le_mul_of_nonneg_left hgl (show 0 ≤ M by omega)
  have hig := Int.mul_le_mul_of_nonneg_left hgu (show 0 ≤ M by omega)
  have esq := Int.mul_nonneg he he
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub, Int.mul_comm e M] at lox hix log hig
  unfold magnitude
  match (inferInstance : Decidable (0 ≤ X*X-M*G)) with
  | .isTrue pos => rw [if_pos pos]; omega
  | .isFalse neg => rw [if_neg neg]; omega

/-- The stronger floor can be attained even by a strictly positive Gram matrix. -/
theorem sharp_corner :
    let M : Int := 4
    let G : Int := 5
    let X : Int := 3
    let e : Int := 1
    4*e = M ∧ magnitude (X-M) = e ∧ magnitude (G-M) = e ∧
    0 < M*G-X*X ∧ 9*(M*G)=20*(X*X) := by decide

#print axioms ratio_floor
#print axioms half_correlation
#print axioms determinant_error
#print axioms sharp_corner
end D05.MixedGram

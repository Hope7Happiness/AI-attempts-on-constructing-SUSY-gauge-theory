import XuGap.InnerBoost

/-!
# Weights of the rotated extremal spin tensors

The two spinors (1,z) and (-conj z,1) are the orthogonal frame
before division by their common norm. The dotted action is the
complex conjugate action. The source dimensions are twice the
spins plus one.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

open scoped ComplexConjugate

def spinLine (z : ℂ) : Fin 2 → ℂ := ![1,z]

def spinOther (z : ℂ) : Fin 2 → ℂ := ![-conj z,1]

def spinBoost (η : ℝ) (z : ℂ) (u : Fin 2 → ℂ) :=
  ((Real.exp (η/2) : ℂ) * ((u 0 + conj z * u 1) / (1+conj z*z))) • spinLine z +
    ((Real.exp (-η/2) : ℂ) * ((u 1 - z * u 0) / (1+conj z*z))) • spinOther z

theorem spin_det (z : ℂ) :
    spinLine z 0 * spinOther z 1 - spinLine z 1 * spinOther z 0 =
      ((1+Complex.normSq z:ℝ) : ℂ) := by
  change 1*1-z*(-conj z) = _
  rw [Complex.ofReal_add,Complex.ofReal_one,Complex.normSq_eq_conj_mul_self]
  ring

theorem spin_nonzero (z : ℂ) : 1+conj z*z ≠ 0 := by
  rw [← Complex.normSq_eq_conj_mul_self,← Complex.ofReal_one,← Complex.ofReal_add]
  exact_mod_cast (show (1:ℝ)+Complex.normSq z ≠ 0 from
    (add_pos_of_pos_of_nonneg zero_lt_one (Complex.normSq_nonneg z)).ne')

theorem spin_eigen (η : ℝ) (z : ℂ) :
    spinBoost η z (spinLine z) = (Real.exp (η/2) : ℂ) • spinLine z ∧
    spinBoost η z (spinOther z) = (Real.exp (-η/2) : ℂ) • spinOther z := by
  have h := spin_nonzero z
  have e : 1-z*(-conj z) = 1+conj z*z := by ring
  simp only [spinBoost,show spinLine z 0 = 1 from rfl,show spinLine z 1 = z from rfl,
    show spinOther z 0 = -conj z from rfl,show spinOther z 1 = 1 from rfl,
    mul_one,sub_self,zero_div,mul_zero,zero_smul,div_self h,e,neg_add_cancel,
    add_zero,zero_add,and_self]

def spinPowers (m n : ℕ) (u v : Fin 2 → ℂ) : SpinSlots (m+1) (n+1) :=
  fun i => ((u 0)^(m-i.1.val)*(u 1)^i.1.val) * ((v 0)^(n-i.2.val)*(v 1)^i.2.val)

theorem spin_scale (m : ℕ) (i : Fin (m+1)) (c : ℂ) (u : Fin 2 → ℂ) :
    ((c • u) 0)^(m-i.val)*((c • u) 1)^i.val =
      c^m * ((u 0)^(m-i.val)*(u 1)^i.val) := by
  simp only [Pi.smul_apply,smul_eq_mul,mul_pow]
  rw [mul_mul_mul_comm,← pow_add,Nat.sub_add_cancel (Nat.lt_succ_iff.mp i.isLt)]

theorem spin_extremal (m n : ℕ) (z : ℂ) :
    spinPowers m n (spinLine z) (spinLine (conj z)) = extremal (m+1) (n+1) z := by
  funext i
  simp [spinPowers,spinLine,extremal]

theorem extremal_weight (m n : ℕ) (η : ℝ) (z : ℂ) :
    spinPowers m n (spinBoost η z (spinLine z))
      (spinBoost η (conj z) (spinLine (conj z))) =
      (Real.exp (η*((m:ℝ)/2+(n:ℝ)/2)) : ℂ) • extremal (m+1) (n+1) z := by
  rw [(spin_eigen _ _).1,(spin_eigen _ _).1,← spin_extremal]
  funext i
  rw [Pi.smul_apply,smul_eq_mul]
  unfold spinPowers
  rw [spin_scale m i.1,spin_scale n i.2,mul_mul_mul_comm,← Complex.ofReal_pow,
    ← Complex.ofReal_pow,← Complex.ofReal_mul,← Real.exp_nat_mul,← Real.exp_nat_mul,← Real.exp_add]
  congr 3
  ring

#print axioms XuGap.spin_det
#print axioms XuGap.spin_nonzero
#print axioms XuGap.spin_eigen
#print axioms XuGap.spin_scale
#print axioms XuGap.spin_extremal
#print axioms XuGap.extremal_weight

end XuGap

import XuGap.DottedDeterminant
import XuGap.HookDirections
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.LinearCombination

noncomputable section
open scoped ComplexConjugate
namespace XuGap

/-- Actual inverse of the normalized dotted frame [conj u,
oppositeColumn u]. This is a compact determinant-one frame change
on the dotted factor only, not a chosen physical Lorentz lift. -/
def nativeInverseDottedFrame (u : WeylPair) : Module.End ℂ WeylPair where
  toFun x := ![u 0*x 0+u 1*x 1,-conj (u 1)*x 0+conj (u 0)*x 1]
  map_add' x y := by ext i; fin_cases i <;> simp <;> ring
  map_smul' c x := by ext i; fin_cases i <;> simp <;> ring

def nativeForwardDottedFrame (u : WeylPair) : Module.End ℂ WeylPair where
  toFun x := ![conj (u 0)*x 0-u 1*x 1,conj (u 1)*x 0+u 0*x 1]
  map_add' x y := by ext i; fin_cases i <;> simp <;> ring
  map_smul' c x := by ext i; fin_cases i <;> simp <;> ring

theorem nativeDottedFrame_norm {u : WeylPair} (hu : spinRay u 0=1) :
    u 0*conj (u 0)+u 1*conj (u 1)=1 := by
  rw [spinRay_time] at hu
  rw [Complex.mul_conj,Complex.mul_conj,← Complex.ofReal_add,hu,Complex.ofReal_one]

theorem nativeInverseDottedFrame_first {u : WeylPair} (hu : spinRay u 0=1) :
    nativeInverseDottedFrame u (conj u) = spinUnit 0 := by
  ext i
  fin_cases i
  · simpa [nativeInverseDottedFrame,spinUnit,Pi.single_apply] using nativeDottedFrame_norm hu
  · simp [nativeInverseDottedFrame,spinUnit,Pi.single_apply]; ring

theorem nativeInverseDottedFrame_second {u : WeylPair} (hu : spinRay u 0=1) :
    nativeInverseDottedFrame u (oppositeColumn u) = spinUnit 1 := by
  ext i
  fin_cases i
  · simp [nativeInverseDottedFrame,oppositeColumn,spinUnit,Pi.single_apply]; ring
  · simp [nativeInverseDottedFrame,oppositeColumn,spinUnit,Pi.single_apply]
    rw [mul_comm (conj (u 1)),mul_comm (conj (u 0)),add_comm]
    exact nativeDottedFrame_norm hu

theorem nativeDottedFrame_inverse {u : WeylPair} (hu : spinRay u 0=1) (x : WeylPair) :
    nativeInverseDottedFrame u (nativeForwardDottedFrame u x)=x ∧
      nativeForwardDottedFrame u (nativeInverseDottedFrame u x)=x := by
  have h := nativeDottedFrame_norm hu
  constructor
  · ext i
    fin_cases i
    · simp [nativeInverseDottedFrame,nativeForwardDottedFrame]
      linear_combination (x 0)*h
    · simp [nativeInverseDottedFrame,nativeForwardDottedFrame]
      linear_combination (x 1)*h
  · ext i
    fin_cases i
    · simp [nativeInverseDottedFrame,nativeForwardDottedFrame]
      linear_combination (x 0)*h
    · simp [nativeInverseDottedFrame,nativeForwardDottedFrame]
      linear_combination (x 1)*h

def nativeDottedFrameEquiv (u : WeylPair) (hu : spinRay u 0=1) : WeylPair ≃ₗ[ℂ] WeylPair :=
  { toLinearMap := nativeInverseDottedFrame u
    invFun := nativeForwardDottedFrame u
    left_inv := fun x=>(nativeDottedFrame_inverse hu x).2
    right_inv := fun x=>(nativeDottedFrame_inverse hu x).1 }

def nativeDottedFrameMatrix (u : WeylPair) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![u 0,u 1; -conj (u 1),conj (u 0)]

theorem nativeDottedFrameMatrix_read (u x : WeylPair) :
    (nativeDottedFrameMatrix u).mulVec x = nativeInverseDottedFrame u x := by
  ext i
  fin_cases i <;> simp [nativeDottedFrameMatrix,nativeInverseDottedFrame,
    Matrix.mulVec,dotProduct,Fin.sum_univ_two]

theorem nativeDottedFrameMatrix_det {u : WeylPair} (hu : spinRay u 0=1) :
    (nativeDottedFrameMatrix u).det=1 := by
  rw [Matrix.det_fin_two]
  change u 0*conj (u 0)-u 1*(-conj (u 1))=1
  rw [mul_neg,sub_neg_eq_add,nativeDottedFrame_norm hu]

theorem nativeDottedFrameMatrix_star (u x : WeylPair) :
    (nativeDottedFrameMatrix u).conjTranspose.mulVec x = nativeForwardDottedFrame u x := by
  ext i
  fin_cases i <;> simp [nativeDottedFrameMatrix,nativeForwardDottedFrame,
    Matrix.mulVec,dotProduct,Fin.sum_univ_two,sub_eq_add_neg]

theorem nativeDottedFrameMatrix_unitary {u : WeylPair} (hu : spinRay u 0=1) :
    (nativeDottedFrameMatrix u).conjTranspose * nativeDottedFrameMatrix u=1 := by
  apply Matrix.ext
  intro i j
  have h := congrFun (nativeDottedFrame_inverse hu (spinUnit j)).2 i
  rw [← nativeDottedFrameMatrix_read,← nativeDottedFrameMatrix_star,
    Matrix.mulVec_mulVec] at h
  simpa [Matrix.mulVec,spinUnit,dotProduct,Pi.single_apply] using h

#print axioms XuGap.nativeDottedFrameMatrix_det
#print axioms XuGap.nativeDottedFrameMatrix_unitary
#print axioms XuGap.nativeDottedFrame_norm
#print axioms XuGap.nativeInverseDottedFrame_first
#print axioms XuGap.nativeInverseDottedFrame_second
#print axioms XuGap.nativeDottedFrame_inverse
#print axioms XuGap.nativeDottedFrameEquiv
end XuGap

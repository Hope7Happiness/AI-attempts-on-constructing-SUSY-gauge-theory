import XuGap.ScaledPairFrame

/-!
# The two fixed terms at separation one

The higher dotted-spin primitive is a finite sum. The derivative
is applied to the test of each term before taking its norm.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

variable {P : ℝ → H →L[ℂ] H} {Ω : H}
    {S : ℝ} {A B : ℝ → ℝ → H →L[ℂ] H}

variable [CompleteSpace H] {χ : CompactTransfer} {v : Momentum}
    {R : ℝ} {w : ℂ} {Q : ℝ → H →L[ℂ] H}
    {M : ℝ → ℝ → ℝ → H →L[ℂ] H}
    {W Y Z : ℝ → ℝ → H →L[ℂ] H}
    {O V : Type} [Ring O] [Algebra ℂ O] [NormedAddCommGroup V] [NormedSpace ℝ V]

structure UnitTerms (P : ℝ → H →L[ℂ] H) (Ω : H) (S : ℝ)
    (χ : CompactTransfer) (v : Momentum)
    (Z Y : ℝ → ℝ → H →L[ℂ] H) where
  X : ℝ → Momentum → H →L[ℂ] H
  K : ℝ
  frame : EvenShellFamily P Ω 2 K v X
  exactPart : ∀ E, 0 < E → E ≤ 1 → ∀ s, 0 < s → s ≤ S →
    Z E s = shellRead χ.test (s*E) (X E)
  n : ℕ
  j : Fin n → ℝ
  weight : ∀ i, 3/2 ≤ j i
  L : Fin n → ℝ
  c : Fin n → ℂ
  A : Fin n → ℝ → Momentum → H →L[ℂ] H
  B : Fin n → ℝ → Momentum → H →L[ℂ] H
  point : ∀ i, OddShellFamily P Ω (j i) (L i) (A i)
  regular : ∀ i E, 0 < E → E ≤ 1 → RegularBand (B i E)
  deriv : ∀ i E, 0 < E → E ≤ 1 → ∀ x, HasLineDerivAt ℝ (A i E) (B i E x) x v
  high : ∀ E, 0 < E → E ≤ 1 → ∀ s, 0 < s → s ≤ S →
    Y E s = ∑ i, c i • shellRead χ.test (s*E) (B i E)

variable (u : UnitTerms P Ω S χ v Z Y)
include u

theorem UnitTerms.primitive (p : TransferPatch χ v R) :
    ShellEstimate P Ω S 3 (1/2) Z := by
  have h := u.frame.shell p S
  rw [show (2:ℝ)+1 = 3 by norm_num] at h
  exact h.congr (fun E he hu s hs ht => (u.exactPart E he hu s hs ht).symm)

theorem UnitTerms.point_derivative (p : TransferPatch χ v R) :
    ShellEstimate P Ω S (7/2) (5/2) Y := by
  have h (i : Fin u.n) :=
    (u.point i).high p (u.weight i) (u.regular i) (u.deriv i) S
  exact (ShellEstimate.finite_sum h u.c).congr
    (fun E he hu s hs ht => (u.high E he hu s hs ht).symm)

#print axioms XuGap.UnitTerms.primitive
#print axioms XuGap.UnitTerms.point_derivative

end XuGap

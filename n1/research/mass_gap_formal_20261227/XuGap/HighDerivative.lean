import XuGap.FieldShell

/-!
# The derivative of a high-spin point term
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

variable {P : ℝ → H →L[ℂ] H} {Ω : H}
    {S a b c d : ℝ} {A B : ℝ → ℝ → H →L[ℂ] H}

variable [CompleteSpace H] {χ : CompactTransfer} {v : Momentum}
    {R j K : ℝ} {F G : ℝ → Momentum → H →L[ℂ] H}

def CompactTransfer.directional (χ : CompactTransfer) (v : Momentum) : CompactTransfer where
  f k := χ.f k * (⟪k,v⟫_ℝ : ℂ)
  smooth := χ.smooth.mul (Complex.ofRealCLM.contDiff.comp (contDiff_id.inner ℝ contDiff_const))
  compact := χ.compact.mul_right

theorem CompactTransfer.directional_apply (χ : CompactTransfer) (v k : Momentum) :
    χ.test k * (⟪k,v⟫_ℝ : ℂ) = (χ.directional v).test k := rfl

theorem TransferPatch.directional (p : TransferPatch χ v R) (k : Momentum)
    (hk : (χ.directional v).test k ≠ 0) : ‖k‖ ≤ R := by
  rw [← CompactTransfer.directional_apply] at hk
  exact p.bdd k (left_ne_zero_of_mul hk)

theorem OddShellFamily.high (p : TransferPatch χ v R)
    (u : OddShellFamily P Ω j K F) (hj : 3/2 ≤ j)
    (reg : ∀ E, 0 < E → E ≤ 1 → RegularBand (G E))
    (df : ∀ E, 0 < E → E ≤ 1 → ∀ x, HasLineDerivAt ℝ (F E) (G E x) x v) (S : ℝ) :
    ShellEstimate P Ω S (7/2) (5/2) (fun E s => shellRead χ.test (s*E) (G E)) := by
  have h := (u.shell p.pos p.directional S).derivative
  refine (h.weaken (c := 7/2) (d := 5/2) (by linarith) (by norm_num)).congr ?_
  intro E he hu s hs _
  exact (shell_derivative_eq (u.regular E he hu) (reg E he hu) (df E he hu)
    (mul_pos hs he) (χ.directional_apply v)).symm

omit [CompleteSpace H] in
theorem ShellEstimate.finite_sum {ι : Type*} [Fintype ι]
    {X : ι → ℝ → ℝ → H →L[ℂ] H}
    (h : ∀ i, ShellEstimate P Ω S a b (X i)) (z : ι → ℂ) :
    ShellEstimate P Ω S a b (fun E s => ∑ i, z i • X i E s) := by
  choose C hc hu using fun i => (h i).bound
  refine ⟨⟨∑ i, ‖z i‖*C i,Finset.sum_nonneg fun i _ =>
    mul_nonneg (norm_nonneg _) (hc i),fun E he he' s hs hs' => ?_⟩,fun s hs ht => ?_⟩
  · rw [Finset.sum_mul, Finset.sum_mul]
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ => ?_)
    rw [norm_smul (z i) (X i E s),mul_assoc, mul_assoc]
    exact mul_le_mul_of_nonneg_left ((hu i E he he' s hs hs').trans_eq (mul_assoc _ _ _))
      (norm_nonneg _)
  have w := strict_sum z (fun i => (h i).strict s hs ht)
  simpa only [← vacuumRead_apply,map_sum,map_smul] using w

#print axioms XuGap.CompactTransfer.directional_apply
#print axioms XuGap.TransferPatch.directional
#print axioms XuGap.OddShellFamily.high
#print axioms XuGap.ShellEstimate.finite_sum

end XuGap

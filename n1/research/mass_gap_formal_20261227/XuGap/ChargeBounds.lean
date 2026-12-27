import XuGap.ChargeSpectrum

/-!
# Bounded charge maps and the two orders of a variation, Xu §3

Energy cutoffs are on the ambient Hilbert space, whereas the original
operators act on one dense submodule. The derivative of a field is a
form. Only its bounded block occurs in the norm estimate.
-/
noncomputable section
open scoped InnerProductSpace
namespace XuGap
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {D : Submodule ℂ H} {P : ℝ → H →L[ℂ] H} {G : Module.End ℂ D} {E F : ℝ}

def EnergyCut.core (r : EnergyCut G P) (he : 0 ≤ E) : H →ₗ[ℂ] D :=
  (P E).toLinearMap.codRestrict D (r.domain E he)

theorem EnergyCut.core_fixed (r : EnergyCut G P) (he : 0 ≤ E) (x : H) :
    P E (r.core he x) = (r.core he x : H) := r.idem E he x

theorem EnergyCut.core_contract (r : EnergyCut G P) (he : 0 ≤ E) (x : H) :
    ‖r.core he x‖ ≤ ‖x‖ := by
  simpa only [one_mul] using (P E).le_of_opNorm_le (r.contract E he) x

theorem Superalgebra.on_cut (S : Superalgebra D) (r : EnergyCut (S.P 0) P)
    (he : 0 ≤ E) (i : Fin 2) (x : H) :
    ‖S.Q i (r.core he x)‖ ≤ 2 * Real.sqrt E * ‖x‖ ∧
    ‖S.bar i (r.core he x)‖ ≤ 2 * Real.sqrt E * ‖x‖ := by
  have h := S.charge_bound _ i he (r.low E he _ (r.core_fixed he x))
  have hc := mul_le_mul_of_nonneg_left (r.core_contract he x)
    (by positivity : 0 ≤ 2 * Real.sqrt E)
  exact ⟨h.1.trans hc,h.2.trans hc⟩

def Superalgebra.cutQ (S : Superalgebra D) (r : EnergyCut (S.P 0) P)
    (he : 0 ≤ E) (i : Fin 2) : H →L[ℂ] H :=
  (D.subtype.comp ((S.Q i).comp (r.core he))).mkContinuous (2 * Real.sqrt E)
    (fun x => (S.on_cut r he i x).1)

def Superalgebra.cutBar (S : Superalgebra D) (r : EnergyCut (S.P 0) P)
    (he : 0 ≤ E) (i : Fin 2) : H →L[ℂ] H :=
  (D.subtype.comp ((S.bar i).comp (r.core he))).mkContinuous (2 * Real.sqrt E)
    (fun x => (S.on_cut r he i x).2)

theorem Superalgebra.op_norm (S : Superalgebra D) (r : EnergyCut (S.P 0) P)
    (he : 0 ≤ E) (i : Fin 2) :
    ‖S.cutQ r he i‖ ≤ 2 * Real.sqrt E ∧ ‖S.cutBar r he i‖ ≤ 2 * Real.sqrt E := by
  exact ⟨(S.cutQ r he i).opNorm_le_bound (by positivity) fun x => (S.on_cut r he i x).1,
    (S.cutBar r he i).opNorm_le_bound (by positivity) fun x => (S.on_cut r he i x).2⟩

theorem Superalgebra.cut_adjoint [CompleteSpace H] (S : Superalgebra D)
    (r : EnergyCut (S.P 0) P) (he : 0 ≤ E) (i : Fin 2) :
    ContinuousLinearMap.adjoint (S.cutQ r he i) = S.cutBar r he i := by
  apply ContinuousLinearMap.ext
  intro x
  apply ext_inner_left ℂ
  intro y
  have hx := (S.preserve r he (r.core_fixed he x) i).2
  have hy := (S.preserve r he (r.core_fixed he y) i).1
  rw [ContinuousLinearMap.adjoint_inner_right]
  change ⟪(S.Q i (r.core he y) : H),x⟫_ℂ = ⟪y,(S.bar i (r.core he x) : H)⟫_ℂ
  rw [← hy, ← hx, r.hermitian E he, ← r.hermitian E he y]
  exact S.adj i (r.core he y) (r.core he x)

theorem Superalgebra.cut_mixed (S : Superalgebra D) (r : EnergyCut (S.P 0) P)
    (he : 0 ≤ E) (i j : Fin 2) (x : H) :
    (S.cutQ r he i * S.cutBar r he j + S.cutBar r he j * S.cutQ r he i) x =
    (2 : ℂ) • (bispinor S.P i j (r.core he x) : H) := by
  have hq : r.core he (S.cutQ r he i x) = S.Q i (r.core he x) :=
    Subtype.ext (S.preserve r he (r.core_fixed he x) i).1
  have hb : r.core he (S.cutBar r he j x) = S.bar j (r.core he x) :=
    Subtype.ext (S.preserve r he (r.core_fixed he x) j).2
  change (S.Q i (r.core he (S.cutBar r he j x)) : H) +
    (S.bar j (r.core he (S.cutQ r he i x)) : H) = _
  rw [hq,hb, ← Submodule.coe_add, ← Module.End.mul_apply, ← Module.End.mul_apply,
      ← LinearMap.add_apply, S.mixed, LinearMap.smul_apply, Submodule.coe_smul]

/-- The signs +1 and -1 give a commutator and anticommutator, respectively. -/
theorem variation_bound (A B U : H →L[ℂ] H) {z : ℂ} (hz : ‖z‖ ≤ 1)
    (ha : ‖A‖ ≤ 2 * Real.sqrt E) (hb : ‖B‖ ≤ 2 * Real.sqrt F) :
    ‖A * U - z • (U * B)‖ ≤ 2 * (Real.sqrt E + Real.sqrt F) * ‖U‖ := by
  refine (norm_sub_le _ _).trans ?_
  rw [show ‖z • (U * B)‖ = ‖z‖ * ‖U * B‖ from norm_smul z (U * B)]
  have h₁ := (norm_mul_le A U).trans (mul_le_mul_of_nonneg_right ha (norm_nonneg _))
  have h₂ := (norm_mul_le U B).trans (mul_le_mul_of_nonneg_left hb (norm_nonneg _))
  have h₃ := mul_le_of_le_one_left (norm_nonneg (U * B)) hz
  linarith

/-- The variation is given as a form on the compressed states. The lower
charge can act on the ket, the upper adjoint can act on the bra. -/
theorem Superalgebra.variation [CompleteSpace H] (S : Superalgebra D) (r : EnergyCut (S.P 0) P)
    (he : 0 ≤ E) (hf : 0 ≤ F) (i : Fin 2) (U V : H →L[ℂ] H) {z : ℂ} (hz : ‖z‖ ≤ 1)
    (move : ∀ x y : H, ⟪x,V y⟫_ℂ =
      ⟪(S.bar i (r.core he x) : H),U y⟫_ℂ - z * ⟪x,U (S.Q i (r.core hf y))⟫_ℂ) :
    ‖V‖ ≤ 2 * (Real.sqrt E + Real.sqrt F) * ‖U‖ := by
  have h : V = S.cutQ r he i * U - z • (U * S.cutQ r hf i) := by
    apply ContinuousLinearMap.ext
    intro y
    apply ext_inner_left ℂ
    intro x
    rw [move, ContinuousLinearMap.sub_apply, ContinuousLinearMap.smul_apply,
      ContinuousLinearMap.mul_apply, ContinuousLinearMap.mul_apply, inner_sub_right,
      inner_smul_right, ← ContinuousLinearMap.adjoint_inner_left (S.cutQ r he i), S.cut_adjoint]
    rfl
  rw [h]
  exact variation_bound _ _ _ hz (S.op_norm r he i).1 (S.op_norm r hf i).1

theorem Superalgebra.bar_variation [CompleteSpace H] (S : Superalgebra D) (r : EnergyCut (S.P 0) P)
    (he : 0 ≤ E) (hf : 0 ≤ F) (i : Fin 2) (U V : H →L[ℂ] H) {z : ℂ} (hz : ‖z‖ ≤ 1)
    (move : ∀ x y : H, ⟪x,V y⟫_ℂ =
      ⟪(S.Q i (r.core he x) : H),U y⟫_ℂ - z * ⟪x,U (S.bar i (r.core hf y))⟫_ℂ) :
    ‖V‖ ≤ 2 * (Real.sqrt E + Real.sqrt F) * ‖U‖ := by
  have h : V = S.cutBar r he i * U - z • (U * S.cutBar r hf i) := by
    apply ContinuousLinearMap.ext
    intro y
    apply ext_inner_left ℂ
    intro x
    rw [move, ContinuousLinearMap.sub_apply, ContinuousLinearMap.smul_apply,
      ContinuousLinearMap.mul_apply, ContinuousLinearMap.mul_apply, inner_sub_right,
      inner_smul_right, ← S.cut_adjoint r he i, ContinuousLinearMap.adjoint_inner_right]
    rfl
  rw [h]
  exact variation_bound _ _ _ hz (S.op_norm r he i).2 (S.op_norm r hf i).2

#print axioms XuGap.Superalgebra.bar_variation
#print axioms XuGap.EnergyCut.core_fixed
#print axioms XuGap.EnergyCut.core_contract
#print axioms XuGap.Superalgebra.on_cut
#print axioms XuGap.Superalgebra.op_norm
#print axioms XuGap.Superalgebra.cut_adjoint
#print axioms XuGap.Superalgebra.cut_mixed
#print axioms XuGap.variation_bound
#print axioms XuGap.Superalgebra.variation

end XuGap

import XuGap.FixedTransfer

/-!
# From translated compressions and strong spectral exhaustion

Keep only the time derivative of the two bounded translation groups.
A compactly smeared Ward identity tested on vectors and finite energy
intervals supplies the sum in SmearedWard.
-/

noncomputable section
open Filter Topology
namespace XuGap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

theorem block_norm (P D Q : H →L[ℂ] H) (hp : ‖P‖ ≤ 1) (hq : ‖Q‖ ≤ 1) :
    ‖P * D * Q‖ ≤ ‖D‖ := by
  have h := (norm_mul_le P D).trans (mul_le_mul_of_nonneg_right hp (norm_nonneg D))
  rw [one_mul] at h
  simpa only [mul_one] using (norm_mul_le (P * D) Q).trans
    (mul_le_mul h hq (norm_nonneg Q) (norm_nonneg D))

set_option synthInstance.maxHeartbeats 90000 in
/-- The left and right time factors have opposite infinitesimal generators. -/
theorem translated_compression {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (v : X) (P Q : X → H →L[ℂ] H) (D A B : H →L[ℂ] H)
    {R M a b h : ℝ} (hd : ‖D‖ ≤ M) (hp : ∀ x, ‖P x‖ ≤ 1) (hq : ∀ x, ‖Q x‖ ≤ 1)
    (cp : Continuous P) (cq : Continuous Q)
    (dp : ∀ x, HasLineDerivAt ℝ P ((Complex.I * (R:ℂ)) • (A * P x)) x v)
    (dq : ∀ x, HasLineDerivAt ℝ Q (-(Complex.I * (R:ℂ)) • (Q x * B)) x v)
    (ha : ∀ w, a * ‖w‖ ≤ ‖A w‖) (hb : ‖B‖ ≤ b) (hg : h ≤ a - b) :
    TranslatedBlock v R M h (fun x => P x * D * Q x) := by
  refine ⟨(cp.mul continuous_const).mul cq,
    fun x => (block_norm (P x) D (Q x) (hp x) (hq x)).trans hd,
    A,B,a,b,ha,hb,hg,?_⟩
  intro x
  have hl := dp x
  have hr := dq x
  unfold HasLineDerivAt at hl hr ⊢
  have hdif := (hl.mul_const D).mul hr
  change HasDerivAt (fun t : ℝ => P (x + t • v) * D * Q (x + t • v)) ((Complex.I * (R:ℂ)) •
    (A * (P x * D * Q x) - P x * D * Q x * B)) _
  simpa only [zero_smul, add_zero, smul_mul_assoc, mul_smul_comm, neg_smul, smul_sub,
    sub_eq_add_neg, mul_assoc, mul_neg, smul_add, smul_neg] using hdif

variable [CompleteSpace H]

/-- Recover an operator identity from its strongly converging partial sums
once the series of norms has been paid. -/
theorem sum_by_vectors (U : ℕ → H →L[ℂ] H) (A : H →L[ℂ] H)
    (summ : Summable U)
    (strong : ∀ v, Tendsto (fun s => ∑ j ∈ Finset.range s, U j v) atTop (𝓝 (A v))) :
    A = ∑' j, U j := by
  apply ContinuousLinearMap.ext
  intro v
  have ht := summ.hasSum.map (ContinuousLinearMap.apply ℂ H v)
    (ContinuousLinearMap.apply ℂ H v).continuous
  exact tendsto_nhds_unique (strong v) ht.tendsto_sum_nat

theorem smeared_by_vectors (p : Mollifier) {C : ℕ → ℝ} {m : ℕ} {R M K h A : ℝ}
    (low : Intermediate H C R M 0)
    (high : ∀ j : ℕ, Intermediate H C R (K * (2^j)^m) (h*2^j))
    (F : (Fin 4 → ℝ) → H →L[ℂ] H) (hc : Continuous F) (hb : ∀ x, ‖F x‖ ≤ A)
    (hr : 0 < R) (hh : 0 < h) (hK : 0 ≤ K) (hC : ∀ k, 0 ≤ C k)
    (ward : ∀ᶠ n in atTop, ∀ v, Tendsto
       (fun s => ∑ j ∈ Finset.range s, (high j).test p n v) atTop
       (𝓝 ((p.test F n - low.test p n) v))) :
    SmearedWard C m R M K h (F 0) := by
  refine ⟨p,F,A,low,high,rfl,hc,hb,?_⟩
  filter_upwards [ward] with n hn
  let k := 2*m+1
  have bound (j : ℕ) : ‖(high j).test p n‖ ≤
      2 * C k * R^4 * (K*K) / (R*h)^k * (1/2:ℝ)^j :=
    high_intermediate j (high j).charge (high j).chargeStar
      (p.test_bound (high j).bound n) (p.test_bound (high j).boundStar n)
      hr hK hh (hC k) (by unfold k; omega)
  have hs := Summable.of_norm_bounded _ (half_sum _).summable bound
  exact sub_eq_iff_eq_add'.mp (sum_by_vectors _ _ hs hn)

#print axioms XuGap.block_norm
#print axioms XuGap.translated_compression
#print axioms XuGap.sum_by_vectors
#print axioms XuGap.smeared_by_vectors

end XuGap

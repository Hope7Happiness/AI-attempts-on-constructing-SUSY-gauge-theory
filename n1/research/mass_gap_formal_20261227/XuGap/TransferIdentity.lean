import XuGap.RootTest
import XuGap.RayGradient

/-!
# The transfer identity on compact tests

The final separation is R ≥ 1 and b = log R. The inverse root
is tested at the initial separation, independent of that endpoint.
-/
open MeasureTheory
open scoped InnerProductSpace
noncomputable section
namespace XuGap
variable {O V E H Z : Type} [Ring O] [Algebra ℂ O] [NormedAddCommGroup V] [NormedSpace ℝ V]
  [NormedAddCommGroup E] [NormedSpace ℂ E] [CompleteSpace E]
  [NormedAddCommGroup H] [NormedSpace ℂ H] [CompleteSpace H]
  [AddCommGroup Z] [Module ℂ Z] {v : ℂ} {p q : E →L[ℂ] H}
  {R : ℝ} (hR : 1 ≤ R) (D : MotionLimit O V v p q (Real.log R))
  (G : RayGradient O E Z) (N : Z → ℝ → E)
  (limit : ∀ z, RayLimit (Real.log R) (fun j t => G.word j t z) (N z))

theorem halfDistance_end (R : ℝ) (hR : 1 ≤ R) :
    halfDistance 0 = 1/2 ∧ halfDistance (Real.log R) = R/2 := by
  simp only [halfDistance, Real.exp_zero, Real.exp_log (zero_lt_one.trans_le hR), and_self]

theorem MotionLimit.transfer (z : Z) (hz : G.Realizes D z)
    (K : Z →ₗ[ℂ] E) (X Y : E) (hU : D.U = p (K z) + q X + p Y)
    (g : CompactTransfer) (w : Momentum)
    {A : Momentum → H} (ha : Continuous A) {M : ℝ} (hA : ∀ x, ‖A x‖ ≤ M)
    (hx : D.plus = offsetRead A ((1/2:ℝ) • w) g)
    (hy : D.minus = offsetRead A (-((1/2:ℝ) • w)) g) :
    offsetRead A 0 (g.root v w) =
      p ((K + G.integrated N (Real.log_nonneg hR) limit) z) +
      q (X + ∫ t in (0:ℝ)..Real.log R, D.M t) + p Y - D.W := by
  have h := D.identity (Real.log_nonneg hR)
  rw [hx, hy, offsetRead_root g v w ha hA, hU] at h
  rw [h, LinearMap.add_apply, G.matches (Real.log_nonneg hR) N limit D z hz, map_add,
      map_add]
  abel

omit [CompleteSpace H] in
/-- Division acts by replacing the test everywhere on the right.
The identity to which it is applied may be distribution-valued. -/
theorem transfer_division {v : ℂ} (hv : v ≠ 0) (w : Momentum)
    (g : CompactTransfer) (hw : ∀ k ∈ tsupport g.f, |⟪k,w⟫_ℝ| ≤ 1)
    (A : Momentum → H) (F : CompactTransfer → H)
    (h : ∀ d : CompactTransfer, tsupport d.f ⊆ tsupport g.f →
      offsetRead A 0 (d.root v w) = F d) :
    ∃ d : CompactTransfer, tsupport d.f ⊆ tsupport g.f ∧
      (∀ k, d.f k = g.f k * (rootFactor v ⟪k,w⟫_ℝ)⁻¹) ∧ offsetRead A 0 g = F d := by
  obtain ⟨d,hs,hd,e⟩ := g.divide hv w hw
  exact ⟨d,hs,hd,e ▸ h d hs⟩

#print axioms XuGap.halfDistance_end
#print axioms XuGap.MotionLimit.transfer
#print axioms XuGap.transfer_division

end XuGap

import ExactWindow.HighWindows
import D4Bridge.DecayPrice
import D4Bridge.ColumnBound
import XuGap.ActualNativeConeApproxFrom13

/-!
Uniform test seminorm and covariance for the same tested array
that supplies the high-window theorem. Feed the three estimates
to the original native cone-test approximation.
-/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open ActualUltraPreHilbert
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

variable [CompleteSpace H] (S : JointSpectrum H)
    (e : ℕ → ℝ) (D : ℕ → ℕ → ℕ → H →L[ℂ] H)
    {C : ℝ} {p : ℕ} (he : ∀ i, 0 < e i) (hD : Raw S e D C p)

/-- One continuous cost for every output index and scale.
The index in the denominator is exactly the native index. -/
theorem column_price (he : ∀ i, 0 < e i) (hD : Raw S e D C p) :
    ∃ P : SpaceTest → ℝ, Continuous P ∧ P 0 = 0 ∧ (∀ f, 0 ≤ P f) ∧
      ∀ f j i, ‖nativeWindowData S e (blocks S e D he hD f) j 0 i‖ ≤
        P f * (1+(j:ℝ))^p/(1+|(j:ℝ)|)^(p+2) := by
  have hc := (norm_nonneg _).trans (hD.2.2 0 0 0)
  simp only [Nat.cast_zero,add_zero,one_pow,mul_one] at hc
  refine ⟨fun f => price (p+2) f * C * 5^p,?_,?_,?_,?_⟩
  · exact ((price_cont (p+2)).mul continuous_const).mul continuous_const
  · simp [price]
  · intro f
    exact mul_nonneg (mul_nonneg (price_nonneg _ _) hc) (by positivity)
  intro f j i
  rw [native_screen]
  change ‖screen S (e i) j * sample S e D f (j+2) (0+2) i * screen S (e i) 0‖ ≤ _
  rw [sample_window S e D he]
  have h := rapid_wave S (he i) j 0 (p+2) (D (j+2) (0+2) i) f
  rw [Nat.cast_zero,sub_zero] at h
  refine h.trans (div_le_div_of_nonneg_right ?_ (by positivity))
  refine (mul_le_mul_of_nonneg_left (hD.2.2 _ _ _) (price_nonneg _ _)).trans ?_
  rw [← mul_assoc,mul_assoc (price (p+2) f * C),← mul_pow]
  refine mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) ?_ _) (by
    exact mul_nonneg (price_nonneg _ _) hc)
  push_cast
  linarith [Nat.cast_nonneg (α := ℝ) j]

private theorem split_displacement (x : Momentum) (z : FourMomentum) (r : ℝ) :
    splitPosition (r • (x + jointVector z)) = splitPosition (r • x) + r • z := by
  rw [smul_add]
  apply Prod.ext
  · rfl
  ext i
  rfl

omit [CompleteSpace H] in
private theorem first_wave (b r : ℝ) (z : FourMomentum) (x : Momentum) :
    wave S b r (x + jointVector z) = S.U (r • z) * wave S b r x := by
  rw [wave,split_displacement,add_comm,S.U_add,mul_assoc,wave]

omit [CompleteSpace H] in
private theorem second_wave (b r : ℝ) (z : FourMomentum) (x : Momentum) :
    wave S b (-r) (x + jointVector z) * S.U (r • z) = wave S b (-r) x := by
  rw [wave,split_displacement,neg_smul r z,mul_assoc,← (S.U_cut _ _).eq,
    ← mul_assoc,← S.U_add,add_assoc,neg_add_cancel,add_zero,wave]

omit [CompleteSpace H] in
include he in
theorem sample_covariant (z : FourMomentum) (f : SpaceTest) (l m i : ℕ) :
    sample S e D (actualShift z f) l m i * S.U ((e i)⁻¹ • z) =
    S.U ((e i)⁻¹ • z) * sample S e D f l m i := by
  unfold sample
  rw [← integral_mul_const_of_integrable (op_integrable S e D he (actualShift z f) l m i),
    ← integral_const_mul_of_integrable (op_integrable S e D he f l m i),
    ← integral_add_right_eq_self (fun x : Momentum => (actualShift z f x •
      (wave S (e i*l) (e i)⁻¹ x * D l m i * wave S (e i*m) (-(e i)⁻¹) x)) *
        S.U ((e i)⁻¹ • z)) (jointVector z)]
  apply integral_congr_ae
  filter_upwards with x
  simp only [actualShift,actualTestShift_apply,add_sub_cancel_right,smul_mul_assoc,
    mul_smul_comm,mul_assoc,second_wave]
  rw [first_wave,mul_assoc]

/-- Original Eq. (13) input to the fixed-vector cone approximation.
All three window hypotheses, linearity and covariance are discharged. -/
theorem sample_approximation (U : Ultrafilter ℕ)
    (he : ∀ i, 0 < e i) (hD : Raw S e D C p)
    (x : (actualJointSpectrum U S e (fun i => (he i).le) he).resolution.smooth)
    (hx : (actualJointSpectrum U S e (fun i => (he i).le) he).cut 1 x =
      (x:Hilbert U S e (fun i => (he i).le)))
    (η : ℝ) (hη : 0 < η) (g : SpaceTest) (ε : ℝ) (hε : 0 < ε) :
    ∃ f : SpaceTest, tsupport ⇑f ⊆
      {y : Momentum | |actualTimeProjection y| + ‖actualSpaceProjection y‖ < η} ∧
      ‖(nativeFieldAct U S e (fun i => (he i).le) he
          (blocks S e D he hD g) p (rapid_rows S e D he hD g) x :
          Hilbert U S e (fun i => (he i).le)) -
        nativeFieldAct U S e (fun i => (he i).le) he
          (blocks S e D he hD f) p (rapid_rows S e D he hD f) x‖ < ε := by
  obtain ⟨P,hP,hP0,hPnonneg,hCost⟩ := column_price S e D he hD
  have hr := raw_tested S e D he hD
  exact nativeTestColumn_actualConeApprox_from13 U S e (fun i => (he i).le) he
    (blocks S e D he hD)
    (block_add S e (fun i => (he i).le) _ D hr)
    (block_scale S e (fun i => (he i).le) _ D hr)
    (sample_covariant S e D he) P hP hP0 hPnonneg p hCost
    (exact_high_windows S e D he hD) (fun _ => p) (rapid_rows S e D he hD)
    x hx η hη g ε hε

#print axioms XuGap.NativeSchwartz.column_price
#print axioms XuGap.NativeSchwartz.sample_covariant
#print axioms XuGap.NativeSchwartz.sample_approximation
end XuGap.NativeSchwartz

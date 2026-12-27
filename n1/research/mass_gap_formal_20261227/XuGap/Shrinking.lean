import XuGap.PointLimit

/-!
# Uniform error on Xu's shrinking intervals

The transfer order is chosen after the polynomial order. Nothing in the
high-energy sum is assumed uniform in the number of intervals.
-/

noncomputable section
open Filter Topology
namespace XuGap

def radius (e : ℝ) (l n : ℕ) : ℝ := 2^(l + 2*n) / e

theorem range_separation {e : ℝ} (he : 0 < e) (n j : ℕ) :
    (band e n - band e (n+1)) * 2^j ≤
      (if j = 0 then band e n else 2^j * e) - band e (n+1) := by
  split
  · subst j
    rw [pow_zero, mul_one]
  · have h := band_range he (n+1)
    have hpow : (1:ℝ) ≤ 2^j := one_le_pow₀ (by norm_num)
    have h1 := mul_le_mul_of_nonneg_right (band_range he n).2 (by positivity : (0:ℝ) ≤ 2^j)
    have h2 := mul_le_mul_of_nonneg_left hpow (by linarith : 0 ≤ band e (n+1))
    linarith

theorem radius_gap {e : ℝ} (he : 0 < e) (l n : ℕ) :
    radius e l n * (band e n - band e (n+1)) = 2^(l+n)/4 := by
  rw [radius, band_gap, one_div_pow, show l+2*n = l+n+n by omega, pow_add]
  field_simp; ring

theorem radius_fourth (e : ℝ) (l n : ℕ) :
    radius e l n ^ 4 = 2^(4*l+8*n) / e^4 := by
  rw [radius, div_pow, ← pow_mul, show (l+2*n)*4 = 4*l+8*n by omega]

theorem radius_decay {k : ℕ} (hk : 48 ≤ k) (l n : ℕ) :
    (2:ℝ)^(4*l+8*n) / (2^(l+n))^k ≤ (1/2:ℝ)^(44*l+40*n) := by
  rw [one_div_pow, div_le_div_iff₀ (by positivity) (by positivity), one_mul,
    ← pow_add, ← pow_mul]
  apply pow_le_pow_right₀ (by norm_num)
  nlinarith [Nat.mul_le_mul_left (l+n) hk]

theorem shrinking_tail {C K e : ℝ} {k : ℕ} (hc : 0 ≤ C) (he : 0 < e)
    (hk : 48 ≤ k) (l n : ℕ) :
    4 * C * radius e l n ^ 4 * (K * e^5 * (K * e^5)) /
      (radius e l n * (band e n - band e (n+1)))^k ≤
        (4 * C * K^2 * 4^k) * (1/2:ℝ)^(44*l+40*n) * e^6 := by
  rw [radius_fourth, radius_gap he, div_pow]
  refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left (radius_decay hk l n) (by positivity : 0 ≤ 4*C*K^2*4^k))
    (by positivity : 0 ≤ e^6))
  field_simp
  ring

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- Compact-test Ward identity before taking the point limit in a single
component. M is the low bound and K is the prefactor of the polynomial majorant. -/
def SmearedWard (C : ℕ → ℝ) (m : ℕ) (R M K h : ℝ) (G : H →L[ℂ] H) : Prop :=
  ∃ (p : Mollifier) (F : (Fin 4 → ℝ) → H →L[ℂ] H) (A : ℝ)
    (low : Intermediate H C R M 0)
    (high : ∀ j : ℕ, Intermediate H C R (K * (2^j)^m) (h*2^j)),
    F 0 = G ∧ Continuous F ∧ (∀ x, ‖F x‖ ≤ A) ∧
    ∀ᶠ n in atTop, p.test F n = low.test p n + ∑' j, (high j).test p n

theorem quadratic_component {C : ℕ → ℝ} {m k l n : ℕ} {M K e : ℝ} {G : H →L[ℂ] H}
    (hc : 0 ≤ C k) (hK : 0 ≤ K) (he : 0 < e) (hk : 48 ≤ k) (hk' : 2*m < k)
    (ward : SmearedWard C m (radius e l n) M (K * e^5)
      (band e n - band e (n+1)) G) :
    ‖G‖ ≤ 2 * C 0 * 2^(4*l+8*n) * (M*M) / e^4 +
      (4*C k*K^2*4^k) * (1/2:ℝ)^(44*l+40*n) * e^6 := by
  obtain ⟨p,F,A,low,high,rfl,ht,hb,hw⟩ := ward
  have hr : 0 < radius e l n := by unfold radius; positivity
  have hh : 0 < band e n - band e (n+1) := by rw [band_gap]; positivity
  have h := (point_commutator p low high hr hh (by positivity) hc hk' ht hb hw).2.2
  refine h.trans (add_le_add (le_of_eq ?_) (shrinking_tail hc he hk l n))
  rw [radius_fourth]
  ring

variable {ι κ : Type*} [Fintype ι] [Nonempty ι] [Fintype κ] [Nonempty κ]

/-- Use one growth order and one family of test constants for the finite list.
The starting cutoff is selected later, in the shrinking-interval induction. -/
def SmearedFamily (D : ι → ℝ → H →L[ℂ] H) (grad : κ → ℝ → H →L[ℂ] H)
    (e₀ : ℝ) : Prop :=
  ∃ (C : ℕ → ℝ) (m : ℕ) (K : ℝ), (∀ k, 0 ≤ C k) ∧ 0 ≤ K ∧
    ∀ e, 0 < e → e ≤ e₀ → ∀ l : ℕ, 2 ≤ l → ∀ n : ℕ, ∀ i,
    SmearedWard C m (radius e l n) (magnitude D (band e n)) (K*e^5)
      (band e n - band e (n+1)) (grad i (band e (n+1)))

theorem quadratic_bound {D : ι → ℝ → H →L[ℂ] H} {grad : κ → ℝ → H →L[ℂ] H} {e₀ : ℝ}
    (w : SmearedFamily D grad e₀) :
    ∃ C T : ℝ, 0 ≤ C ∧ ∀ e, 0 < e → e ≤ e₀ → ∀ l : ℕ, 2 ≤ l → ∀ n : ℕ,
      magnitude grad (band e (n+1)) ≤
        C * 2^(4*l + 8*n) * (magnitude D (band e n) * magnitude D (band e n)) / e^4 +
        T * (1/2:ℝ)^(44*l + 40*n) * e^6 := by
  obtain ⟨C,m,K,hc,hK,hw⟩ := w
  let k := max 56 (2*m + 1)
  refine ⟨2*C 0,4*C k*K^2*4^k, mul_nonneg (by norm_num) (hc 0),?_⟩
  intro e he he₀ l hl n
  refine (Finset.sup'_le_iff Finset.univ_nonempty _).mpr ?_
  intro i _
  exact quadratic_component (hc k) hK he (by unfold k; omega) (by unfold k; omega)
    (hw e he he₀ l hl n i)

theorem estimates_of_smeared {P : ℝ → H →L[ℂ] H}
    {D : ι → ℝ → H →L[ℂ] H} {grad : κ → ℝ → H →L[ℂ] H} {e₀ : ℝ}
    (contract : ∀ x, 0 < x → ‖P x‖ ≤ 1)
    (restrict : ∀ i x y, 0 < x → x ≤ y → D i x = (P x).comp ((D i y).comp (P x)))
    (small : ∀ δ : ℝ, 0 < δ → ∃ e, 0 < e ∧ e ≤ e₀ ∧ magnitude D e ≤ δ * e^5)
    (split : ∃ C : ℝ, ∀ E, 0 < E → E ≤ e₀ → ∀ m : ℕ,
      magnitude D E ≤ C * (E^5 * (1/2:ℝ)^(3*m) + 2^(2*m) * magnitude grad E / E))
    (w : SmearedFamily D grad e₀) : BandEstimates P D grad e₀ := by
  obtain ⟨C,T,hC,hq⟩ := quadratic_bound w
  obtain ⟨S,hs⟩ := split
  refine ⟨contract,restrict,small,max C S,T,hC.trans (le_max_left _ _),?_,?_⟩
  · intro E he he₀ m
    have hg := magnitude_nonneg grad E
    exact (hs E he he₀ m).trans (mul_le_mul_of_nonneg_right (le_max_right _ _) (by positivity))
  · intro e he he₀ l hl n
    have hd := magnitude_nonneg D (band e n)
    refine (hq e he he₀ l hl n).trans ?_
    gcongr
    exact le_max_left _ _

#print axioms XuGap.range_separation
#print axioms XuGap.radius_gap
#print axioms XuGap.radius_fourth
#print axioms XuGap.radius_decay
#print axioms XuGap.shrinking_tail
#print axioms XuGap.quadratic_component
#print axioms XuGap.quadratic_bound
#print axioms XuGap.estimates_of_smeared

end XuGap

import XuGap.ZeroTransfer

/-!
# From the shell estimate to the interpolation input of the band proof

The squared estimate uses only integer exponents. Adjacent annuli have
outer transfer E/4^m. The constants are fixed before choosing E or m.
-/
noncomputable section
open MeasureTheory Filter Topology Set
namespace XuGap

def shellRadius (E : ℝ) (m : ℕ) := 2^(2*m) / E

theorem radii_grow {E : ℝ} (he : 0 < E) :
    Tendsto (shellRadius E) atTop atTop := by
  have h : Tendsto (fun m : ℕ => ((2:ℝ)^2)^m * E⁻¹) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 2^2)).atTop_mul_const
      (inv_pos.mpr he)
  change Tendsto (fun m : ℕ => (2:ℝ)^(2*m)/E) atTop atTop
  simpa only [pow_mul, div_eq_mul_inv] using h

theorem shell_units {K E a : ℝ} (hk : 0 ≤ K) (he : 0 < E) (m : ℕ)
    (h : a^2 ≤ K^2 * E^7 * (E / 2^(2*m))^3) :
    a ≤ K * E^5 * (1/2:ℝ)^(3*m) := by
  have hu : K^2 * E^7 * (E / 2^(2*m))^3 = (K * E^5 * (1/2:ℝ)^(3*m))^2 := by
    rw [Nat.mul_comm 2 m, Nat.mul_comm 3 m, pow_mul, pow_mul, one_div, inv_pow]
    ring
  rw [hu] at h
  exact le_of_sq_le_sq h (by positivity)

variable {F : Type*} [NormedAddCommGroup F] [NormedSpace ℂ F] [CompleteSpace F]

/-- The shell and the primitive data are properties of one and the same
translated compression. Neither the low bound nor the split is assumed. -/
structure ShellControl (p : LowPass) (D : F) (G E K : ℝ) where
  A : Spacetime → F
  atZero : A 0 = D
  regular : RegularOrbit A G
  count : ℕ
  terms : Fin count → DirectionalTerm p F
  primitive : ∀ x, A x = ∑ i, (terms i).A x
  shell : ∀ m : ℕ, ‖p.cut A (shellRadius E m) - p.cut A (shellRadius E (m+1))‖^2 ≤
                      K^2 * E^7 * (E / 2^(2*m))^3

omit [CompleteSpace F] in
theorem low_interpolation {p : LowPass} {D : F} {G E K : ℝ}
    (hk : 0 ≤ K) (he : 0 < E) (h : ShellControl p D G E K) (m : ℕ) :
    ‖p.cut h.A (shellRadius E m)‖ ≤ 8/7 * (K * E^5) * (1/2:ℝ)^(3*m) := by
  have hr (k : ℕ) : 0 < shellRadius E k := by unfold shellRadius; positivity
  exact low_shell_sum (B := K * E^5) (fun k => p.cut h.A (shellRadius E k)) (by positivity)
    (fun k => shell_units hk he k (h.shell k))
    (divergence_vanishes h.terms h.primitive hr (radii_grow he)) m

theorem interpolate {p : LowPass} {D : F} {G E K : ℝ}
    (hk : 0 ≤ K) (he : 0 < E) (hg : 0 ≤ G) (h : ShellControl p D G E K) (m : ℕ) :
    ‖D‖ ≤ max (8/7*K) (4*p.moment) *
      (E^5 * (1/2:ℝ)^(3*m) + 2^(2*m) * G / E) := by
  have hr : 0 ≤ shellRadius E m := by unfold shellRadius; positivity
  have hh := high_difference p hg hr h.regular
  have hl := low_interpolation hk he h m
  rw [← h.atZero]
  have hd : ‖h.A 0‖ ≤ 4*p.moment*shellRadius E m*G + 8/7*(K*E^5)*(1/2:ℝ)^(3*m) := by
    linarith [norm_sub_norm_le (h.A 0) (p.cut h.A (shellRadius E m))]
  refine hd.trans ?_
  unfold shellRadius
  rw [mul_add, add_comm (4 * p.moment * (2^(2*m) / E) * G)]
  apply add_le_add
  · refine le_trans (le_of_eq (by ring : 8/7 * (K*E^5) * (1/2:ℝ)^(3*m) =
        8/7*K * (E^5*(1/2:ℝ)^(3*m)))) ?_
    exact mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity)
  · refine le_trans (le_of_eq (by ring : 4*p.moment*(2^(2*m)/E)*G =
        4*p.moment*(2^(2*m)*G/E))) ?_
    exact mul_le_mul_of_nonneg_right (le_max_right _ _) (by positivity)

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {ι κ : Type*} [Fintype ι] [Nonempty ι] [Fintype κ] [Nonempty κ]

def ShellFamily (D : ι → ℝ → H →L[ℂ] H) (grad : κ → ℝ → H →L[ℂ] H) (e₀ : ℝ) : Prop :=
  ∃ (p : LowPass) (K : ℝ), 0 ≤ K ∧ ∀ E, 0 < E → E ≤ e₀ → ∀ i,
    Nonempty (ShellControl p (D i E) (magnitude grad E) E K)

theorem split_of_shell {D : ι → ℝ → H →L[ℂ] H} {grad : κ → ℝ → H →L[ℂ] H} {e₀ : ℝ}
    (h : ShellFamily D grad e₀) :
    ∃ C : ℝ, ∀ E, 0 < E → E ≤ e₀ → ∀ m : ℕ,
      magnitude D E ≤ C * (E^5 * (1/2:ℝ)^(3*m) + 2^(2*m) * magnitude grad E / E) := by
  obtain ⟨p,K,hk,hs⟩ := h
  refine ⟨max (8/7*K) (4*p.moment),?_⟩
  intro E he he₀ m
  refine (Finset.sup'_le_iff Finset.univ_nonempty _).mpr ?_
  intro i _
  obtain ⟨hc⟩ := hs E he he₀ i
  exact interpolate hk he (magnitude_nonneg grad E) hc m

#print axioms XuGap.radii_grow
#print axioms XuGap.shell_units
#print axioms XuGap.low_interpolation
#print axioms XuGap.interpolate
#print axioms XuGap.split_of_shell

end XuGap

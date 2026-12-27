import XuGap.Shrinking

/-!
# A fixed positive transfer for both right-compressed translation charges

Strong exhaustion by finite energy intervals suffices. Operator-norm decay
of the high part, with the dilation radius tending to infinity, is a conclusion.
-/

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace
namespace XuGap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

theorem fixed_growth (j m : ℕ) :
    ((2:ℝ)^j)^m / ((2:ℝ)^j)^(m+5) ≤ (1/2:ℝ)^j := by
  rw [one_div_pow, div_le_div_iff₀ (by positivity) (by positivity), one_mul, ← pow_succ]
  exact pow_le_pow_right₀ (one_le_pow₀ (by norm_num)) (by omega)

theorem fixed_block {C : ℕ → ℝ} {R M h : ℝ} {m : ℕ} (j : ℕ) {U : H →L[ℂ] H}
    (hu : ChargeBlock C R (M * (2^j)^m) (h*2^j) U)
    (hr : 1 ≤ R) (hh : 0 < h) (hm : 0 ≤ M) (hc : 0 ≤ C (m+5)) :
    ‖U‖ ≤ (C (m+5) * M / h^(m+5)) / R * (1/2:ℝ)^j := by
  have hr' : 0 < R := by linarith
  refine (hu.high hr' (by positivity) (by positivity) (m+5)).trans ?_
  calc
    _ = C (m+5) * M / h^(m+5) / R / R^m *
        ((2^j)^m / (2^j)^(m+5)) := by
          rw [← mul_assoc R h, mul_pow, mul_pow R h, pow_add R]
          field_simp; ring
    _ ≤ _ := mul_le_mul
      (div_le_self (by positivity) (one_le_pow₀ hr)) (fixed_growth j m)
      (by positivity) (by positivity)

omit [CompleteSpace H] in
/-- The fixed spectral exhaustion is allowed to converge only on each vector. -/
theorem norm_of_exhaustion {U : ℕ → H →L[ℂ] H} {A : H →L[ℂ] H} {T : ℝ}
    (ht : 0 ≤ T) (bound : ∀ j, ‖U j‖ ≤ T * (1/2:ℝ)^j)
    (strong : ∀ v, Tendsto (fun n => ∑ j ∈ Finset.range n, U j v) atTop (𝓝 (A v))) :
    ‖A‖ ≤ 2 * T := by
  apply A.opNorm_le_bound (by positivity)
  intro v
  have hm := (half_sum T).mul_right ‖v‖
  apply le_of_tendsto_of_tendsto (strong v).norm hm.tendsto_sum_nat
  filter_upwards with n
  exact (norm_sum_le _ _).trans (Finset.sum_le_sum fun j _ =>
    ((U j).le_opNorm v).trans (mul_le_mul_of_nonneg_right (bound j) (norm_nonneg _)))

/-- A resolution into high bands. The gap h and growth order m are fixed
before the test radius is sent to infinity. -/
def HighResolution (A : ℕ → H →L[ℂ] H) : Prop :=
  ∃ (C : ℕ → ℝ) (R : ℕ → ℝ) (M h : ℝ) (m : ℕ), (∀ k, 0 ≤ C k) ∧
    0 ≤ M ∧ 0 < h ∧ Tendsto R atTop atTop ∧
    ∀ᶠ n in atTop, ∃ U : ℕ → H →L[ℂ] H,
      (∀ j, ChargeBlock C (R n) (M * (2^j)^m) (h*2^j) (U j)) ∧
      ∀ v, Tendsto (fun s => ∑ j ∈ Finset.range s, U j v) atTop (𝓝 (A n v))

theorem fixed_transfer {A : ℕ → H →L[ℂ] H} (hA : HighResolution A) :
    Tendsto (fun n => ‖A n‖) atTop (𝓝 0) := by
  obtain ⟨C,R,M,h,m,hc,hm,hh,hr,exh⟩ := hA
  have hc' := hc (m+5)
  let T := C (m+5) * M / h^(m+5)
  have ht : 0 ≤ T := by unfold T; positivity
  have lim : Tendsto (fun n => 2 * (T/R n)) atTop (𝓝 0) := by
    simpa only [mul_zero] using (tendsto_const_nhds (x := (2:ℝ))).mul
      (tendsto_const_nhds (x := T) |>.div_atTop hr)
  refine squeeze_zero' (Eventually.of_forall fun n => norm_nonneg (A n)) ?_ lim
  filter_upwards [hr.eventually (eventually_ge_atTop 1),exh] with n hrn he
  obtain ⟨U,hu,hv⟩ := he
  have hr' : 0 < R n := by linarith
  exact norm_of_exhaustion (div_nonneg ht hr'.le)
    (fun j => fixed_block j (hu j) hrn hh hm hc') hv

variable {ι : Type*} [Fintype ι] {X : Type*} [MeasurableSpace X] {α : Type*}

/-- Keep the local Ward identity and both low smears, replacing the two
assumed high-transfer limits by their strong spectral resolutions. -/
structure ResolvedWard (ν : Measure X) (U : X → H →L[ℂ] H)
    (Ω : H) (u : α → H) (P Pout HP : H →L[ℂ] H) (D : ι → H →L[ℂ] H) where
  L : ℕ → H →L[ℂ] H
  Lstar : ℕ → H →L[ℂ] H
  Astar : α → H →L[ℂ] H
  low : ∀ n, LowSmear ν U (Pout.comp (L n)) P D
  lowStar : ∀ n, LowSmear ν U (Pout.comp (Lstar n)) P D
  high : HighResolution (fun n => L n - Pout.comp (L n))
  highStar : HighResolution (fun n => Lstar n - Pout.comp (Lstar n))
  ward : ∀ i v, ∀ᶠ n in atTop,
      ⟪v, HP (u i)⟫_ℂ = ⟪Lstar n v, u i⟫_ℂ - ⟪Astar i v, L n Ω⟫_ℂ

def ResolvedWard.toWardBand {ν : Measure X} {U : X → H →L[ℂ] H}
    {Ω : H} {u : α → H} {P Pout HP : H →L[ℂ] H} {D : ι → H →L[ℂ] H}
    (w : ResolvedWard ν U Ω u P Pout HP D) : WardBand ν U Ω u P Pout HP D :=
  ⟨w.L,w.Lstar,w.Astar,w.low,w.lowStar,fixed_transfer w.high,fixed_transfer w.highStar,w.ward⟩

variable {κ : Type*} [Fintype κ] [Nonempty κ] [Nonempty ι]

theorem gap_of_resolutions (ν : Measure X) (U : X → H →L[ℂ] H)
    (Ω : H) (u : α → H) (P HP : ℝ → H →L[ℂ] H)
    (D : ι → ℝ → H →L[ℂ] H) (grad : κ → ℝ → H →L[ℂ] H) (e₀ : ℝ)
    (contract : ∀ x, 0 < x → ‖P x‖ ≤ 1)
    (restrict : ∀ i x y, 0 < x → x ≤ y → D i x = (P x).comp ((D i y).comp (P x)))
    (small : ∀ δ : ℝ, 0 < δ → ∃ e, 0 < e ∧ e ≤ e₀ ∧ magnitude D e ≤ δ * e^5)
    (split : ∃ C : ℝ, ∀ E, 0 < E → E ≤ e₀ → ∀ m : ℕ,
      magnitude D E ≤ C * (E^5 * (1/2:ℝ)^(3*m) + 2^(2*m) * magnitude grad E / E))
    (smeared : SmearedFamily D grad e₀)
    (cyclic : Dense (↑(Submodule.span ℂ (range u)) : Set H))
    (ward : ∀ d x : ℝ, 0 < d → d < x → x ≤ e₀ →
      ResolvedWard ν U Ω u (P d) (P x) (HP d) (fun i => D i x))
    (fixes : ∀ d : ℝ, 0 < d → P d Ω = Ω)
    (unique : ∀ d : ℝ, 0 < d → ∀ v, HP d v = 0 →
      P d v ∈ Submodule.span ℂ ({Ω} : Set H)) :
    ∃ d : ℝ, 0 < d ∧ HP d = 0 ∧
      LinearMap.range (P d).toLinearMap = Submodule.span ℂ ({Ω} : Set H) :=
  sector_gap ν U Ω u P HP D grad e₀
    (estimates_of_smeared contract restrict small split smeared) cyclic
    (fun d x hd hx he => (ward d x hd hx he).toWardBand) fixes unique

#print axioms XuGap.fixed_growth
#print axioms XuGap.fixed_block
#print axioms XuGap.norm_of_exhaustion
#print axioms XuGap.fixed_transfer
#print axioms XuGap.gap_of_resolutions

end XuGap

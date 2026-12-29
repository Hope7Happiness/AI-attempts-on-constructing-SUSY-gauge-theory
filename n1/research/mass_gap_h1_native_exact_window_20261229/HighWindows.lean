import ExactWindow.SlabMesh

/-!
A nonzero block at any two energy windows requires actual Fourier
support in a difference of two future cones. No spectral multiplicity,
density, or compactness of the spatial support is assumed.
-/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open ActualUltraPreHilbert
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

private theorem phase_cont (p : Momentum) : Continuous (offsetPhase p) :=
  ((Complex.continuous_ofReal.comp (continuous_id.inner continuous_const)).mul
    continuous_const).cexp

private theorem phase_plus (p q x : Momentum) :
    offsetPhase p x * offsetPhase q x = offsetPhase (p + q) x := by
  simp [offsetPhase, inner_add_right, add_mul, Complex.exp_add]

private theorem phase_integrable (f : SpaceTest) (p : Momentum) (A : H →L[ℂ] H) :
    Integrable (fun x => f x • (offsetPhase p x • A)) := by
  apply smear_integrable volume f ((phase_cont p).smul continuous_const) (M := ‖A‖)
  intro x
  refine (norm_smul_le (offsetPhase p x) A).trans ?_
  simp [offsetPhase,Complex.norm_exp]

variable [CompleteSpace H]

private theorem finite_forbidden (f : SpaceTest) {m n : ℕ}
    (p : Fin m → Momentum) (q : Fin n → Momentum)
    (P : Fin m → H →L[ℂ] H) (Q : Fin n → H →L[ℂ] H)
    (D : H →L[ℂ] H)
    (hf : ∀ i j, 𝓕 (⇑f) ((-(2*Real.pi)⁻¹) • (p i + q j)) = 0) :
    (∫ x, f x • ((∑ i, offsetPhase (p i) x • P i) * D *
      (∑ j, offsetPhase (q j) x • Q j))) = 0 := by
  have eq (x : Momentum) :
      (∑ i, offsetPhase (p i) x • P i) * D * (∑ j, offsetPhase (q j) x • Q j) =
      ∑ i, ∑ j, offsetPhase (p i + q j) x • (P i * D * Q j) := by
    rw [Finset.sum_mul,Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro i _
    rw [Finset.mul_sum]
    simp only [smul_mul_assoc,mul_smul_comm,smul_smul,phase_plus,add_comm (p i)]
  simp_rw [eq,Finset.smul_sum]
  rw [integral_finset_sum _ (fun i _ => integrable_finset_sum _ (fun j _ =>
    phase_integrable _ _ _))]
  apply Finset.sum_eq_zero
  intro i _
  rw [integral_finset_sum _ (fun j _ => phase_integrable _ _ _)]
  apply Finset.sum_eq_zero
  intro j _
  have h : (∫ x, f x * offsetPhase (p i + q j) x) = 0 :=
    (D4.frequency_formula f (p i + q j)).trans (hf i j)
  simp_rw [smul_smul]
  rw [integral_smul_const,h,zero_smul]

theorem window_forbidden {L R : Momentum → H →L[ℂ] H} {a b : Momentum → Prop}
    (hl : WindowSeries a L) (hr : WindowSeries b R) (D : H →L[ℂ] H) (f : SpaceTest)
    (hf : ∀ p, a p → ∀ q, b q → 𝓕 (⇑f) ((-(2*Real.pi)⁻¹) • (p+q)) = 0) :
    (∫ x, f x • (L x * D * R x)) = 0 := by
  obtain ⟨U,lu,bu,fu⟩ := hl
  obtain ⟨V,lv,bv,fv⟩ := hr
  let G := fun n x => U n x * D * V n x
  have hz (n : ℕ) : (∫ x, f x • G n x) = 0 := by
    obtain ⟨m,p,P,hp,ep⟩ := fu n
    obtain ⟨k,q,Q,hq,eq⟩ := fv n
    unfold G
    simp_rw [ep,eq]
    exact finite_forbidden f p q P Q D (fun i j => hf _ (hp i) _ (hq j))
  have cg (n : ℕ) : Continuous (G n) := by
    obtain ⟨m,p,P,_,ep⟩ := fu n
    obtain ⟨k,q,Q,_,eq⟩ := fv n
    unfold G
    simp_rw [ep,eq]
    exact ((continuous_finset_sum _ (fun i _ => (phase_cont (p i)).smul continuous_const)).mul
      continuous_const).mul (continuous_finset_sum _
        (fun i _ => (phase_cont (q i)).smul continuous_const))
  have lim : Tendsto (fun n => ∫ x, f x • G n x) atTop
      (𝓝 (∫ x, f x • (L x * D * R x))) := by
    refine tendsto_integral_of_dominated_convergence (fun x => ‖f x‖ * ‖D‖)
      (fun n => (f.continuous.smul (cg n)).aestronglyMeasurable)
      (f.integrable.norm.mul_const ‖D‖) ?_ ?_
    · intro n
      filter_upwards with x
      refine (norm_smul_le (f x) (G n x)).trans ?_
      refine mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)
      exact (norm_mul_le _ _).trans ((mul_le_of_le_one_right (norm_nonneg _) (bv n x)).trans
        ((norm_mul_le _ _).trans (mul_le_of_le_one_left (norm_nonneg _) (bu n x))))
    · filter_upwards with x
      exact (((lu x).mul_const D).mul (lv x)).const_smul _
  exact tendsto_nhds_unique lim (tendsto_const_nhds.congr' (Eventually.of_forall
    (fun n => (hz n).symm)))

variable (S : JointSpectrum H) (e : ℕ → ℝ)
    (D : ℕ → ℕ → ℕ → H →L[ℂ] H)
    {C : ℝ} {p : ℕ}

/-- A nonzero block requires momentum transfer between the *two*
actual bounded slices. This uses the full Fourier support. -/
theorem window_witness (he : ∀ i, 0 < e i) (hD : Raw S e D C p)
    (f : SpaceTest) (j k i : ℕ)
    (hn : nativeWindowData S e (blocks S e D he hD f) j k i ≠ 0) :
    ∃ u v, WindowCone j u ∧ WindowCone k v ∧
      ((-(2*Real.pi)⁻¹) • (u-v)) ∈ Function.support (𝓕 ⇑f) := by
  by_contra h
  apply hn
  rw [native_screen]
  change screen S (e i) j * sample S e D f (j+2) (k+2) i * screen S (e i) k = 0
  rw [sample_window S e D he]
  have hf (u : Momentum) (hu : WindowCone j u) (v : Momentum) (hv : WindowCone k (-v)) :
      𝓕 (⇑f) ((-(2*Real.pi)⁻¹) • (u+v)) = 0 := by
    by_contra h0
    exact h ⟨u,-v,hu,hv,by simpa only [sub_neg_eq_add,Function.mem_support] using h0⟩
  simpa only [windowWave,mul_assoc] using
    window_forbidden (outgoing_series S (e i) (he i) j)
      (incoming_series S (e i) (he i) k) (D (j+2) (k+2) i) f hf

/-- One and the same frequency must meet all three inequalities. -/
theorem window_constraints (he : ∀ i, 0 < e i) (hD : Raw S e D C p)
    (f : SpaceTest) (j k i : ℕ)
    (hn : nativeWindowData S e (blocks S e D he hD f) j k i ≠ 0) :
    ∃ w ∈ Function.support (𝓕 ⇑f),
      (j:ℝ) - k - 2 ≤ -(2*Real.pi) * actualTimeProjection w ∧
      -(2*Real.pi) * actualTimeProjection w ≤ (j:ℝ) - k + 2 ∧
      (2*Real.pi) * ‖actualSpaceProjection w‖ ≤ (j:ℝ) + k + 4 := by
  obtain ⟨u,v,⟨hu,hu',hu''⟩,⟨hv,hv',hv''⟩,hm⟩ := window_witness S e D he hD f j k i hn
  refine ⟨_,hm,?_⟩
  have hπ : 0 < 2*Real.pi := by positivity
  rw [map_smul,map_smul,map_sub,map_sub,smul_eq_mul,norm_smul,norm_neg,
    Real.norm_of_nonneg (inv_pos.mpr hπ).le,← mul_assoc,neg_mul_neg,
    mul_inv_cancel₀ hπ.ne',one_mul,← mul_assoc,mul_inv_cancel₀ hπ.ne',one_mul]
  refine ⟨by linarith,by linarith,?_⟩
  exact (norm_sub_le _ _).trans (by linarith)

/-- Lower-bounded time support alone excludes the upper triangular
tail. The first index is uniform in the input column and physical scale. -/
theorem upper_tail (he : ∀ i, 0 < e i) (hD : Raw S e D C p) (f : SpaceTest)
    (l : ℝ) (hl : ∀ w ∈ Function.support (𝓕 ⇑f), l ≤ actualTimeProjection w) :
    ∃ J : ℕ, ∀ j k i, k + J ≤ j →
      nativeWindowData S e (blocks S e D he hD f) j k i = 0 := by
  obtain ⟨J,hJ⟩ := exists_nat_gt (2-(2*Real.pi)*l)
  refine ⟨J,fun j k i hj => ?_⟩
  by_contra hn
  obtain ⟨w,hw,h,_⟩ := window_constraints S e D he hD f j k i hn
  have hkj : (k:ℝ) + J ≤ j := by exact_mod_cast hj
  have hum := mul_le_mul_of_nonneg_left (hl w hw) (by positivity : 0 ≤ 2*Real.pi)
  linarith

/-- Upper-bounded time support excludes the opposite tail. -/
theorem lower_tail (he : ∀ i, 0 < e i) (hD : Raw S e D C p) (f : SpaceTest)
    (r : ℝ) (hr : ∀ w ∈ Function.support (𝓕 ⇑f), actualTimeProjection w ≤ r) :
    ∃ J : ℕ, ∀ j k i, j + J ≤ k →
      nativeWindowData S e (blocks S e D he hD f) j k i = 0 := by
  obtain ⟨J,hJ⟩ := exists_nat_gt (2+(2*Real.pi)*r)
  refine ⟨J,fun j k i hj => ?_⟩
  by_contra hn
  obtain ⟨w,hw,_,h,_⟩ := window_constraints S e D he hD f j k i hn
  have hkj : (j:ℝ) + J ≤ k := by exact_mod_cast hj
  have hum := mul_le_mul_of_nonneg_left (hr w hw) (by positivity : 0 ≤ 2*Real.pi)
  linarith

theorem finite_band (he : ∀ i, 0 < e i) (hD : Raw S e D C p)
    (f : SpaceTest) (K : Set ℝ) (hK : IsCompact K)
    (hf : Function.support (𝓕 ⇑f) ⊆ actualTimeProjection ⁻¹' K) :
    ∃ J : ℕ, ∀ j k i, k + J ≤ j ∨ j + J ≤ k →
      nativeWindowData S e (blocks S e D he hD f) j k i = 0 := by
  obtain ⟨l,hl⟩ := hK.bddBelow
  obtain ⟨r,hr⟩ := hK.bddAbove
  obtain ⟨L,hL⟩ := upper_tail S e D he hD f l (fun _ hw => hl (hf hw))
  obtain ⟨R,hR⟩ := lower_tail S e D he hD f r (fun _ hw => hr (hf hw))
  refine ⟨max L R,fun j k i h => ?_⟩
  rcases h with h|h
  · exact hL j k i (by omega)
  · exact hR j k i (by omega)

/-- The column required by the original Eq. (13) constructor. -/
theorem exact_high_windows (he : ∀ i, 0 < e i) (hD : Raw S e D C p)
    (f : SpaceTest) (K : Set ℝ) (hK : IsCompact K)
    (hf : Function.support (𝓕 ⇑f) ⊆ actualTimeProjection ⁻¹' K) :
    ∃ J : ℕ, ∀ j ≥ J+1, ∀ i,
      nativeWindowData S e (blocks S e D he hD f) j 0 i = 0 := by
  obtain ⟨J,h⟩ := finite_band S e D he hD f K hK hf
  exact ⟨J,fun j hj i => h j 0 i (Or.inl (by omega))⟩

#print axioms XuGap.NativeSchwartz.window_forbidden
#print axioms XuGap.NativeSchwartz.window_witness
#print axioms XuGap.NativeSchwartz.window_constraints
#print axioms XuGap.NativeSchwartz.upper_tail
#print axioms XuGap.NativeSchwartz.lower_tail
#print axioms XuGap.NativeSchwartz.finite_band
#print axioms XuGap.NativeSchwartz.exact_high_windows
end XuGap.NativeSchwartz

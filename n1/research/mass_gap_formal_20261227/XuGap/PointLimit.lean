import XuGap.Intermediate

/-!
# Removing the approximate identity in the translation commutator

The field is continuous in norm after both energies are bounded. Uniform
control in the mollification parameter is then needed to sum over the
intermediate energy. The pointwise infinite sum is proved convergent here.
-/

noncomputable section
open MeasureTheory Filter Topology
namespace XuGap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- The coordinates in the integral have already been rescaled. -/
structure Mollifier where
  f : (Fin 4 → ℝ) → ℝ
  cont : Continuous f
  supp : HasCompactSupport f
  pos : ∀ x, 0 ≤ f x
  mass : ∫ x, f x = 1
  radius : ℕ → ℝ
  shrink : Tendsto radius atTop (𝓝 0)

def Mollifier.test (p : Mollifier) (D : (Fin 4 → ℝ) → H →L[ℂ] H) (n : ℕ) : H →L[ℂ] H :=
  ∫ x, p.f x • D (p.radius n • x)

omit [CompleteSpace H] in
theorem Mollifier.test_bound (p : Mollifier) {D : (Fin 4 → ℝ) → H →L[ℂ] H} {M : ℝ}
    (hb : ∀ x, ‖D x‖ ≤ M) (n : ℕ) : ‖p.test D n‖ ≤ M := by
  have hi := (p.cont.integrable_of_hasCompactSupport p.supp (μ := volume)).mul_const M
  refine (norm_integral_le_of_norm_le hi ?_).trans ?_
  · filter_upwards with x
    have hs (A : H →L[ℂ] H) : ‖p.f x • A‖ = p.f x * ‖A‖ :=
      (norm_smul (p.f x) A).trans (by rw [Real.norm_of_nonneg (p.pos x)])
    rw [hs]
    exact mul_le_mul_of_nonneg_left (hb _) (p.pos _)
  · rw [integral_mul_const, p.mass, one_mul]

theorem Mollifier.point (p : Mollifier) {D : (Fin 4 → ℝ) → H →L[ℂ] H} {M : ℝ}
    (hc : Continuous D) (hb : ∀ x, ‖D x‖ ≤ M) :
    Tendsto (p.test D) atTop (𝓝 (D 0)) := by
  have hd := tendsto_integral_of_dominated_convergence
    (μ := volume) (F := fun n x => p.f x • D (p.radius n • x))
    (f := fun x => p.f x • D 0) (fun x => p.f x * M)
    (fun n => (p.cont.smul (hc.comp (continuous_const.smul continuous_id))).aestronglyMeasurable)
    ((p.cont.integrable_of_hasCompactSupport p.supp (μ := volume)).mul_const M)
  have h : Tendsto (p.test D) atTop (𝓝 (∫ x, p.f x • D 0)) := by
    apply hd
    · intro n
      filter_upwards with x
      exact (norm_smul (p.f x) (D (p.radius n • x))).le.trans
        (by rw [Real.norm_of_nonneg (p.pos x)]
            exact mul_le_mul_of_nonneg_left (hb _) (p.pos _))
    · filter_upwards with x
      have h0 : Tendsto (fun n => p.radius n • x) atTop (𝓝 0) := by
        simpa only [zero_smul] using p.shrink.smul (tendsto_const_nhds (x := x))
      exact ((hc.tendsto 0).comp h0).const_smul (p.f x)
  rwa [integral_smul_const, p.mass, one_smul] at h

/-- The two field blocks can be different. In use they are the indicated
compressions of the field and its adjoint. -/
structure Intermediate (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (C : ℕ → ℝ) (R M h : ℝ) where
  L : H →L[ℂ] H
  Lstar : H →L[ℂ] H
  charge : ChargeBlock C R M h L
  chargeStar : ChargeBlock C R M h Lstar
  D : (Fin 4 → ℝ) → H →L[ℂ] H
  Dstar : (Fin 4 → ℝ) → H →L[ℂ] H
  cont : Continuous D
  contStar : Continuous Dstar
  bound : ∀ x, ‖D x‖ ≤ M
  boundStar : ∀ x, ‖Dstar x‖ ≤ M

variable {C : ℕ → ℝ} {R M h : ℝ}

def Intermediate.test (b : Intermediate H C R M h) (p : Mollifier) (n : ℕ) :=
  commutator b.L b.Lstar (p.test b.D n) (p.test b.Dstar n)

def Intermediate.point (b : Intermediate H C R M h) :=
  commutator b.L b.Lstar (b.D 0) (b.Dstar 0)

theorem Intermediate.convergence (b : Intermediate H C R M h) (p : Mollifier) :
    Tendsto (b.test p) atTop (𝓝 b.point) := by
  have h1 := p.point b.cont b.bound
  have h2 := p.point b.contStar b.boundStar
  have h3 : Tendsto (fun n => ContinuousLinearMap.adjoint (p.test b.Dstar n)) atTop
      (𝓝 (ContinuousLinearMap.adjoint (b.Dstar 0))) :=
    (ContinuousLinearMap.adjoint.continuous.tendsto _).comp h2
  exact ((h1.const_mul (ContinuousLinearMap.adjoint b.Lstar)).sub
    (h3.mul_const b.L)).const_smul Complex.I

theorem half_sum (a : ℝ) : HasSum (fun j : ℕ => a * (1/2:ℝ)^j) (2*a) := by
  convert (hasSum_geometric_of_lt_one (r := (1/2:ℝ)) (by norm_num) (by norm_num)).mul_left a using 1
  ring

/-- A high-energy expansion assumed only on the compactly smeared field.
There is no assumption on a sum at the point or on its size. -/
theorem point_commutator (p : Mollifier) (low : Intermediate H C R M 0)
    {F : (Fin 4 → ℝ) → H →L[ℂ] H} {A K : ℝ} {m k : ℕ}
    (high : ∀ j : ℕ, Intermediate H C R (K * (2^j)^m) (h*2^j))
    (hr : 0 < R) (hh : 0 < h) (hK : 0 ≤ K) (hc : 0 ≤ C k) (hk : 2*m < k)
    (hF : Continuous F) (hb : ∀ x, ‖F x‖ ≤ A)
    (ward : ∀ᶠ n in atTop, p.test F n =
      low.test p n + ∑' j, (high j).test p n) :
    Summable (fun j => ‖(high j).point‖) ∧
    F 0 = low.point + ∑' j, (high j).point ∧
    ‖F 0‖ ≤ 2 * C 0 * R^4 * (M*M) + 4 * C k * R^4 * (K*K) / (R*h)^k := by
  let B := 2 * C k * R^4 * (K*K) / (R*h)^k
  have hs := half_sum B
  have est (n j : ℕ) : ‖(high j).test p n‖ ≤ B * (1/2:ℝ)^j :=
    high_intermediate j (high j).charge (high j).chargeStar
      (p.test_bound (high j).bound n) (p.test_bound (high j).boundStar n) hr hK hh hc hk
  have lim (j : ℕ) := (high j).convergence p
  have bound (j : ℕ) : ‖(high j).point‖ ≤ B * (1/2:ℝ)^j :=
    le_of_tendsto (lim j).norm (Eventually.of_forall fun n => est n j)
  have summ := Summable.of_nonneg_of_le (fun j => norm_nonneg (high j).point) bound hs.summable
  have hlim := tendsto_tsum_of_dominated_convergence
    (f := fun n j => (high j).test p n) hs.summable lim (Eventually.of_forall est)
  have eq := tendsto_nhds_unique ((p.point hF hb).congr' ward)
    ((low.convergence p).add hlim)
  refine ⟨summ,eq,?_⟩
  rw [eq]
  have hp := summ.of_norm.hasSum.norm_le_of_bounded hs bound
  have hl := low_intermediate low.charge low.chargeStar (low.bound 0) (low.boundStar 0)
  refine (norm_add_le _ _).trans ((add_le_add hl hp).trans ?_)
  unfold B
  apply le_of_eq
  ring

#print axioms XuGap.Mollifier.test_bound
#print axioms XuGap.Mollifier.point
#print axioms XuGap.Intermediate.convergence
#print axioms XuGap.half_sum
#print axioms XuGap.point_commutator

end XuGap

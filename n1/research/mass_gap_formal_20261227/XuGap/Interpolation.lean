import XuGap.Resolution
import Mathlib.Analysis.Calculus.MeanValue

/-!
# A real-space proof of Xu (7.5)

The inverse derivative at high transfer can be replaced by a first moment
of the convolution kernel and the fundamental theorem of calculus. The
low-transfer estimate is a telescoping sum of smears at successive scales.
-/

noncomputable section
open MeasureTheory Filter Topology Set
namespace XuGap

/-- Physical coordinates, with their maximum norm for the component bound. -/
abbrev Spacetime := Fin 4 → ℝ

/-- A convolution kernel after the change to unit coordinates.
Only these moment conditions are used for the high-transfer part. -/
structure LowPass where
  f : Spacetime → ℂ
  cont : Continuous f
  integrable : Integrable f
  mass : ∫ x, f x = 1
  first : Integrable (fun x => ‖f x‖ * ‖x‖)

def LowPass.moment (p : LowPass) : ℝ := ∫ x, ‖p.f x‖ * ‖x‖

theorem LowPass.moment_nonneg (p : LowPass) : 0 ≤ p.moment :=
  integral_nonneg fun _ => by positivity

variable {F : Type*} [NormedAddCommGroup F] [NormedSpace ℂ F]

/-- The translated compressed component, with a bound on each coordinate
derivative supplied by the translated compressed gradient. -/
structure RegularOrbit (A : Spacetime → F) (G : ℝ) : Prop where
  bounded : ∃ M : ℝ, ∀ x, ‖A x‖ ≤ M
  diff : Differentiable ℝ A
  partials : ∀ x (i : Fin 4),
    ‖fderiv ℝ A x (fun j => if i = j then 1 else 0)‖ ≤ G

theorem four_partials (L : Spacetime →L[ℝ] F) {G : ℝ} (hg : 0 ≤ G)
    (h : ∀ i : Fin 4, ‖L (fun j => if i = j then 1 else 0)‖ ≤ G) :
    ‖L‖ ≤ 4 * G := by
  refine L.opNorm_le_bound (by positivity) ?_
  intro x
  calc
    ‖L x‖ = ‖∑ i, x i • L (fun j => if i = j then 1 else 0)‖ := by
      conv_lhs => rw [pi_eq_sum_univ x]
      simp only [map_sum, map_smul]
    _ ≤ ∑ i : Fin 4, ‖x‖ * G := by
      refine (norm_sum_le _ _).trans (Finset.sum_le_sum ?_)
      intro i _
      rw [norm_smul]
      exact mul_le_mul (norm_le_pi_norm x i) (h i) (norm_nonneg _) (norm_nonneg _)
    _ = 4 * G * ‖x‖ := by simp; ring

theorem orbit_difference {A : Spacetime → F} {G : ℝ} (hg : 0 ≤ G)
    (h : RegularOrbit A G) (x : Spacetime) : ‖A 0 - A x‖ ≤ 4 * G * ‖x‖ := by
  have b := (convex_univ : Convex ℝ (univ : Set Spacetime)).norm_image_sub_le_of_norm_fderiv_le
    (𝕜 := ℝ) (f := A) (fun y _ => h.diff y)
    (fun y _ => four_partials _ hg (h.partials y)) (mem_univ x) (mem_univ 0)
  simpa using b

def LowPass.cut (p : LowPass) (A : Spacetime → F) (R : ℝ) : F :=
  ∫ x, p.f x • A (R • x)

theorem scaled_integrable {p : Spacetime → ℂ} {A : Spacetime → F} {M : ℝ}
    (hp : Integrable p) (hc : Continuous A) (hb : ∀ x, ‖A x‖ ≤ M) :
    Integrable (fun x => p x • A x) := by
  refine (hp.norm.mul_const M).mono' (hp.aestronglyMeasurable.smul hc.aestronglyMeasurable) ?_
  filter_upwards with x
  rw [norm_smul]
  exact mul_le_mul_of_nonneg_left (hb x) (norm_nonneg _)

variable [CompleteSpace F]

theorem high_difference (p : LowPass) {A : Spacetime → F} {G R : ℝ}
    (hg : 0 ≤ G) (hr : 0 ≤ R) (h : RegularOrbit A G) :
    ‖A 0 - p.cut A R‖ ≤ 4 * p.moment * R * G := by
  obtain ⟨M,hb⟩ := h.bounded
  have h1 := scaled_integrable (A := fun _ => A 0) p.integrable continuous_const (fun _ => hb 0)
  have h2 := scaled_integrable (A := fun x => A (R • x)) p.integrable
    (h.diff.continuous.comp (continuous_const.smul continuous_id)) (fun _ => hb _)
  have hsub : A 0 - p.cut A R = ∫ x, p.f x • (A 0 - A (R • x)) := by
    simp_rw [smul_sub]
    rw [integral_sub h1 h2, integral_smul_const, p.mass, one_smul]
    rfl
  rw [hsub]
  refine (norm_integral_le_of_norm_le (p.first.mul_const (4*G*R)) ?_).trans ?_
  · filter_upwards with x
    rw [norm_smul]
    refine (mul_le_mul_of_nonneg_left (orbit_difference hg h (R • x)) (norm_nonneg _)).trans ?_
    rw [norm_smul, Real.norm_of_nonneg hr]
    exact le_of_eq (by ring)
  · rw [integral_mul_const]
    unfold LowPass.moment
    exact le_of_eq (by ring)

omit [NormedSpace ℂ F] [CompleteSpace F] in
/-- A shell at relative transfer 4^(-m) has norm at most B * 2^(-3m).
The innermost cutoff tends to zero, with no assumed rate. -/
theorem low_shell_sum (U : ℕ → F) {B : ℝ} (hb : 0 ≤ B)
    (h : ∀ m : ℕ, ‖U m - U (m+1)‖ ≤ B * (1/2:ℝ)^(3*m))
    (hz : Tendsto U atTop (𝓝 0)) (m : ℕ) :
    ‖U m‖ ≤ (8/7) * B * (1/2:ℝ)^(3*m) := by
  have base : (1/2:ℝ)^3 = 1/8 := by norm_num
  have step (k : ℕ) : ‖U k‖ ≤ 8/7 * B * (1/2:ℝ)^(3*k) + ‖U (k+1)‖ -
       8/7 * B * (1/2:ℝ)^(3*(k+1)) := by
    rw [Nat.mul_add, Nat.mul_one, pow_add, base]
    linarith [norm_sub_norm_le (U k) (U (k+1)), h k]
  have tail (k : ℕ) (hk : m ≤ k) : ‖U m‖ ≤ 8/7 * B * (1/2:ℝ)^(3*m) + ‖U k‖ -
       8/7 * B * (1/2:ℝ)^(3*k) := by
    induction k, hk using Nat.le_induction with
    | base => exact le_of_eq (by ring)
    | succ k _ ih => linarith [step k]
  have hz' : Tendsto (fun k => 8/7 * B * (1/2:ℝ)^(3*m) + ‖U k‖)
      atTop (𝓝 (8/7 * B * (1/2:ℝ)^(3*m))) := by
    simpa using tendsto_const_nhds (x := 8/7 * B * (1/2:ℝ)^(3*m)) |>.add hz.norm
  apply ge_of_tendsto hz'
  filter_upwards [eventually_ge_atTop m] with k hk
  exact (tail k hk).trans (sub_le_self _ (by positivity))

#print axioms XuGap.LowPass.moment_nonneg
#print axioms XuGap.four_partials
#print axioms XuGap.orbit_difference
#print axioms XuGap.scaled_integrable
#print axioms XuGap.high_difference
#print axioms XuGap.low_shell_sum

end XuGap

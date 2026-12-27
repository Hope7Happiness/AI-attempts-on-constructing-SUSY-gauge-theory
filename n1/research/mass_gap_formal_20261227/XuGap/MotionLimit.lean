import XuGap.SmearedPair

/-!
# Passing displacement through the local regularization

Only integrable bounds on a fixed finite logarithmic interval and
convergence at separated points are used here. The estimates from
locality supplying these data belong to the separated product problem.
-/
open Filter Topology MeasureTheory
noncomputable section
namespace XuGap

variable {E H : Type} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup H] [NormedSpace ℂ H]

structure RayLimit (b : ℝ) (f : ℕ → ℝ → E) (g : ℝ → E) where
  bound : ℝ → ℝ
  cost : IntegrableOn bound (Set.Ioc 0 b)
  measurable : ∀ n, AEStronglyMeasurable (f n) (volume.restrict (Set.Ioc 0 b))
  uniform : ∀ n, ∀ t ∈ Set.Ioc 0 b, ‖f n t‖ ≤ bound t
  point : ∀ t ∈ Set.Ioc 0 b, Tendsto (fun n => f n t) atTop (𝓝 (g t))

variable {b : ℝ} {f : ℕ → ℝ → E} {g : ℝ → E} (h : RayLimit b f g)

omit [NormedSpace ℂ E] in
include h in
theorem RayLimit.smear (hb : 0 ≤ b) (n : ℕ) : IntervalIntegrable (f n) volume 0 b := by
  rw [intervalIntegrable_iff_integrableOn_Ioc_of_le hb]
  apply h.cost.mono' (h.measurable n)
  exact (ae_restrict_mem measurableSet_Ioc).mono (fun t ht => h.uniform n t ht)

omit [NormedSpace ℂ E] in
include h in
theorem RayLimit.integrable (hb : 0 ≤ b) : IntervalIntegrable g volume 0 b := by
  rw [intervalIntegrable_iff_integrableOn_Ioc_of_le hb]
  have ht := ae_restrict_mem (μ := (volume : Measure ℝ)) (measurableSet_Ioc (a := 0) (b := b))
  apply h.cost.mono' (aestronglyMeasurable_of_tendsto_ae atTop h.measurable
    (ht.mono (fun t h' => h.point t h')))
  exact ht.mono (fun t h' => le_of_tendsto' (h.point t h').norm (fun n => h.uniform n t h'))

include h in
theorem RayLimit.integral (hb : 0 ≤ b) :
    Tendsto (fun n => ∫ t in (0:ℝ)..b, f n t) atTop (𝓝 (∫ t in (0:ℝ)..b, g t)) := by
  simp only [intervalIntegral.integral_of_le hb]
  refine tendsto_integral_of_dominated_convergence h.bound h.measurable h.cost ?_ ?_
  · intro n
    exact (ae_restrict_mem measurableSet_Ioc).mono (fun t ht => h.uniform n t ht)
  · exact (ae_restrict_mem measurableSet_Ioc).mono (fun t ht => h.point t ht)

variable {R V : Type} [Ring R] [Algebra ℂ R]
  [NormedAddCommGroup V] [NormedSpace ℝ V]
  {v : ℂ} {p q : E →L[ℂ] H}

structure MotionLimit (R V : Type) [Ring R] [Algebra ℂ R] [NormedAddCommGroup V]
    [NormedSpace ℝ V] (v : ℂ) (p q : E →L[ℂ] H) (b : ℝ) where
  A : ℕ → SmearedPair R V v p q
  U : H
  plus : H
  minus : H
  W : H
  N : ℝ → E
  M : ℝ → E
  unit : Tendsto (fun j => (A j).U) atTop (𝓝 U)
  right : Tendsto (fun j => (A j).plus) atTop (𝓝 plus)
  left : Tendsto (fun j => (A j).minus) atTop (𝓝 minus)
  far : Tendsto (fun j => (A j).W b) atTop (𝓝 W)
  gradient : RayLimit b (fun j => (A j).N) N
  exactPart : RayLimit b (fun j => (A j).M) M

variable [CompleteSpace E] [CompleteSpace H] (D : MotionLimit R V v p q b)

theorem MotionLimit.identity (hb : 0 ≤ b) :
    v • (D.plus + D.minus) =
      D.U + (p (∫ t in (0:ℝ)..b, D.N t) + q (∫ t in (0:ℝ)..b, D.M t)) - D.W := by
  have h₁ := (p.continuous.tendsto _).comp (D.gradient.integral hb)
  have h₂ := (q.continuous.tendsto _).comp (D.exactPart.integral hb)
  refine tendsto_nhds_unique ((D.right.add D.left).const_smul v)
    (((D.unit.add (h₁.add h₂)).sub D.far).congr' ?_)
  exact Eventually.of_forall fun j => ((D.A j).integrate b
    (D.gradient.smear hb j) (D.exactPart.smear hb j)).symm

#print axioms XuGap.RayLimit.smear
#print axioms XuGap.RayLimit.integrable
#print axioms XuGap.RayLimit.integral
#print axioms XuGap.MotionLimit.identity

end XuGap

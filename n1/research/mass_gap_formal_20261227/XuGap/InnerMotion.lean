import XuGap.MotionLimit

/-!
# Separated smears on the inward ray

There is no subtraction before unit separation. On each finite
logarithmic interval take the point limit first. The common finite
part is applied only to that exact integrated identity. In particular
no derivative of an asymptotic remainder is needed.
-/
open Filter Topology MeasureTheory
noncomputable section
namespace XuGap
variable {R V E H : Type} [Ring R] [Algebra ℂ R]
  [NormedAddCommGroup V] [NormedSpace ℝ V]
  [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup H] [NormedSpace ℂ H]
  {p q : E →L[ℂ] H}

theorem SmearedPair.uncentered (A : SmearedPair R V 0 p q) (t : ℝ) :
    A.W t = A.read ((A.x (halfDistance t)).U (A.y (-halfDistance t))) := by
  simp only [SmearedPair.W, SeparatedSite.fluctuations, zero_smul, sub_zero]

theorem SmearedPair.inward (A : SmearedPair R V 0 p q) (t : ℝ) :
    HasDerivAt (fun u => -A.W (-u)) (p (A.N (-t)) + q (A.M (-t))) t := by
  have h := ((A.motion (-t)).scomp t (hasDerivAt_id' t).neg).neg
  simpa only [Function.comp_apply, neg_smul, one_smul, neg_neg] using h

structure InnerMotion (R V : Type) [Ring R] [Algebra ℂ R]
    [NormedAddCommGroup V] [NormedSpace ℝ V] (p q : E →L[ℂ] H)
    (U : WilsonWord H) (N M : WilsonWord E) where
  pair : ℕ → SmearedPair R V 0 p q
  point : ∀ t, 0 ≤ t → Tendsto (fun j => (pair j).W (-t)) atTop (𝓝 (U.field t))
  first : ∀ b, 0 ≤ b → RayLimit b (fun j t => (pair j).N (-t)) N.field
  second : ∀ b, 0 ≤ b → RayLimit b (fun j t => (pair j).M (-t)) M.field

variable [CompleteSpace E] [CompleteSpace H] {U : WilsonWord H} {N M : WilsonWord E}
  (A : InnerMotion R V p q U N M)

include A in
theorem InnerMotion.integral (b : ℝ) (hb : 0 ≤ b) :
    U.field 0 = U.field b + (p (∫ t in (0:ℝ)..b, N.field t) + q (∫ t in (0:ℝ)..b, M.field t)) := by
  have h₁ := (p.continuous.tendsto _).comp ((A.first b hb).integral hb)
  have h₂ := (q.continuous.tendsto _).comp ((A.second b hb).integral hb)
  refine tendsto_nhds_unique (A.point 0 le_rfl)
    (((A.point b hb).add (h₁.add h₂)).congr' ?_)
  filter_upwards with j
  have h := log_displacement p q (fun t => -(A.pair j).W (-t)) _ _ 0 b
    ((A.first b hb).smear hb j) ((A.second b hb).smear hb j)
    (fun t _ => (A.pair j).inward t)
  simp only [Function.comp_apply, ← h]
  abel

include A in
theorem InnerMotion.unit (F : FinitePart) :
    U.field 0 = U.localPart F + (p (N.integrated F) + q (M.integrated F)) := by
  have h := (U.point F).add (((N.radial F).map p).add ((M.radial F).map q))
  refine (F.constant _).unique (h.congr ?_)
  filter_upwards [eventually_ge_atTop (0:ℝ)] with b hb
  exact (A.integral b hb).symm

#print axioms XuGap.SmearedPair.uncentered
#print axioms XuGap.SmearedPair.inward
#print axioms XuGap.InnerMotion.integral
#print axioms XuGap.InnerMotion.unit

end XuGap

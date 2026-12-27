import XuGap.PairScaling

/-!
# Identification of scaled terms after removing the smearing
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

variable {R V E H : Type} [Ring R] [Algebra ℂ R] [NormedAddCommGroup V] [NormedSpace ℝ V]
    [NormedAddCommGroup E] [NormedSpace ℂ E] [NormedAddCommGroup H] [NormedSpace ℂ H]
    {p q : E →L[ℂ] H} {v : ℂ} {t b : ℝ} (D : MotionLimit R V v p q b)

theorem MotionLimit.scaled_exact (ht : t ∈ Set.Ioc 0 b) :
    Tendsto (fun n => (D.A n).scaledM t) atTop (𝓝 ((↑(exp t^(4:ℝ)) : ℂ) • D.M t)) := by
  simp_rw [SmearedPair.exact_scale]
  exact (D.exactPart.point t ht).const_smul _

theorem MotionLimit.scaled_far :
    Tendsto (fun n => (D.A n).scaledW b) atTop (𝓝 ((↑(exp b^((9:ℝ)/2)) : ℂ) • D.W)) := by
  simp_rw [SmearedPair.far_scale]
  exact D.far.const_smul _

theorem MotionLimit.match_exact {X : E} (ht : t ∈ Set.Ioc 0 b)
    (hx : Tendsto (fun n => (D.A n).scaledM t) atTop (𝓝 X)) :
    (↑(exp t^(4:ℝ)) : ℂ) • D.M t = X :=
  tendsto_nhds_unique (D.scaled_exact ht) hx

theorem MotionLimit.match_far {X : H}
    (hx : Tendsto (fun n => (D.A n).scaledW b) atTop (𝓝 X)) :
    (↑(exp b^((9:ℝ)/2)) : ℂ) • D.W = X :=
  tendsto_nhds_unique D.scaled_far hx

#print axioms XuGap.MotionLimit.scaled_exact
#print axioms XuGap.MotionLimit.scaled_far
#print axioms XuGap.MotionLimit.match_exact
#print axioms XuGap.MotionLimit.match_far

end XuGap

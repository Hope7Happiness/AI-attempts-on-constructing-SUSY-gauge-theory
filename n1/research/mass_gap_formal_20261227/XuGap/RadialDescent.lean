import XuGap.WilsonOperations
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-!
# Integration in both separation directions

The outward motion has positive derivative with respect to log r.
For the inward motion from unit distance use t = -log r. Both
formulas use the same two linear maps on the weighted fields.
-/
open Filter Topology MeasureTheory
noncomputable section
namespace XuGap
variable {E H : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup H] [NormedSpace ℂ H]
  [NormedSpace ℝ E] [CompleteSpace E] [NormedSpace ℝ H] [CompleteSpace H]
  (p q : E →L[ℂ] H)

omit [NormedSpace ℝ E] [CompleteSpace E] [NormedSpace ℝ H] [CompleteSpace H] in
theorem tested_integrable {f : ℝ → E} {x y : ℝ}
    (h : IntervalIntegrable f volume x y) :
    IntervalIntegrable (fun t => p (f t)) volume x y :=
  ⟨p.integrable_comp h.1, p.integrable_comp h.2⟩

theorem log_displacement (U : ℝ → H) (V Z : ℝ → E) (x y : ℝ)
    (hv : IntervalIntegrable V volume x y) (hz : IntervalIntegrable Z volume x y)
    (h : ∀ t ∈ Set.uIcc x y, HasDerivAt U (p (V t) + q (Z t)) t) :
    U y - U x = p (∫ t in x..y, V t) + q (∫ t in x..y, Z t) := by
  have a := tested_integrable p hv
  have b := tested_integrable q hz
  rw [← intervalIntegral.integral_eq_sub_of_hasDerivAt h (a.add b),
    intervalIntegral.integral_add a b, p.intervalIntegral_comp_comm hv,
    q.intervalIntegral_comp_comm hz]

theorem inward_displacement (U : WilsonWord H) (V Z : WilsonWord E)
    (h : ∀ t, 0 ≤ t → HasDerivAt U.field (-(p (V.field t) + q (Z.field t))) t)
    {y : ℝ} (hy : 0 ≤ y) :
    U.field 0 = U.field y + (p (∫ t in (0:ℝ)..y, V.field t) +
      q (∫ t in (0:ℝ)..y, Z.field t)) := by
  have hd (t : ℝ) (ht : t ∈ Set.uIcc 0 y) :
      HasDerivAt (fun u => -U.field u) (p (V.field t) + q (Z.field t)) t := by
    rw [Set.uIcc_of_le hy] at ht
    simpa only [neg_neg] using (h t ht.1).neg
  have e := log_displacement p q _ _ _ _ _ (V.field_local hy) (Z.field_local hy) hd
  rw [← e]
  abel

theorem unit_from_ray (U : WilsonWord H) (V Z : WilsonWord E) (F : FinitePart)
    (h : ∀ t, 0 ≤ t → HasDerivAt U.field (-(p (V.field t) + q (Z.field t))) t) :
    U.field 0 = U.localPart F + (p (V.integrated F) + q (Z.integrated F)) := by
  have hv := (U.point F).add (((V.radial F).map p).add ((Z.radial F).map q))
  refine (F.constant _).unique (hv.congr ?_)
  filter_upwards [eventually_ge_atTop (0:ℝ)] with y hy
  exact (inward_displacement p q U V Z h hy).symm

#print axioms XuGap.tested_integrable
#print axioms XuGap.log_displacement
#print axioms XuGap.inward_displacement
#print axioms XuGap.unit_from_ray

end XuGap

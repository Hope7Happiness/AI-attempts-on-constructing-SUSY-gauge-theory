import WilsonRepresent

/-!
# Short-distance cluster error on a variable energy band

Choose the reflected height equal to the reciprocal energy. The radial
velocity supplies one further power of the separation.
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

theorem cluster_exponents {σ ε d : ℝ} (he : ε < 1) (h : σ + ε < d + 2) :
    ∀ᶠ a : ℝ in 𝓝[>] 0, 0 < a ∧ a ≤ 1 - ε ∧ a ≤ 1 - σ - ε + (1-a)*(d+1) := by
  have c : Continuous (fun a : ℝ => 1 - σ - ε + (1-a)*(d+1) - a) := by fun_prop
  have e := c.continuousWithinAt (x := 0) (s := Ioi 0) |>.tendsto
  filter_upwards [self_mem_nhdsWithin,
    eventually_nhdsWithin_of_eventually_nhds (gt_mem_nhds (sub_pos.mpr he)),
    e.eventually (lt_mem_nhds (show 0 < 1 - σ - ε + (1-(0:ℝ))*(d+1) - 0 by linarith))]
      with a ha hi hp
  exact ⟨ha,le_of_lt hi,le_of_lt (sub_pos.mp hp)⟩

theorem cluster_heights {r₀ h₀ ε a : ℝ} (hr : 0 < r₀) (hh : 0 < h₀)
    (ha : 0 < a) (he : a ≤ 1 - ε) :
    ∀ᶠ t : ℝ in atTop, 0 ≤ t ∧ Real.exp (-t) ≤ r₀ ∧
      Real.exp (-t) ^ (1 - ε) ≤ Real.exp (-(a*t)) ∧ Real.exp (-(a*t)) ≤ h₀ ∧
      1 ≤ Real.exp (a*t) := by
  have ev := Real.tendsto_exp_neg_atTop_nhds_zero
  have hv := ev.comp (tendsto_id.atTop_mul_const ha)
  filter_upwards [eventually_ge_atTop 0,ev.eventually (gt_mem_nhds hr),
    hv.eventually (gt_mem_nhds hh)] with t ht h₁ h₂
  refine ⟨ht,le_of_lt h₁,?_,?_,Real.one_le_exp_iff.mpr (by positivity)⟩
  · rw [← Real.exp_mul,Real.exp_le_exp,neg_mul,neg_le_neg_iff,mul_comm]
    exact mul_le_mul_of_nonneg_left he ht
  · simpa only [Function.comp_apply,id_eq,mul_comm t a] using le_of_lt h₂

theorem cluster_radial_price {a σ ε d t B : ℝ}
    (hB : 0 ≤ B) (ht : 0 ≤ t) (ha : a ≤ 1 - σ - ε + (1-a)*(d+1)) :
    halfDistance (-t) * (B * Real.exp (-t) ^ (-σ-ε) *
      (Real.exp (-t) / Real.exp (-(a*t))) ^ (d+1)) ≤
        B/2 * Real.exp (-a*t) := by
  rw [halfDistance,← Real.exp_sub,← Real.exp_mul,← Real.exp_mul]
  calc
    _ = B/2 * Real.exp (-(1 - σ - ε + (1-a)*(d+1))*t) := by
      rw [show -(1 - σ - ε + (1-a)*(d+1))*t =
        -t + (-t * (-σ-ε) + (-t - -(a*t))*(d+1)) by ring,
          Real.exp_add,Real.exp_add (-t * (-σ-ε))]
      ring
    _ ≤ _ := by
      exact mul_le_mul_of_nonneg_left
        (Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right (neg_le_neg ha) ht)) (by positivity)

#print axioms XuGap.EnergyUnits.cluster_exponents
#print axioms XuGap.EnergyUnits.cluster_heights
#print axioms XuGap.EnergyUnits.cluster_radial_price

end EnergyUnits
end XuGap

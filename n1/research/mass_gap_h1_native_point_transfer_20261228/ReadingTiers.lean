import D4Bridge.ReadingMap

/-! Four nested error spaces. The relative displacement carries one radius, so even an unweighted vanishing error gives exponential decay after multiplying by the radius. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000



def nullSignals : Submodule ℂ (ℝ → ℂ) where
  carrier := {f | Tendsto f atTop (𝓝 0)}
  zero_mem' := tendsto_const_nhds
  add_mem' := by
    intro a b ha hb
    simpa only [add_zero] using (show Tendsto a atTop (𝓝 0) from ha).add
      (show Tendsto b atTop (𝓝 0) from hb)
  smul_mem' := by
    intro c a ha
    simpa only [smul_zero] using (show Tendsto a atTop (𝓝 0) from ha).const_smul c

def timesRadius : Module.End ℂ (ℝ → ℂ) where
  toFun f t := radiusC t * f t
  map_add' a b := by funext t; simp [mul_add]
  map_smul' c a := by funext t; simp [mul_left_comm]

def errorTier : ℕ → Submodule ℂ (ℝ → ℂ)
  | 0 => exponentialSpace
  | 1 => nullSignals
  | 2 => exponentialSpace.comap timesRadius
  | _+3 => nullSignals.comap timesRadius

theorem vanishing_shift : nullSignals ≤ exponentialSpace.comap timesRadius := by
  intro f hf
  have g : Tendsto f atTop (𝓝 0) := hf
  refine ⟨1,1,one_pos,?_⟩
  filter_upwards [g.norm.eventually (gt_mem_nhds
    (show ‖(0:ℂ)‖ < (1:ℝ) by simp))] with t ht
  change ‖radiusC t * f t‖ ≤ _
  simp only [norm_mul,radiusC,Complex.norm_real,Real.norm_eq_abs,
    abs_of_pos (Real.exp_pos _),neg_one_mul,one_mul]
  exact mul_le_of_le_one_right (Real.exp_pos _).le (le_of_lt ht)

theorem error_tier_mono : Monotone errorTier := by
  have e : exponentialSpace ≤ nullSignals := fun _ h => tail_limit h
  apply monotone_nat_of_le_succ
  rintro (_|_|_|n)
  · exact e
  · exact vanishing_shift
  · exact fun _ h => e h
  · exact le_rfl

theorem zero_at_tail {f : ℝ → ℂ} (h : ∀ᶠ t in atTop, f t = 0) (k : ℕ) :
    f ∈ errorTier k := by
  apply error_tier_mono (Nat.zero_le k)
  refine ⟨0,1,one_pos,?_⟩
  filter_upwards [h] with t ht
  simp [ht]

#print axioms XuGap.NativeSchwartz.nullSignals
#print axioms XuGap.NativeSchwartz.timesRadius
#print axioms XuGap.NativeSchwartz.errorTier
#print axioms XuGap.NativeSchwartz.vanishing_shift
#print axioms XuGap.NativeSchwartz.error_tier_mono
#print axioms XuGap.NativeSchwartz.zero_at_tail
end XuGap.NativeSchwartz

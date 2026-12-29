import ExactWindow.PhysicalWindows

/-!
# Sharp transfer geometry for two energy windows

A triangle bound alone loses the dependence on the time frequency.
The closed difference of the two truncated cones is explicit. For
Schwartz smearing the nonzero Fourier set even meets its strict interior
whenever a corresponding block survives.
-/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 650000

def timeCost (j k : ℕ) (z : Momentum) : ℝ :=
  |actualTimeProjection z - ((j:ℝ)-k)|

def coneBudget (j k : ℕ) (z : Momentum) : Prop :=
  timeCost j k z ≤ 2 ∧
    ‖actualSpaceProjection z‖ + timeCost j k z ≤ (j:ℝ)+k+4

def strictBudget (j k : ℕ) (z : Momentum) : Prop :=
  timeCost j k z < 2 ∧
    ‖actualSpaceProjection z‖ + timeCost j k z < (j:ℝ)+k+4

theorem budget_of_windows {j k : ℕ} {u v : Momentum}
    (hu : WindowCone j u) (hv : WindowCone k v) : coneBudget j k (u-v) := by
  obtain ⟨h₁,h₂,h₃⟩ := hu
  obtain ⟨g₁,g₂,g₃⟩ := hv
  have h := (norm_sub_le (actualSpaceProjection u) (actualSpaceProjection v)).trans
    (add_le_add h₃ g₃)
  unfold coneBudget timeCost
  rw [map_sub,map_sub]
  exact ⟨abs_le.mpr ⟨by linarith,by linarith⟩,
    by rw [← le_sub_iff_add_le']; exact abs_le.mpr ⟨by linarith,by linarith⟩⟩

private theorem cone_split (z : Momentum) (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hp : 0 < a+b) (ht : actualTimeProjection z = a-b) (hs : ‖actualSpaceProjection z‖ ≤ a+b) :
    ∃ u v, u - v = z ∧ actualTimeProjection u = a ∧ actualTimeProjection v = b ∧
      ‖actualSpaceProjection u‖ ≤ a ∧ ‖actualSpaceProjection v‖ ≤ b := by
  let y := actualSpaceProjection z
  have hy : actualTimeProjection y = 0 := by
    rw [actualTimeProjection_apply,show y = actualSpaceProjection z from rfl,actualSpaceProjection_apply,if_pos rfl]
  have eq : actualSpaceProjection y = y := actualSpaceProjection_idem _
  have cost {w : ℝ} (hw : 0 ≤ w) : ‖(w/(a+b)) • y‖ ≤ w := by
    rw [norm_smul,Real.norm_of_nonneg (by positivity)]
    exact (mul_le_mul_of_nonneg_left hs (div_nonneg hw hp.le)).trans_eq
      (div_mul_cancel₀ _ hp.ne')
  refine ⟨a • actualTimeAxis + (a/(a+b)) • y,
    b • actualTimeAxis - (b/(a+b)) • y,?_,?_,?_,?_,?_⟩
  · rw [show ∀ (x y z w : Momentum), x+y-(z-w) = (x-z)+(y+w) by intros; abel,
      ← sub_smul,← add_smul,← add_div,div_self hp.ne',one_smul,← ht]
    change _ + (z - actualTimeProjection z • actualTimeAxis) = z
    abel
  · simp only [map_add,map_smul,hy,actualTimeProjection_axis,smul_eq_mul,mul_one,mul_zero,add_zero]
  · simp only [map_sub,map_smul,hy,actualTimeProjection_axis,smul_eq_mul,mul_one,mul_zero,sub_zero]
  · rw [map_add,map_smul,map_smul,actualSpaceProjection_axis,eq,smul_zero,zero_add]
    exact cost ha
  · rw [map_sub,map_smul,map_smul,actualSpaceProjection_axis,eq,smul_zero,zero_sub,norm_neg]
    exact cost hb

theorem budget_iff (j k : ℕ) (z : Momentum) :
    coneBudget j k z ↔ ∃ u v, WindowCone j u ∧ WindowCone k v ∧ u-v = z := by
  constructor
  · rintro ⟨h,t⟩
    let a := ((j:ℝ)+k+4 - timeCost j k z + actualTimeProjection z)/2
    let b := ((j:ℝ)+k+4 - timeCost j k z - actualTimeProjection z)/2
    have e := le_abs_self (actualTimeProjection z - ((j:ℝ)-k))
    have f := neg_le_abs (actualTimeProjection z - ((j:ℝ)-k))
    change _ ≤ timeCost j k z at e f
    have ha : (j:ℝ) ≤ a := by unfold a; linarith
    have hb : (k:ℝ) ≤ b := by unfold b; linarith
    have h₀ := Nat.cast_nonneg (α := ℝ) j
    have h₁ := Nat.cast_nonneg (α := ℝ) k
    obtain ⟨u,v,r,hu,hv,g,d⟩ := cone_split z a b (h₀.trans ha) (h₁.trans hb)
      (by unfold a b; linarith) (by unfold a b; ring) (by unfold a b; linarith)
    refine ⟨u,v,?_,?_,r⟩
    · rw [WindowCone,hu]
      exact ⟨ha,by unfold a; linarith,g⟩
    · rw [WindowCone,hv]
      exact ⟨hb,by unfold b; linarith,d⟩
  · rintro ⟨u,v,hu,hv,rfl⟩
    exact budget_of_windows hu hv

theorem strict_witness {j k : ℕ} {f : SpaceTest} {z : Momentum}
    (h : coneBudget j k z)
    (hn : ((-(2*Real.pi)⁻¹) • z) ∈ Function.support (𝓕 ⇑f)) :
    ∃ w, strictBudget j k w ∧ ((-(2*Real.pi)⁻¹) • w) ∈ Function.support (𝓕 ⇑f) := by
  let x := ((j:ℝ)-k) • actualTimeAxis
  let a (r : ℝ) := x + r • (z-x)
  have ha : a 1 = z := by simp [a]
  have hf : Continuous (𝓕 ⇑f) := ((SchwartzMap.fourierTransformCLE ℂ) f).continuous
  have hg : Continuous (fun r => 𝓕 ⇑f ((-(2*Real.pi)⁻¹) • a r)) :=
    hf.comp (continuous_const.smul (continuous_const.add (continuous_id.smul continuous_const)))
  have hn' : 𝓕 ⇑f ((-(2*Real.pi)⁻¹) • a 1) ≠ 0 := by rw [ha]; exact hn
  have hne := (hg.continuousAt.eventually_ne hn').filter_mono (nhdsWithin_le_nhds
    (s := Iio (1:ℝ)))
  have hpos : ∀ᶠ r in 𝓝[<] (1:ℝ), 0 < r :=
    (eventually_gt_nhds (zero_lt_one : (0:ℝ)<1)).filter_mono nhdsWithin_le_nhds
  have hlt : ∀ᶠ r in 𝓝[<] (1:ℝ), r < 1 := eventually_mem_nhdsWithin
  obtain ⟨r,hr,hnr,hp⟩ := (hlt.and (hne.and hpos)).exists
  change r < 1 at hr
  refine ⟨a r,?_,hnr⟩
  have t : timeCost j k (a r) = r * timeCost j k z := by
    simp only [timeCost,a,x,map_add,map_smul,map_sub,actualTimeProjection_axis,smul_eq_mul,mul_one]
    rw [add_sub_cancel_left,abs_mul,abs_of_pos hp]
  have s : ‖actualSpaceProjection (a r)‖ = r * ‖actualSpaceProjection z‖ := by
    simp only [a,x,map_add,map_smul,map_sub,actualSpaceProjection_axis,smul_zero,sub_zero,zero_add,
      norm_smul,Real.norm_of_nonneg hp.le]
  rw [strictBudget,t,s,← mul_add]
  exact ⟨(mul_le_mul_of_nonneg_left h.1 hp.le).trans_lt (by linarith),
    (mul_le_mul_of_nonneg_left h.2 hp.le).trans_lt
      (mul_lt_of_lt_one_left (by positivity) hr)⟩

open ActualUltraPreHilbert
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {S : JointSpectrum H} {ι L : Type*} [Group L] [TopologicalSpace L]
    (X : ContinuumSector S L ι) (a : ι)
    (e : ℕ → ℝ) (he : ∀ i, 0 < e i) (hu : ∀ i, e i ≤ 1)
    (ha : FifthBound (X.fields.form a))

theorem strict_point_window (f : SpaceTest) (j k i : ℕ)
    (hn : nativeWindowData S e (pointRows X a e he hu ha f) j k i ≠ 0) :
    ∃ z, strictBudget j k z ∧ ((-(2*Real.pi)⁻¹) • z) ∈ Function.support (𝓕 ⇑f) := by
  obtain ⟨u,v,h,g,t⟩ := point_window_witness X a e he hu ha f j k i hn
  exact strict_witness (budget_of_windows h g) t

theorem spatial_exclusion (f : SpaceTest) (j k : ℕ)
    (hf : ∀ z, strictBudget j k z → 𝓕 ⇑f ((-(2*Real.pi)⁻¹) • z) = 0) (i : ℕ) :
    nativeWindowData S e (pointRows X a e he hu ha f) j k i = 0 := by
  by_contra h
  obtain ⟨z,hz,w⟩ := strict_point_window X a e he hu ha f j k i h
  exact w (hf z hz)

/-- The boundary hyperplanes themselves cannot rescue a block. -/
theorem point_strip (f : SpaceTest) (j k : ℕ) (l r : ℝ)
    (hf : ∀ ξ ∈ Function.support (𝓕 ⇑f),
      l ≤ actualTimeProjection ξ ∧ actualTimeProjection ξ ≤ r)
    (h : 2-(2*Real.pi)*l ≤ (j:ℝ)-k ∨ 2+(2*Real.pi)*r ≤ (k:ℝ)-j) (i : ℕ) :
    nativeWindowData S e (pointRows X a e he hu ha f) j k i = 0 := by
  by_contra hn
  obtain ⟨z,hz,w⟩ := strict_point_window X a e he hu ha f j k i hn
  obtain ⟨h₁,h₂⟩ := hf _ w
  have hp : 0 < 2*Real.pi := by positivity
  have eq : (2*Real.pi) * actualTimeProjection ((-(2*Real.pi)⁻¹) • z) =
      -actualTimeProjection z := by
    rw [map_smul,smul_eq_mul,← mul_assoc,mul_neg,mul_inv_cancel₀ hp.ne',neg_one_mul]
  have a₁ := mul_le_mul_of_nonneg_left h₁ hp.le
  have a₂ := mul_le_mul_of_nonneg_left h₂ hp.le
  have ht := hz.1
  rw [timeCost,abs_lt] at ht
  rcases h with h|h <;> linarith

#print axioms XuGap.NativeSchwartz.timeCost
#print axioms XuGap.NativeSchwartz.coneBudget
#print axioms XuGap.NativeSchwartz.strictBudget
#print axioms XuGap.NativeSchwartz.budget_of_windows
#print axioms XuGap.NativeSchwartz.budget_iff
#print axioms XuGap.NativeSchwartz.strict_witness
#print axioms XuGap.NativeSchwartz.strict_point_window
#print axioms XuGap.NativeSchwartz.spatial_exclusion
#print axioms XuGap.NativeSchwartz.point_strip
end XuGap.NativeSchwartz

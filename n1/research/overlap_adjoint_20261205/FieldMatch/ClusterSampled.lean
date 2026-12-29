import ClusterDense

/-!
# From an integer height test on a countable set to every real radius
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

open Compose UniformGradient
open Continuum (PointFamily Motion Generators Sector Charges hookTests)

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {L ι : Type} [Group L] [TopologicalSpace L] {J : JointSpectrum H}
    {Z₀ : ContinuumSector J L ι} {F : PointMultiplet Z₀.fields.susy V τ}
    {C : MultipletChart Z₀ F} {Ω : H} {one : V}
    {p : Bool} {X Y : ℝ → ℝ → Op H} {a : ℝ}

variable {grid : ℕ → clusterSphere × ℝ} {U : Submodule ℂ V}
    {B β T : ℝ} {k : ℕ} {A : clusterSphere × ℝ → ℝ → Op H}


theorem cluster_band_rate (k : ℕ) (hβ : 0 < β) :
    ∀ᶠ a : ℝ in 𝓝[>] 0, 0 < a ∧ 12*a < 1 ∧ (k+1:ℝ)*a < β := by
  have c (x : ℝ) : Continuous (fun a : ℝ => x*a) := by fun_prop
  filter_upwards [self_mem_nhdsWithin,
    ((c 12).continuousWithinAt (s := Ioi 0) (x := 0)).tendsto.eventually
      (gt_mem_nhds (show (12:ℝ)*0 < 1 by norm_num)),
    ((c (k+1)).continuousWithinAt (s := Ioi 0) (x := 0)).tendsto.eventually
      (gt_mem_nhds (show (k+1:ℝ)*0 < β by simpa using hβ))]
    with a ha hb hc
  exact ⟨ha,hb,hc⟩

theorem cluster_sample_price (hB : 0 ≤ B) {n : ℕ} {t : ℝ}
    (ht : 0 ≤ t) (hn : (n:ℝ) ≤ a*t+1) (ha : (k+1:ℝ)*a < β) :
    halfDistance (-t) * (Real.exp 1 * ((B+1) * Real.exp ((1-β)*t + (k:ℝ)*n))) ≤
      (B+1)/2 * Real.exp (1+k) * Real.exp (-a*t) := by
  have h : 1 + ((1-β)*t + (k:ℝ)*n) + -t ≤ 1+k + -a*t := by
    linarith [mul_le_mul_of_nonneg_left hn (Nat.cast_nonneg (α := ℝ) k),
      mul_le_mul_of_nonneg_right ha.le ht]
  rw [halfDistance]
  calc
    _ = (B+1)/2 * Real.exp (1 + ((1-β)*t + (k:ℝ)*n) + -t) := by
      simp only [Real.exp_add]
      ring
    _ ≤ (B+1)/2 * Real.exp (1+k + -a*t) :=
      mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr h) (by positivity)
    _ = _ := by rw [Real.exp_add,mul_assoc]

theorem cluster_sampled (hg : J.cut 0 Ω = Ω)
    (h : ∀ w : clusterSphere, heatCompatible J (fun t => A (w,t)))
    (dense : DenseRange grid) (hB : 0 ≤ B) (hβ : 0 < β)
    (cont : ∀ K : ℝ, 0 < K → Continuous (fun z => A z K))
    (samples : clusterSamples C Ω A U grid B β T k)
    (hu : FiniteDimensional ℂ U) (pu : ∀ v ∈ U, SingleParity F p v) (w : clusterSphere) :
    clusterSpan C Ω p (fun t K => halfDistance (-t) • A (w,t) K) := by
  filter_upwards [cluster_band_rate k hβ] with a ha
  obtain ⟨ha,hm,hb⟩ := ha
  refine ⟨U,(B+1)/2 * Real.exp (1+k),hu,pu,by positivity,?_⟩
  filter_upwards [eventually_gt_atTop T,eventually_gt_atTop 12] with t hT ht
  have ht₀ : 0 ≤ t := by linarith
  let n := ⌈a*t⌉₊
  have n₁ : a*t ≤ (n:ℝ) := Nat.le_ceil _
  have n₂ : (n:ℝ) ≤ a*t+1 := (Nat.ceil_lt_add_one (by positivity)).le
  have n₃ : 6*(n:ℝ) < t := by linarith [mul_le_mul_of_nonneg_right hm.le ht₀]
  obtain ⟨v,hv,err⟩ := cluster_integer hg h dense hB cont samples w t ht₀ n
    hT n₃ _ (Real.exp_pos _) (Real.exp_le_exp.mpr n₁)
  refine ⟨_,U.smul_mem (halfDistance (-t) : ℂ) hv,?_⟩
  have hp : 0 ≤ halfDistance (-t) := by unfold halfDistance; positivity
  rw [map_smul,Pi.smul_apply,ContinuousLinearMap.smul_apply,ContinuousLinearMap.smul_apply,
    Complex.coe_smul,← smul_sub,norm_smul,Real.norm_of_nonneg hp]
  exact (mul_le_mul_of_nonneg_left err hp).trans (cluster_sample_price hB ht₀ n₂ hb)

#print axioms XuGap.EnergyUnits.cluster_band_rate
#print axioms XuGap.EnergyUnits.cluster_sample_price
#print axioms XuGap.EnergyUnits.cluster_sampled

end EnergyUnits
end XuGap

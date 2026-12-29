import ClusterContinuity

/-!
# Countably many heights and configurations on one common sector

The angular and radial grid is dense in the product. Only the original
ordered field, not a particular subtraction, must vary continuously.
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


def clusterSamples (C : MultipletChart Z₀ F) (Ω : H) (A : clusterSphere × ℝ → ℝ → Op H)
    (U : Submodule ℂ V) (grid : ℕ → clusterSphere × ℝ)
    (B β T : ℝ) (k : ℕ) : Prop :=
  ∀ j n : ℕ, T < (grid j).2 → 6 * (n:ℝ) < (grid j).2 → ∃ v ∈ U,
    ‖J.read (euclidean_wave (Real.exp (-(n:ℝ)),0)) (A (grid j) (Real.exp n) Ω -
      C.full v (Real.exp n) Ω)‖ ≤ B * Real.exp ((1-β)*(grid j).2 + (k:ℝ)*n)

theorem cluster_grid (dense : DenseRange grid) (_hB : 0 ≤ B)
    (cont : ∀ K : ℝ, 0 < K → Continuous (fun z => A z K))
    (h : clusterSamples C Ω A U grid B β T k) (z : clusterSphere × ℝ)
    (n : ℕ) (hT : T < z.2) (hn : 6 * (n:ℝ) < z.2) :
    ∃ v ∈ U, ‖J.read (euclidean_wave (Real.exp (-(n:ℝ)),0)) (A z (Real.exp n) Ω -
      C.full v (Real.exp n) Ω)‖ ≤ (B+1) * Real.exp ((1-β)*z.2 + (k:ℝ)*n) := by
  let K := Real.exp n
  let H₁ := J.read (euclidean_wave (Real.exp (-(n:ℝ)),0))
  let f := fun x => H₁ (A x K Ω)
  let g := fun x : clusterSphere × ℝ => Real.exp ((1-β)*x.2 + (k:ℝ)*n)
  have cf : Continuous f :=
    H₁.continuous.comp ((cont K (Real.exp_pos _)).clm_apply continuous_const)
  have cg : Continuous g := by unfold g; fun_prop
  have near : ∀ᶠ x in 𝓝 z, T < x.2 ∧ 6 * (n:ℝ) < x.2 ∧
      ‖f z - f x‖ + B*g x < (B+1)*g z := by
    have small : ‖f z - f z‖ + B*g z < (B+1)*g z := by
      simp only [sub_self,norm_zero,zero_add]
      exact mul_lt_mul_of_pos_right (lt_add_one _) (Real.exp_pos _)
    have c := (((continuous_const (y := f z)).sub cf).norm.add
      ((continuous_const (y := B)).mul cg)).tendsto z
    exact ((continuous_snd.tendsto z).eventually (lt_mem_nhds hT)).and
      (((continuous_snd.tendsto z).eventually (lt_mem_nhds hn)).and
        (c.eventually (gt_mem_nhds small)))
  obtain ⟨j,hj⟩ := dense.mem_nhds near
  obtain ⟨v,hv,e⟩ := h j n hj.1 hj.2.1
  refine ⟨v,hv,?_⟩
  rw [map_sub] at e ⊢
  exact (norm_sub_le_norm_sub_add_norm_sub _ (f (grid j)) _).trans
    ((add_le_add le_rfl e).trans hj.2.2.le)

theorem cluster_integer (hg : J.cut 0 Ω = Ω)
    (h : ∀ w : clusterSphere, heatCompatible J (fun t => A (w,t)))
    (dense : DenseRange grid) (hB : 0 ≤ B)
    (cont : ∀ K : ℝ, 0 < K → Continuous (fun z => A z K))
    (samples : clusterSamples C Ω A U grid B β T k)
    (w : clusterSphere) (t : ℝ) (ht : 0 ≤ t)
    (n : ℕ) (hT : T < t) (hn : 6 * (n:ℝ) < t)
    (d : ℝ) (hd : 0 < d) (hdn : d ≤ Real.exp n) :
    ∃ v ∈ U, ‖A (w,t) d Ω - C.full v d Ω‖ ≤
      Real.exp 1 * ((B+1) * Real.exp ((1-β)*t + (k:ℝ)*n)) := by
  obtain ⟨v,hv,c⟩ := cluster_grid dense hB cont samples (w,t) n hT hn
  let K := Real.exp n
  let Y := fun e => A (w,t) e Ω - C.full v e Ω
  have eq (e : ℝ) (he : 0 < e) (heK : e ≤ K) : J.cut e (Y K) = Y e := by
    have hX := congrArg (fun X : Op H => X Ω) (h w t ht e K he heK)
    have hO := congrArg (fun X : Op H => X Ω) (nested_field C v heK)
    simp only [ContinuousLinearMap.mul_apply,J.cut_ground hg he.le] at hX hO
    unfold Y
    rw [map_sub,hX,hO]
  have hi := heat_low_vector (Real.exp_pos (-(n:ℝ))).le (Real.exp_pos _).le
    _ (eq K (Real.exp_pos _) le_rfl)
  rw [show Real.exp (-(n:ℝ))*Real.exp n = 1 by rw [← Real.exp_add]; simp] at hi
  refine ⟨v,hv,?_⟩
  change ‖Y d‖ ≤ _
  rw [← eq d hd hdn]
  exact ((J.cut d).le_opNorm _).trans
    ((mul_le_of_le_one_left (norm_nonneg _) (J.cut_band d).contraction).trans
      (hi.trans (mul_le_mul_of_nonneg_left c (Real.exp_pos _).le)))

#print axioms XuGap.EnergyUnits.cluster_grid
#print axioms XuGap.EnergyUnits.cluster_integer

end EnergyUnits
end XuGap

import ClusterBound

/-!
# A point term multiplied by radial velocity needs no cluster expansion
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

open Continuum (Point Ops)
variable {s : Sector J.resolution.smooth} {m : Motion s} {g : Generators m}
    {Λ : Type*} {P : PointFamily m Λ} {q : Charges g P.grade}
    {w : Momentum} {z : Z} {v : ℂ} {ℓ : Fin 4 → Λ}
    {x : ℕ → ℝ → physicalSite q z w}

theorem cluster_single (A : Point s)
    (b : ∀ t K : ℝ, 1 ≤ K → ‖Y t K‖ ≤ ‖A.block K‖) :
    clusterSpan C Ω p (fun t K => halfDistance (-t) • Y t K) := by
  have hA := A.nonneg
  let n := A.order
  filter_upwards [cluster_exponents (σ := (n:ℝ)+1) (d := n) (ε := 0)
    (by norm_num) (by linarith)] with a ha
  refine ⟨⊥,A.cost*2^n*‖Ω‖/2,inferInstance,?_,by positivity,?_⟩
  · intro v hv
    rw [show v = 0 from hv]
    intro u
    rw [map_zero]
  filter_upwards [eventually_ge_atTop 0] with t ht
  obtain ⟨ha,_,hp⟩ := ha
  have hk : 1 ≤ Real.exp (a*t) := Real.one_le_exp_iff.mpr (by positivity)
  have h := (b t _ hk).trans ((A.bound (Real.exp_pos _)).trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (by positivity) (by linarith : 1+Real.exp (a*t) ≤ 2*Real.exp (a*t)) _) hA))
  refine ⟨0,Submodule.zero_mem _,?_⟩
  simp only [map_zero,Pi.zero_apply,ContinuousLinearMap.zero_apply,sub_zero,
    ContinuousLinearMap.smul_apply,norm_smul,Real.norm_of_nonneg
      (show 0 ≤ halfDistance (-t) by unfold halfDistance; positivity)]
  refine (mul_le_mul_of_nonneg_left (((Y t _).le_opNorm Ω).trans
    (mul_le_mul_of_nonneg_right h (norm_nonneg _))) (by unfold halfDistance; positivity)).trans ?_
  change Real.exp (-t)/2 * (A.cost*(2*Real.exp (a*t))^n * ‖Ω‖) ≤ _
  rw [mul_pow,← Real.exp_nat_mul]
  calc
    _ = A.cost*2^n*‖Ω‖/2 * Real.exp ((-1+n*a)*t) := by
      rw [show (-1+(n:ℝ)*a)*t = -t+(n:ℝ)*(a*t) by ring,Real.exp_add]
      ring
    _ ≤ _ := by
      exact mul_le_mul_of_nonneg_left
        (Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right (by nlinarith) ht)) (by positivity)

theorem cluster_correction (hx : siteComponents P ℓ v x)
    (i : Fin 8) (hy : ∀ t e : ℝ, 0 < e → Tendsto
      (fun j => correctionSlot (cutAt s e) (x j (Real.exp (-t)/2)) (x j (-(Real.exp (-t)/2))) i)
      atTop (𝓝 (Y t e))) :
    clusterSpan C Ω p (fun t K => halfDistance (-t) • Y t K) := by
  have single (k : Fin 4) (b : Bool)
      (eq : ∀ e j r, correctionSlot (cutAt s e) (x j (r/2)) (x j (-(r/2))) i =
        cutAt s e (siteRead g q.positive (P.point (ℓ k)) j (sitePosition w r b))) :
      ∀ t K : ℝ, 1 ≤ K → ‖Y t K‖ ≤ ‖(P.point (ℓ k)).block K‖ := by
    intro t K hk
    have h := zero_lt_one.trans_le hk
    apply le_of_tendsto (hy t K h).norm
    exact Eventually.of_forall fun j => by
      rw [eq]
      exact site_single_bound g q.positive _ h _ j
  have empty (eq : ∀ e j r, correctionSlot (cutAt s e) (x j (r/2)) (x j (-(r/2))) i = 0) :
      ∀ t K : ℝ, 1 ≤ K → ‖Y t K‖ ≤ ‖(P.point (ℓ 0)).block K‖ := by
    intro t K hk
    apply le_of_tendsto (hy t K (zero_lt_one.trans_le hk)).norm
    exact Eventually.of_forall fun j => by rw [eq,norm_zero]; exact norm_nonneg _
  have ex : ∃ k, ∀ t K : ℝ, 1 ≤ K → ‖Y t K‖ ≤ ‖(P.point (ℓ k)).block K‖ := by
    fin_cases i
    · exact ⟨3,single 3 false fun e j r => congrArg (cutAt s e) (first_component P ℓ hx 0 j r)⟩
    · exact ⟨3,single 3 true fun e j r => congrArg (cutAt s e) (second_component P ℓ hx 1 j r)⟩
    · exact ⟨0,empty fun _ _ _ => rfl⟩
    · exact ⟨0,empty fun _ _ _ => rfl⟩
    · exact ⟨1,single 1 false fun e j r => congrArg (cutAt s e) (first_component P ℓ hx 4 j r)⟩
    · exact ⟨1,single 1 true fun e j r => congrArg (cutAt s e) (second_component P ℓ hx 5 j r)⟩
    · exact ⟨2,single 2 false fun e j r => congrArg (cutAt s e) (first_component P ℓ hx 6 j r)⟩
    · exact ⟨2,single 2 true fun e j r => congrArg (cutAt s e) (second_component P ℓ hx 7 j r)⟩
  obtain ⟨k,hk⟩ := ex
  exact cluster_single (P.point (ℓ k)) hk

#print axioms XuGap.EnergyUnits.cluster_single
#print axioms XuGap.EnergyUnits.cluster_correction

end EnergyUnits
end XuGap

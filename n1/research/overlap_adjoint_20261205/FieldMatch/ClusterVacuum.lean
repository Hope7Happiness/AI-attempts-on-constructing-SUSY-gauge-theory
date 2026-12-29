import ClusterSpan

/-!
# Reinsert the scalar using the same point identity before undoing the heat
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

omit [CompleteSpace H] in
theorem cluster_stationary (hg : J.cut 0 Ω = Ω) (h : ℝ) :
    J.read (euclidean_wave (h,0)) Ω = Ω := by
  have e : J.read (euclidean_wave (h,0)) * J.cut 0 = J.cut 0 := by
    rw [JointSpectrum.cut,← J.mul (euclidean_bounded _) (energySymbol_bounded _)]
    apply congrArg J.read
    funext p
    by_cases hp : p.1 ≤ 0
    · simp [energySymbol,hp,euclidean_wave,translationWave,timePhase,max_eq_right hp]
    simp [energySymbol,hp]
  simpa only [ContinuousLinearMap.mul_apply,hg] using
    congrArg (fun M : Op H => M Ω) e

theorem cluster_scalar (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (hg : J.cut 0 Ω = Ω) {K h : ℝ} (hk : 0 ≤ K)
    {A O : H} {v : V} (m : ℂ) (Y : Op H)
    (x : J.cut K A = J.read (euclidean_wave (h,0)) (Y Ω))
    (u : J.cut K O = J.read (euclidean_wave (h,0)) (C.full v K Ω)) :
    J.cut K (A - m • Ω - O) =
      J.read (euclidean_wave (h,0)) (Y Ω - C.full (v + m • one) K Ω) := by
  simp only [map_sub,map_smul,map_add,Pi.add_apply,Pi.smul_apply,
    ContinuousLinearMap.add_apply,ContinuousLinearMap.smul_apply,x,u,
    C.unit_band k hn,J.cut_ground hg hk,cluster_stationary hg]
  abel

theorem cluster_undo (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (hg : J.cut 0 Ω = Ω) (hc : heatCompatible J X)
    {h K t : ℝ} (ht : 0 ≤ t) (hh : 0 < h) (hk : 0 < K) (e : h*K = 1)
    {A O : H} {v : V} (m : ℂ)
    (x : J.cut K A = J.read (euclidean_wave (h,0)) (X t K Ω))
    (u : J.cut K O = J.read (euclidean_wave (h,0)) (C.full v K Ω)) :
    ‖(halfDistance (-t) • X t K) Ω -
      C.full ((halfDistance (-t) : ℂ) • (v + m • one)) K Ω‖ ≤
      Real.exp 1 * (halfDistance (-t) * ‖A - m • Ω - O‖) := by
  have f (T : Op H) (a : J.cut K * T * J.cut K = T) : J.cut K (T Ω) = T Ω := by
    simpa only [ContinuousLinearMap.mul_apply,J.cut_ground hg hk.le] using
      congrArg (fun M : Op H => M Ω) a
  have fixed : J.cut K (X t K Ω - C.full (v+m • one) K Ω) =
      X t K Ω - C.full (v+m • one) K Ω := by
    rw [map_sub,f _ (hc t ht K K hk le_rfl),f _ (nested_field C _ le_rfl)]
  have h₀ := heat_low_vector hh.le hk.le _ fixed
  rw [e,← cluster_scalar k hn hg hk.le m _ x u] at h₀
  have h₁ := ((J.cut K).le_opNorm (A - m • Ω - O)).trans
    (mul_le_of_le_one_left (norm_nonneg _) (J.cut_band K).contraction)
  have hp : 0 ≤ halfDistance (-t) := by unfold halfDistance; positivity
  rw [map_smul,Pi.smul_apply,ContinuousLinearMap.smul_apply,ContinuousLinearMap.smul_apply,
    Complex.coe_smul,← smul_sub,norm_smul,Real.norm_of_nonneg hp,mul_left_comm (Real.exp 1)]
  exact mul_le_mul_of_nonneg_left (h₀.trans
    (mul_le_mul_of_nonneg_left h₁ (Real.exp_pos _).le)) hp

#print axioms XuGap.EnergyUnits.cluster_stationary
#print axioms XuGap.EnergyUnits.cluster_scalar
#print axioms XuGap.EnergyUnits.cluster_undo

end EnergyUnits
end XuGap

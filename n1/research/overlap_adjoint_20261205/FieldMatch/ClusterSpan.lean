import ClusterScale

/-!
# Unions of the finite point-field spaces for the two orders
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

def clusterSpan (C : MultipletChart Z₀ F) (Ω : H) (p : Bool) (X : ℝ → ℝ → Op H) : Prop :=
  ∀ᶠ a : ℝ in 𝓝[>] 0, ∃ (U : Submodule ℂ V) (B : ℝ), FiniteDimensional ℂ U ∧
    (∀ v ∈ U, SingleParity F p v) ∧ 0 ≤ B ∧ ∀ᶠ t : ℝ in atTop, ∃ v ∈ U,
      ‖X t (Real.exp (a*t)) Ω - C.full v (Real.exp (a*t)) Ω‖ ≤ B * Real.exp (-a*t)

theorem cluster_combine (hx : clusterSpan C Ω p X) (hy : clusterSpan C Ω p Y) (z : ℂ) :
    clusterSpan C Ω p (fun t d => X t d + z • Y t d) := by
  filter_upwards [hx,hy] with a ha hb
  obtain ⟨U,B,hU,pu,b,ex⟩ := ha
  obtain ⟨W,D,hW,pw,d,ey⟩ := hb
  refine ⟨U ⊔ W,B+‖z‖*D,Submodule.finiteDimensional_sup U W,?_,by positivity,?_⟩
  · intro v hv
    obtain ⟨i,hi,j,hj,rfl⟩ := Submodule.mem_sup.mp hv
    exact (pu i hi).add (pw j hj)
  filter_upwards [ex,ey] with t ht ht'
  obtain ⟨u,hu,h₁⟩ := ht
  obtain ⟨w,hw,h₂⟩ := ht'
  refine ⟨u+z • w,Submodule.mem_sup.mpr ⟨_,hu,_,W.smul_mem z hw,rfl⟩,?_⟩
  simp only [map_add,map_smul,Pi.add_apply,Pi.smul_apply,ContinuousLinearMap.add_apply,
    ContinuousLinearMap.smul_apply,add_sub_add_comm,← smul_sub]
  refine (norm_add_le _ _).trans ?_
  rw [norm_smul,add_mul,mul_assoc ‖z‖]
  exact add_le_add h₁ (mul_le_mul_of_nonneg_left h₂ (norm_nonneg _))

theorem cluster_add (hx : clusterSpan C Ω p X) (hy : clusterSpan C Ω p Y) :
    clusterSpan C Ω p (fun t d => X t d + Y t d) := by
  simpa only [one_smul] using cluster_combine hx hy 1

theorem cluster_sub (hx : clusterSpan C Ω p X) (hy : clusterSpan C Ω p Y) :
    clusterSpan C Ω p (fun t d => X t d - Y t d) := by
  simpa only [neg_one_smul,sub_eq_add_neg] using cluster_combine hx hy (-1)

theorem cluster_convert (hx : clusterSpan C Ω p X)
    (e : ∀ t d, 0 < d → Y t d = X t d) : clusterSpan C Ω p Y := by
  filter_upwards [hx] with a ha
  obtain ⟨U,B,hU,pu,b,ex⟩ := ha
  refine ⟨U,B,hU,pu,b,?_⟩
  filter_upwards [ex] with t ht
  rw [e _ _ (Real.exp_pos _)]
  exact ht

theorem cluster_basis (hx : clusterSpan C Ω p X) : reflectedExpansion C Ω p X := by
  obtain ⟨a,ha,U,B,hU,pu,b,ex⟩ :=
    ((show ∀ᶠ a : ℝ in 𝓝[>] 0, 0 < a from self_mem_nhdsWithin).and hx).exists
  let E := Module.finBasis ℂ U
  let O := fun i => (E i : V)
  refine ⟨_,O,fun i => pu _ (E i).property,a,a,B,ha,ha,b,?_⟩
  filter_upwards [ex] with t ht
  obtain ⟨v,hv,err⟩ := ht
  let c := E.repr ⟨v,hv⟩
  have mem : C.full v (Real.exp (a*t)) Ω ∈
      Set.range (windowColumns Ω (wilsonLabels C O) (Real.exp (a*t))) := by
    refine ⟨fun i => c i,?_⟩
    let f := (LinearMap.proj (Real.exp (a*t))).comp (C.full.comp U.subtype)
    have e := congrArg f (E.sum_repr ⟨v,hv⟩)
    simp only [map_sum,map_smul] at e
    exact congrArg (fun M : Op H => M Ω) e
  exact (Metric.infDist_le_dist_of_mem mem).trans ((dist_eq_norm _ _).trans_le err)

#print axioms XuGap.EnergyUnits.cluster_combine
#print axioms XuGap.EnergyUnits.cluster_add
#print axioms XuGap.EnergyUnits.cluster_sub
#print axioms XuGap.EnergyUnits.cluster_convert
#print axioms XuGap.EnergyUnits.cluster_basis

end EnergyUnits
end XuGap

import ClusterVacuum

/-!
# Reflected Euclidean estimate for an unscaled ordered cluster

The number multiplying the unit is the original state subtraction.
The vector in U includes the derivative terms and is independent of h.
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

def clusterEstimate (C : MultipletChart Z₀ F) (Ω : H) (p : Bool)
    (X : ℝ → ℝ → Op H) : Prop :=
  ∃ (U : Submodule ℂ V) (A : ℝ → ℝ → H) (O : ℝ → V → H)
    (m : ℝ → ℂ) (D : ℝ → V) (σ ε d B r₀ h₀ : ℝ),
    FiniteDimensional ℂ U ∧ (∀ v ∈ U, SingleParity F p v) ∧
    0 < ε ∧ ε ≤ 1/2 ∧ σ + ε < d + 2 ∧ 0 ≤ B ∧ 0 < r₀ ∧ 0 < h₀ ∧
    ∀ r : ℝ, 0 < r → r ≤ r₀ → D r ∈ U ∧ (p = true → m r = 0) ∧
    ∀ h : ℝ, r ^ (1-ε) ≤ h → h ≤ h₀ →
      ‖A r h - m r • Ω - O h (D r)‖ ≤ B * r ^ (-σ-ε) * (r/h) ^ (d+1) ∧
      ∀ K : ℝ, 1 ≤ K →
        J.cut K (A r h) = J.read (euclidean_wave (h,0)) (X (-Real.log r) K Ω) ∧
        ∀ v ∈ U, J.cut K (O h v) = J.read (euclidean_wave (h,0)) (C.full v K Ω)

theorem cluster_extend (k : ScalarIdentity F one) (U : Submodule ℂ V)
    (hu : FiniteDimensional ℂ U) (pu : ∀ v ∈ U, SingleParity F p v) :
    ∃ W : Submodule ℂ V, FiniteDimensional ℂ W ∧ (∀ v ∈ W, SingleParity F p v) ∧
      ∀ v ∈ U, ∀ m : ℂ, (p = true → m = 0) → v + m • one ∈ W := by
  cases p
  · let T := Submodule.span ℂ {one}
    have ht : FiniteDimensional ℂ T := Module.Finite.span_singleton ℂ one
    refine ⟨U ⊔ T,Submodule.finiteDimensional_sup U T,?_,fun v hv m _ =>
      Submodule.mem_sup.mpr ⟨v,hv,_,T.smul_mem m (Submodule.subset_span (mem_singleton one)),rfl⟩⟩
    intro v hv
    obtain ⟨x,hx,y,hy,rfl⟩ := Submodule.mem_sup.mp hv
    obtain ⟨z,rfl⟩ := Submodule.mem_span_singleton.mp hy
    exact (pu _ hx).add (k.even.scale z)
  · refine ⟨U,hu,pu,fun v hv m hm => ?_⟩
    simpa only [hm rfl,zero_smul,add_zero] using hv

theorem cluster_bound (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (hg : J.cut 0 Ω = Ω) (hc : heatCompatible J X) (hx : clusterEstimate C Ω p X) :
    clusterSpan C Ω p (fun t K => halfDistance (-t) • X t K) := by
  obtain ⟨U,A,O,m,D,σ,ε,d,B,r₀,h₀,hu,pu,_,he,gap,hB,hr,hh,est⟩ := hx
  obtain ⟨W,hw,pw,put⟩ := cluster_extend k U hu pu
  filter_upwards [cluster_exponents (by linarith : ε < 1) gap] with a ha
  obtain ⟨ha,ae,price⟩ := ha
  refine ⟨W,Real.exp 1 * (B/2),hw,pw,by positivity,?_⟩
  filter_upwards [cluster_heights hr hh ha ae] with t ht
  obtain ⟨ht,h₁,h₂,h₃,h₄⟩ := ht
  obtain ⟨hd,hm,local'⟩ := est _ (Real.exp_pos _) h₁
  obtain ⟨err,read⟩ := local' _ h₂ h₃
  obtain ⟨x,u⟩ := read _ h₄
  rw [Real.log_exp,neg_neg] at x
  have unit : Real.exp (-(a*t)) * Real.exp (a*t) = 1 := by rw [← Real.exp_add]; simp
  have hp : 0 ≤ halfDistance (-t) := by unfold halfDistance; positivity
  refine ⟨_,W.smul_mem (halfDistance (-t) : ℂ) (put _ hd _ hm),?_⟩
  refine (cluster_undo k hn hg hc ht (Real.exp_pos _) (Real.exp_pos _) unit _ x (u _ hd)).trans ?_
  rw [mul_assoc (Real.exp 1) (B/2)]
  exact mul_le_mul_of_nonneg_left
    ((mul_le_mul_of_nonneg_left err hp).trans (cluster_radial_price hB ht price)) (Real.exp_pos _).le

#print axioms XuGap.EnergyUnits.cluster_extend
#print axioms XuGap.EnergyUnits.cluster_bound

end EnergyUnits
end XuGap

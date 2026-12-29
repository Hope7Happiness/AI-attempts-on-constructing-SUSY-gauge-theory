import D4Bridge.TurnEquator

/-! Take one prescribed finite part in all directions. Separation turns scalar covariance tests into an equality of local fields. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V} {c : FinitePart} {ξ : ℂ}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} {Y : SpecialTensor R} {d : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
attribute [local instance] mean_finite
variable {O : WilsonTable (AngularHilbert d) V}

variable {P : PointParity R} {K : TensorBasis V} {u : WeylPair} {ω : UnitSphere₃}

def onSpherePart {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (O : WilsonTable E V) (c : FinitePart) (s : V) : ℂ × E →ₗ[ℂ] V :=
  ∑ j, c.value (O.c j) • (((O.op j).flip s).flip s)

theorem onSphere_read {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (O : WilsonTable E V) (c : FinitePart) (s : V) (f : V →ₗ[ℂ] ℂ) (p : ℂ × E) :
    f (onSpherePart O c s p) = c.value (fun t => f (O.value s s p t)) := by
  have e : (fun t => f (O.value s s p t)) = ∑ j, f (O.op j p s s) • O.c j := by
    funext t
    simp only [WilsonTable.value,map_sum,map_smul,Finset.sum_apply,Pi.smul_apply,
      smul_eq_mul,mul_comm]
  rw [e]
  simp only [onSpherePart,LinearMap.sum_apply,LinearMap.smul_apply,LinearMap.flip_apply,
    map_sum,map_smul,smul_eq_mul,mul_comm]

theorem onSphere_center {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (O : WilsonTable E V) (c : FinitePart) (s : V) :
    onSpherePart O c s (1,0) = O.collision c s := by
  simp only [onSpherePart,WilsonTable.collision,LinearMap.sum_apply,LinearMap.smul_apply,
    LinearMap.flip_apply]

theorem onSphere_turn (cov : channelTests P K Y s P₀ O)
    {L : Momentum ≃ₗᵢ[ℝ] Momentum} {M : Module.End ℂ V}
    (h : allowedTurn P K (L,M)) (hm : M s = s) (c : FinitePart) (ω : UnitSphere₃) :
    M (onSpherePart O c s (sphereInput d ω)) =
      onSpherePart O c s (sphereInput d (sphereTurn L ω)) := by
  have ho : collisionOrbit P Y s s s :=
    ⟨false,s,s,(pair_required Y s).scalar,1,Or.inl (by simp)⟩
  apply P₀.detects
  intro i
  have e := tail_limit (channel_all cov (⟨(L,M),h⟩,ω,⟨(s,s),ho⟩,i))
  change (P₀.eval i).comp M (onSpherePart _ _ _ _) = _
  rw [onSphere_read,onSphere_read,← sub_eq_zero,← map_sub]
  apply c.limit
  convert e using 1
  funext t
  simp only [comparedSeries,hm,Pi.sub_apply,LinearMap.comp_apply]

#print axioms XuGap.NativeSchwartz.onSpherePart
#print axioms XuGap.NativeSchwartz.onSphere_read
#print axioms XuGap.NativeSchwartz.onSphere_center
#print axioms XuGap.NativeSchwartz.onSphere_turn
end XuGap.NativeSchwartz

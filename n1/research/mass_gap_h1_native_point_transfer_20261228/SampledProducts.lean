import D4Bridge.OrderedSignal

/-! The finite selection uses the ordered tensor span. The two lists record whether the displacement contributes a radius. -/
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

variable {α : Type} {G : SphereFlows α} {ρ : SphereLaw}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {A : AngleModes ρ G E} {O : WilsonTable E V}
    {ω : UnitSphere₃} {a w : V} {p q : Bool}

variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} {Y : SpecialTensor R}

def sampledProducts (Y : SpecialTensor R) (A : AngleModes ρ G E)
    (O : WilsonTable E V) (s : V) : Prop :=
  ∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ b, ∀ z ∈ collisionSamples Y s b,
    orderedSignal C A O ω b z.1 z.2 ∈ energySignals Z

theorem products_iff :
    sampledProducts Y A O s ↔ ∀ ω : UnitSphere₃, ω.val 0 = 0 →
      CollisionList Y s (fun b a w => orderedSignal C A O ω b a w ∈ energySignals Z) := by
  unfold sampledProducts
  apply forall_congr'
  intro ω
  apply forall_congr'
  intro _
  exact (samples_iff (fun b _ _ e h =>
    pair_test (orderedSignal C A O ω b) (energySignals Z) h e)).symm

theorem axis_products {T : Type} [AddCommGroup T] [Module ℂ T] (L : V →ₗ[ℂ] V →ₗ[ℂ] T)
    (D : Submodule ℂ T) {s : V} {ξ : Momentum → V}
    (h : onAxes (fun a w => L a w ∈ D) ξ s) (x : Momentum)
    (he : ξ x = ∑ i, (x i:ℂ) • ξ (euclidAxis i)) :
    onBoth (fun a w => L a w ∈ D) (ξ x) s := by
  simp only [onBoth,he]
  constructor
  · rw [map_sum,LinearMap.sum_apply]
    apply D.sum_mem
    intro i _
    rw [map_smul,LinearMap.smul_apply]
    exact D.smul_mem _ (h i).1
  rw [map_sum]
  apply D.sum_mem
  intro i _
  rw [map_smul]
  exact D.smul_mem _ (h i).2

#print axioms XuGap.NativeSchwartz.sampledProducts
#print axioms XuGap.NativeSchwartz.products_iff
#print axioms XuGap.NativeSchwartz.axis_products
end XuGap.NativeSchwartz

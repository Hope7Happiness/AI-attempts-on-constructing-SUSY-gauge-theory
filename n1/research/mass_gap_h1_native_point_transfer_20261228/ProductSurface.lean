import D4Bridge.SignedProducts

/-! Recover all three surface estimates from the selected ordered pairs. Each pair may have its own decay rate and damping order. -/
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

theorem product_surface (T : CapLift Z.action) (src : ScalarSource C s l) (P : PointParity R)
    (hi : O.integrable) (hp : sampledProducts Y A O s) :
    surfaceProbes (wordEnergy C) Y A O s := by
  have h := products_iff.mp hp
  refine ⟨hi,?_,?_,?_⟩
  · intro ω hw i
    exact signal_gradient src.scalar.1 (F.oneForm_odd _ _)
      (sample_form _ _ ((h ω hw).gradient (spinUnit i)))
  · intro ω hw u _ _
    exact signal_current src.scalar.1 (F.current_odd u) ((h ω hw).light u)
  intro ω hw u hu hn
  have m := Y.motion T src P.axial (B.rest hu) (halfSite_normal hw hn)
  exact signal_curl m.scalar m.current m.velocity m.primitive
    (sample_primitive u (halfSite ω) ((h ω hw).curl u))
    (sample_form (conj u) _ ((h ω hw).two u))

#print axioms XuGap.NativeSchwartz.product_surface
end XuGap.NativeSchwartz

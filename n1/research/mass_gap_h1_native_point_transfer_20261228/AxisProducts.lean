import D4Bridge.SampledProducts
import XuGap.TransverseBoost

/-! Recover arbitrary displacements from the four coordinate readings without changing either field in the opposite slot. -/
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

theorem read_axes (L : SpinSlot → V) (x : Momentum) :
    directionRead x L = ∑ i, (x i : ℂ) • directionRead (euclidAxis i) L := by
  have e (i : Fin 4) : directionRead (euclidAxis i) L = pauliRead i L := by
    simp [directionRead,euclidAxis_read,ite_smul]
  simp_rw [e]
  rfl

omit [MeasurableSpace Λ] in
theorem sample_form (z : WeylPair) (x : Momentum)
    (h : onAxes (fun a w => orderedSignal C A O ω true a w ∈ energySignals Z)
      (F.covector z) s) :
    onBoth (fun a w => orderedSignal C A O ω true a w ∈ energySignals Z)
      (F.oneForm x z) s := by
  refine axis_products (orderedSignal C A O ω true) (energySignals Z) h x ?_
  simp_rw [PointMultiplet.covector,PointMultiplet.oneForm_read]
  exact read_axes _ _

theorem sample_primitive (u : WeylPair) (x : Spatial)
    (h : onAxes (fun a w => orderedSignal C A O ω true a w ∈ energySignals Z)
      (Y.velocity u) s) :
    onBoth (fun a w => orderedSignal C A O ω true a w ∈ energySignals Z)
      (Y.primitive u x) s := by
  refine axis_products (orderedSignal C A O ω true) (energySignals Z) h (spaceVector x) ?_
  exact read_axes (fun j => F.columnB u (oppositeColumn u) (Y.site u) j.1 j.2) _

#print axioms XuGap.NativeSchwartz.read_axes
#print axioms XuGap.NativeSchwartz.sample_form
#print axioms XuGap.NativeSchwartz.sample_primitive
end XuGap.NativeSchwartz

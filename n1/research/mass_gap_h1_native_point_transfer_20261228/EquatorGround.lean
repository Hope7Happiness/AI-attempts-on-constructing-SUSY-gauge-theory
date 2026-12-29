import D4Bridge.GroundSignal
import D4Bridge.VacuumComparison

/-! Read the scalar row on the vacuum at a spacelike equatorial point. The two compact tests factor at every width, before either limit. -/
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

theorem ground_equator (src : ScalarSource C s l) (h : sampledProducts Y A O s)
    (hω : ω.val 0 = 0) :
    exponentialTail (fun t => (C.mean s)^2 - C.mean (O.value s s (1,A.eval ω) t)) := by
  refine signal_limit ((products_iff.mp h ω hω).scalar) (empty_exterior Z) (empty_exterior Z) ?_
  intro t
  refine tendsto_const_nhds.congr' (Eventually.of_forall fun j => ?_)
  rw [ordered_entry C A O ω false src.scalar.1 src.scalar.1,buffer_ground,
    moving_vacuum src (halfSite_ne hω)]
  simp only [SiteData.rate,Bool.false_eq_true,↓reduceIte,one_mul]
  rfl

theorem ground_equator_part (src : ScalarSource C s l) (h : sampledProducts Y A O s)
    (hω : ω.val 0 = 0) (c : FinitePart) :
    c.value (fun t => C.mean (O.value s s (1,A.eval ω) t)) = (C.mean s)^2 := by
  have e : c.value ((fun _ => (C.mean s)^2) -
      (fun t => C.mean (O.value s s (1,A.eval ω) t))) = 0 :=
    c.limit (tail_limit (ground_equator src h hω))
  rw [map_sub,c.limit tendsto_const_nhds] at e
  exact (sub_eq_zero.mp e).symm

#print axioms XuGap.NativeSchwartz.ground_equator
#print axioms XuGap.NativeSchwartz.ground_equator_part
end XuGap.NativeSchwartz

import D4Bridge.AngularWeights
import D4Bridge.OrbitChannels

/-! Angular moments and homogeneous covariance constraints as scalar readings. The latter have zero target and compare fields on the actual collision orbit. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped InnerProductSpace ComplexConjugate ENNReal Classical


variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {B₀ : TensorBasis V} {R : PointLorentz C B}
    {P : PointParity R} {Y : SpecialTensor R}
open scoped TensorProduct
variable {l : V}
variable {d n : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V}
    {D : LocalShapes V d n} {s : V}

variable {q : SignalRow n → Prop} {c : Fin n → ℝ → ℂ}

def angleRows (D : LocalShapes V d n) (Y : SpecialTensor R) (s : V)
    (P₀ : Separated I V) (A₀ : SiteData I V) : Set (SignalRow n) :=
  {x | ∃ b, ∃ p ∈ collisionSamples Y s b, ∃ i, ∃ a ∈ sampleAngles (sampleDegree d b),
    x = angularRow D P₀ A₀ i p.1 p.2 b (indexedMonomial (sampleDegree d b) a)}

theorem all_angles : (∀ x ∈ angleRows D Y s P₀ A₀, q x) ↔
    ∀ b, ∀ p ∈ collisionSamples Y s b, ∀ i, ∀ a ∈ sampleAngles (sampleDegree d b),
      q (angularRow D P₀ A₀ i p.1 p.2 b (indexedMonomial (sampleDegree d b) a)) := by
  constructor
  · exact fun h b p hp i a ha => h _ ⟨b,p,hp,i,a,ha,rfl⟩
  · rintro h _ ⟨b,p,hp,i,a,ha,rfl⟩
    exact h b p hp i a ha

theorem fits_angles : (∀ x ∈ angleRows D Y s P₀ A₀, fitsRow c x) ↔
    observedMoments Y s P₀ A₀ (shapeTable D c) := by
  rw [all_angles]
  unfold observedMoments
  exact forall_congr' fun _ => forall_congr' fun _ => forall_congr' fun _ =>
    forall_congr' fun _ => forall_congr' fun _ => forall_congr' fun _ =>
      angular_fits _ _ _ _ _ _ _ _ _

def spinRow (D : LocalShapes V d n) (P₀ : Separated I V)
    (u : OrbitProbe P B₀ Y s I) : SignalRow n :=
  ⟨0,channelRow (shapeTable D 0) P₀ u,0⟩

def spinSignalRows (D : LocalShapes V d n) (P : PointParity R) (K : TensorBasis V)
    (Y : SpecialTensor R) (s : V) (P₀ : Separated I V) : Set (SignalRow n) :=
  range (spinRow (P := P) (B₀ := K) (Y := Y) (s := s) D P₀)

theorem usable_spin (x) (hx : x ∈ spinSignalRows D P B₀ Y s P₀) : usableRow x := by
  obtain ⟨u,rfl⟩ := hx
  exact ⟨Nat.zero_le _,0,integrableSignals.zero_mem,EventuallyEq.rfl⟩

theorem fits_spin : (∀ x ∈ spinSignalRows D P B₀ Y s P₀, fitsRow c x) ↔
    channelTests P B₀ Y s P₀ (shapeTable D c) := by
  have he (u : OrbitProbe P B₀ Y s I) :
      fitsRow c (spinRow D P₀ u) ↔ exponentialTail (comparedSeries P₀ (shapeTable D c) u) := by
    rw [compared_mix]
    change (0 : ℝ → ℂ) - channelMix c (channelRow (shapeTable D c) P₀ u) ∈ exponentialSpace ↔
      channelMix c (channelRow (shapeTable D c) P₀ u) ∈ exponentialSpace
    rw [zero_sub,Submodule.neg_mem_iff]
  constructor
  · exact fun h u _ => (he u).mp (h _ (mem_range_self u))
  · rintro h _ ⟨u,rfl⟩
    exact (he u).mpr (channel_all h u)

#print axioms XuGap.NativeSchwartz.angleRows
#print axioms XuGap.NativeSchwartz.all_angles
#print axioms XuGap.NativeSchwartz.fits_angles
#print axioms XuGap.NativeSchwartz.spinRow
#print axioms XuGap.NativeSchwartz.spinSignalRows
#print axioms XuGap.NativeSchwartz.usable_spin
#print axioms XuGap.NativeSchwartz.fits_spin
end XuGap.NativeSchwartz

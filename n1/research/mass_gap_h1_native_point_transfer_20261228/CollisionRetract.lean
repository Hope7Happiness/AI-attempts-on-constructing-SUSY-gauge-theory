import D4Bridge.PairTurns
import D4Bridge.PairDomain
import D4Bridge.OrbitFrame

/-! Selecting a retraction on the actual collision domain and expressing rotations in a tensor window. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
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
variable {W : Submodule ℂ (V ⊗[ℂ] V)} {p : Module.End ℂ (V ⊗[ℂ] V)}
variable {m : ℕ} {A : TensorWindow B₀ m}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {O : WilsonTable E V} {s : V}

theorem collision_retract (Y : SpecialTensor R) (s : V) (D : TensorLaw P B₀)
    (hf : ∀ x, polyReading B (fun g => R.act g x)) :
    ∃ p : Module.End ℂ (V ⊗[ℂ] V), fixesRange (collisionDomain P Y s) p ∧
      ∀ g, allowedTurn P B₀ g → intertwines p g.2 := by
  obtain ⟨p,hp,he,hs⟩ := spin_retraction P hf (domain_spin P Y s) (domain_parity P Y s)
  exact ⟨p,hp,fun _ h => turn_intertwines D he hs h⟩

theorem rotate_window (D : TensorLaw P B₀)
    (A : TensorWindow B₀ m) {g} (hg : allowedTurn P B₀ g) (x : SlotSpace m) :
    A.restore (A.compress g.2 x) = g.2 (A.restore x) := by
  have e (v : V) : B₀.central A.mask (g.2 v) = g.2 (B₀.central A.mask v) := by
    rcases hg with rfl | ⟨u,r,a,ha,t,rfl⟩ | ⟨t,rfl⟩
    · exact (D.central_parity _ _).symm
    · simp only [RestAxes.fieldTurn,LinearMap.comp_apply,D.central_turn,B₀.central_angle]
    · exact B₀.central_angle _ _ _ _
  rw [TensorWindow.compress,LinearMap.comp_apply,LinearMap.comp_apply,A.restore_read,
    e,← A.restore_read,A.read_restore]

variable [IsTopologicalGroup Λ] [BorelSpace Λ] [LocallyCompactSpace Λ] [SecondCountableTopology Λ]

theorem frame_polynomial (det : slotDetection C) (cover : pointLabels C) (h : orbitReadings C B)
    (x : V) : polyReading B (fun g => (orbitFrame det cover h).1.act g x) :=
  point_expansion (labels_parity h.1) det cover h.2.2.1 x

#print axioms XuGap.NativeSchwartz.collision_retract
#print axioms XuGap.NativeSchwartz.rotate_window
#print axioms XuGap.NativeSchwartz.frame_polynomial
end XuGap.NativeSchwartz

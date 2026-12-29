import ReflectedGap
import ClusterTests

/-!
# The remaining angular data after the ordered cluster estimates
-/
noncomputable section
open Filter Topology MeasureTheory Asymptotics Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits
open Compose UniformGradient
open Continuum (PointFamily Fields Sector Motion Generators Charges Currents Ops hookTests Packet)

set_option maxHeartbeats 4600000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 6000


attribute [local instance] spinTopology spinSpace spinT2 spinCompact
  spinCountable spinContinuous spinBorel spinMeasMul
attribute [local instance] spinAct spin_measurable_action joint_columns_finite

variable {H : Type} {V τ : Type} {Λ : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [AddCommGroup V] [Module ℂ V]
    {G ι : Type} [Group G] [TopologicalSpace G] [MeasurableSpace G]
    {J₀ : JointSpectrum H} {Z₀ : ContinuumSector J₀ G ι}
    {F₀ : PointMultiplet Z₀.fields.susy V τ} {C₀ : MultipletChart Z₀ F₀}
    {φ one : V} {s : Sector J₀.resolution.smooth} {m : Motion s}

variable {Y : Type} [AddCommGroup Y] [Module ℂ Y]
    {S : DottedSpin Y Z}

variable {G₁ E₁ F₁ Y₂ I₁ J₁ : Type} [Group G₁] [MeasurableSpace G₁] [MeasurableMul₂ G₁] [MeasurableInv G₁]
    [NormedAddCommGroup E₁] [NormedSpace ℂ E₁] [NormedSpace ℝ E₁] [FiniteDimensional ℂ E₁]
    [NormedAddCommGroup F₁] [NormedSpace ℂ F₁] [NormedSpace ℝ F₁] [FiniteDimensional ℂ F₁]
    [AddCommGroup Y₂] [Module ℂ Y₂] {P₁ : Separated I₁ E₁} {P₂ : Separated J₁ F₁}
    {M₁ : MovingProbes P₁ (atTop : Filter ℝ)} {N₁ : MovingProbes P₂ (atTop : Filter ℝ)}
    {R₁ : NeutralRing G₁ E₁ F₁ Y₂} {m₁ : E₁ →ₗ[ℂ] ℂ} {ξ ξP : ℂ}
    {D₁ : PeriodicComparison R₁ M₁ N₁ m₁ ξ ξP}
    {g : Generators m} {Ψ : PointFamily m Λ} {q : Charges g Ψ.grade}

local notation "lo" => 𝓝[>] (0:ℝ)
variable {A T W J : Type}
    [NormedAddCommGroup A] [InnerProductSpace ℂ A] [FiniteDimensional ℂ A]
    [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]
    {B₀ : SpinKinematics Z₀.action} {R₀ : SpinSlots 1 5 →ₗ[ℂ] V}
    {D : SphereModes A} {M : PairFields C₀ φ one S D₁}
    {fp : FinitePart}
    {L₀ : Finset UniformGradient.Chart} {v : ℂ} {ℓ : Fin 4 → Λ}

def cluster_arc (T₀ : SpinMultiplet C₀ B₀ R₀)
    (M : PairFields C₀ φ one S D₁) (eq : q.physical = Z₀.fields.susy)
    (h : PointScalar F₀ φ) (k : ScalarIdentity F₀ one) (hn : C₀.normalizedUnit one)
    (spin : SL2 → H ≃ₗᵢ[ℂ] H) (T W J : Type) [AddCommGroup T] [Module ℂ T]
    [AddCommGroup W] [Module ℂ W] (D : SphereModes A)
    (N : Momentum → ArcWilson C₀ M.embed true (first_integral C₀ φ)) (fp : FinitePart)
    (z : Z) (hz : det z (perp z) = 1) (w : Momentum) : Prop :=
  ∃ (R : RotationFields Y) (A' : RotationTests T) (φ' : T →ₗ[ℂ] Y →ₗ[ℂ] W)
    (L : PointBoost R.q) (shell : RotationShell R A' φ' J)
    (d : DottedFrame S z R.q) (a : PhysicalFrame M d L shell)
    (second : ArcWilson C₀ M.embed false (second_integral C₀ R₀ φ z)),
    let r := (M.data h k hn).reference fp
    let G := active_gradient D M h k hn (reflectedGradient N 0) fp w
    let C := (PhysicalFrame.derive (Ψ := Ψ) q a eq h k hn fp hz).collision G
    let U := arc_motion (P := Ψ) T₀ q (N w) second D M.separates a.charges eq h hz
    let G' := U.read a.charges
    (∀ n, d.act (S.component n r.v) ≠ 0 →
      tensorCut spin (resolved Ψ) n (C₀.full (M.embed (d.act (S.component n r.v))))) ∧
    regular_arcs (N w) second ∧ finite_modes D a.U ∧
    pointExpansion spin (resolved Ψ) (rayAxis z) 2
      (C₀.full (M.embed C.primitive + M.embed (G'.primitive fp w))) ∧
    (∀ y, L.parity y = y → SingleParity F₀ false (M.embed y))

theorem cluster_arc_read (T₀ : SpinMultiplet C₀ B₀ R₀)
    (M : PairFields C₀ φ one S D₁) (eq : q.physical = Z₀.fields.susy)
    (h : PointScalar F₀ φ) (k : ScalarIdentity F₀ one) (hn : C₀.normalizedUnit one)
    (spin : SL2 → H ≃ₗᵢ[ℂ] H) (T W J : Type) [AddCommGroup T] [Module ℂ T]
    [AddCommGroup W] [Module ℂ W] (D : SphereModes A)
    (N : Momentum → ArcWilson C₀ M.embed true (first_integral C₀ φ)) (fp : FinitePart)
    (loc : (resolved Ψ).Local g q.positive hookTests)
    (tensor : T₀.tensorFields) (charge : B₀.chargeLaw) (cap : CapLift Z₀.action)
    (invar : ∀ r, T₀.act r φ = φ) {encode : Hook.S → τ} (split : splitTests C₀ encode)
    (fields : GradedLabels T₀ Ψ q encode) (rows : clusterRows fields φ one)
    (p : Probe L₀)
    (a : cluster_arc (Ψ := Ψ) (q := q) T₀ M eq h k hn spin T W J D N fp
      p.spinor (companion p) p.w) :
    reflected_arc (Ψ := Ψ) (q := q) T₀ M eq h k hn spin T W J D N fp
      p.spinor (companion p) p.w := by
  obtain ⟨odd,ev⟩ := cluster_reflected fields eq loc charge cap h k hn invar split tensor rows
    (companion p) p.unit p.spatial
  exact ⟨odd,ev,a⟩

#print axioms XuGap.EnergyUnits.cluster_arc_read

end EnergyUnits
end XuGap

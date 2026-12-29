import D4Bridge.ProjectedSlots
import D4Bridge.ChannelSelection
import D4Bridge.SlotRepair

/-! Scalar covariance checks drawn only from simultaneous orbits of ordered physical collision pairs. -/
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
variable {m d : ℕ} {A : TensorWindow B₀ m}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V}
    {O : WilsonTable (AngularHilbert d) V} {s : V}

abbrev OrbitProbe (P : PointParity R) (K : TensorBasis V) (Y : SpecialTensor R) (s : V)
    (I : Type) :=
  {g // allowedTurn P K g} × UnitSphere₃ × {a : V × V // collisionOrbit P Y s a.1 a.2} × I

def channelRow (O : WilsonTable (AngularHilbert d) V) (P₀ : Separated I V)
    (u : OrbitProbe P B₀ Y s I) (j : Fin O.n) : ℂ :=
  let (g,ω,a,k) := u
  P₀.eval k (g.val.2 (O.op j (sphereInput d ω) a.val.1 a.val.2)) -
    P₀.eval k (O.op j (sphereInput d (sphereTurn g.val.1 ω))
      (g.val.2 a.val.1) (g.val.2 a.val.2))

def channelProbes (P : PointParity R) (K : TensorBasis V) (Y : SpecialTensor R)
    (s : V) (P₀ : Separated I V) (O : WilsonTable (AngularHilbert d) V) :
    Finset (OrbitProbe P K Y s I) :=
  (select_channels (channelRow O P₀)).choose

theorem channel_card (P : PointParity R) (K : TensorBasis V) (Y : SpecialTensor R)
    (s : V) (P₀ : Separated I V) (O : WilsonTable (AngularHilbert d) V) :
    (channelProbes P K Y s P₀ O).card ≤ O.n :=
  (select_channels (channelRow (P := P) (B₀ := K) (Y := Y) (s := s) O P₀)).choose_spec.1

def comparedSeries (P₀ : Separated I V) (O : WilsonTable (AngularHilbert d) V)
    (u : OrbitProbe P B₀ Y s I) (t : ℝ) : ℂ :=
  let (g,ω,a,k) := u
  P₀.eval k (g.val.2 (O.value a.val.1 a.val.2 (sphereInput d ω) t)) -
    P₀.eval k (O.value (g.val.2 a.val.1) (g.val.2 a.val.2)
      (sphereInput d (sphereTurn g.val.1 ω)) t)

theorem compared_mix (u : OrbitProbe P B₀ Y s I) :
    comparedSeries P₀ O u = channelMix O.c (channelRow O P₀ u) := by
  rcases u with ⟨g,ω,a,k⟩
  funext t
  simp only [comparedSeries,WilsonTable.value,map_sum,map_smul,smul_eq_mul,channelMix,
    LinearMap.coe_mk,AddHom.coe_mk,channelRow,mul_sub,Finset.sum_sub_distrib]

def channelTests (P : PointParity R) (K : TensorBasis V) (Y : SpecialTensor R)
    (s : V) (P₀ : Separated I V) (O : WilsonTable (AngularHilbert d) V) : Prop :=
  ∀ u ∈ channelProbes P K Y s P₀ O, exponentialTail (comparedSeries P₀ O u)

theorem channel_all (h : channelTests P B₀ Y s P₀ O)
    (u : OrbitProbe P B₀ Y s I) : exponentialTail (comparedSeries P₀ O u) := by
  rw [compared_mix]
  apply (select_channels _).choose_spec.2 _ _ u
  intro v hv
  rw [← compared_mix]
  exact h v hv

#print axioms XuGap.NativeSchwartz.OrbitProbe
#print axioms XuGap.NativeSchwartz.channelRow
#print axioms XuGap.NativeSchwartz.channelProbes
#print axioms XuGap.NativeSchwartz.channel_card
#print axioms XuGap.NativeSchwartz.comparedSeries
#print axioms XuGap.NativeSchwartz.compared_mix
#print axioms XuGap.NativeSchwartz.channelTests
#print axioms XuGap.NativeSchwartz.channel_all
end XuGap.NativeSchwartz

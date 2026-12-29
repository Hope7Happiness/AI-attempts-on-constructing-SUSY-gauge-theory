import D4Bridge.PanelPart
import D4Bridge.MeanSensors
import D4Bridge.PhysicalIdentity

/-! The detector only sees exact fields inside the finite window. Taking the full charge image before restricting to the window avoids any restriction on the primitive. -/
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
variable {c : FinitePart} {l : V}
variable {m d : ℕ} {A : TensorWindow B₀ m}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V}
    {O : WilsonTable (AngularHilbert d) V} {s : V}

attribute [local instance] mean_finite

def testedSpace (F : PointMultiplet Z.fields.susy V τ) (P₀ : Separated I V)
    (A₀ : SiteData I V) (O : WilsonTable (AngularHilbert d) V) (s l : V) (v : ℂ) :=
  obstructionSpace
    ((meanSpan O s l ⊓ LinearMap.range (F.rightHook.q (spinUnit 1))).map
      (panel P₀ (meanSensors P₀ O s l)))
    (fun t i => siteAverage A₀ s i.1 t - v^2 * P₀.eval i.1 l)

theorem panel_value (e : observedMoments Y s P₀ A₀ O) (c : FinitePart) (l : V) (v : ℂ) :
    panel P₀ (meanSensors P₀ O s l) (O.collision c s - v^2 • l) =
    fun i => c.value (fun t => siteAverage A₀ s i.1 t - v^2 * P₀.eval i.1 l) := by
  funext i
  change P₀.eval i.1 (_ - _) = c.value (siteAverage A₀ s i.1 - fun _ => _)
  rw [map_sub,map_smul,smul_eq_mul,map_sub,site_part e,c.limit tendsto_const_nhds]

theorem tested_iff (e : observedMoments Y s P₀ A₀ O) (c : FinitePart) (l : V) (v : ℂ) :
    siteRelation F P₀ A₀ c s l v ↔ ∀ f ∈ testedSpace F P₀ A₀ O s l v, c.value f = 0 := by
  rw [relation_iff e,panel_mem (P₀ := P₀) (mean_mem O c s l v)]
  change panel P₀ (meanSensors P₀ O s l) _ ∈ _ ↔ _
  rw [panel_value e]
  exact obstruction_iff _ _ _

#print axioms XuGap.NativeSchwartz.testedSpace
#print axioms XuGap.NativeSchwartz.panel_value
#print axioms XuGap.NativeSchwartz.tested_iff
end XuGap.NativeSchwartz

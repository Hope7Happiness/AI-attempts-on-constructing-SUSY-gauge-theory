import D4Bridge.SourceSpin
import D4Bridge.ObservedScalar

/-! The local quadratic identity tested at a prescribed finite part of the physical field product. -/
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

def siteRelation (F : PointMultiplet Z.fields.susy V τ) (P₀ : Separated I V)
    (A₀ : SiteData I V) (c : FinitePart) (s l : V) (v : ℂ) : Prop :=
  ∃ y, ∀ i, c.value (siteAverage A₀ s i) - v^2 * P₀.eval i l =
    P₀.eval i (F.rightHook.q (spinUnit 1) y)

theorem relation_iff (e : observedMoments Y s P₀ A₀ O) (c : FinitePart) (l : V) (v : ℂ) :
    siteRelation F P₀ A₀ c s l v ↔
    O.collision c s - v^2 • l ∈ LinearMap.range (F.rightHook.q (spinUnit 1)) := by
  simp only [siteRelation,site_part e]
  constructor
  · rintro ⟨y,h⟩
    refine ⟨y,P₀.detects ?_⟩
    intro i
    rw [map_sub,map_smul,smul_eq_mul,h]
  · rintro ⟨y,h⟩
    exact ⟨y,fun i => by rw [h,map_sub,map_smul,smul_eq_mul]⟩

def physical_identity (P : PointParity R) (det : slotDetection C)
    (sc : PointScalar F s) (unit : ScalarIdentity F l) (hn : C.normalizedUnit l)
    (ne : C.mean s ≠ 0) (e : observedMoments Y s P₀ A₀ O)
    (h : siteRelation F P₀ A₀ c s l (C.mean s)) : WilsonIdentity R O c s l where
  source := source_reading P Y det sc unit hn
  scalar := fixed_source P Y det sc
  unit := fixed_identity P det unit hn
  Y := ((relation_iff e c l _).mp h).choose
  relation := ((relation_iff e c l _).mp h).choose_spec.symm
  nonzero := pow_ne_zero _ ne

#print axioms XuGap.NativeSchwartz.siteRelation
#print axioms XuGap.NativeSchwartz.relation_iff
#print axioms XuGap.NativeSchwartz.physical_identity
end XuGap.NativeSchwartz

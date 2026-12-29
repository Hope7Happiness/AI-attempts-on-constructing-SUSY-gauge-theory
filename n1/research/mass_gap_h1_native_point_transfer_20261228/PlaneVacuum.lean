import D4Bridge.EquatorGround
import D4Bridge.PairCovariance
import XuGap.WickField

/-! The same physical Lorentz law fixes both the source and the vacuum functional along the complexified plane. The continuation uses only algebraic linear functionals. -/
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
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V} {c : FinitePart} {ξ : ℂ}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} {Y : SpecialTensor R} {d : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
attribute [local instance] mean_finite
variable {O : WilsonTable (AngularHilbert d) V}

variable {P : PointParity R} {K : TensorBasis V} {u : WeylPair} {ω : UnitSphere₃}

theorem mean_action (R : PointLorentz C B) (a : Λ) (v : V) :
    C.mean (R.act a v) = C.mean v := by
  have e := R.field a v Z.fields.vacuum Z.fields.vacuum
  have hx : Z.action.transform a Z.fields.vacuum = Z.fields.vacuum := Subtype.ext (Z.fixed a)
  rw [hx] at e
  exact e.symm

theorem continue_constant {f : ℂ → ℂ} (h : Differentiable ℂ f) {b : ℂ}
    (e : ∀ t : ℝ, f (t*Complex.I) = b) (z : ℂ) : f z = b := by
  have k := entire_real_axis (h.comp (differentiable_id'.mul_const Complex.I))
    (differentiable_const b) e
  have p := congrFun k (z / Complex.I)
  simpa only [Function.comp_apply,div_mul_cancel₀ _ Complex.I_ne_zero] using p

theorem mean_plane (D : TensorLaw P K) (r : RestAxes B u) (a : Λ) (z : ℂ) (v : V) :
    C.mean (r.fieldTurn R K a z v) = C.mean v := by
  refine continue_constant (r.field_entire R K a v C.mean) (fun t => ?_) z
  rw [D.field_end]
  exact mean_action _ _ _

theorem fixed_plane (D : TensorLaw P K) (r : RestAxes B u) (a : Λ) (z : ℂ)
    (h : ∀ g, R.act g s = s) : r.fieldTurn R K a z s = s := by
  apply output_ext
  intro f
  refine continue_constant (r.field_entire R K a s f) (fun t => ?_) z
  rw [D.field_end,h]

#print axioms XuGap.NativeSchwartz.mean_action
#print axioms XuGap.NativeSchwartz.continue_constant
#print axioms XuGap.NativeSchwartz.mean_plane
#print axioms XuGap.NativeSchwartz.fixed_plane
end XuGap.NativeSchwartz

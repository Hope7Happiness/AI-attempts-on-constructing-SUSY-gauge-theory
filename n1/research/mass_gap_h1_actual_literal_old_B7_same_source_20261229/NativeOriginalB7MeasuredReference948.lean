import XuGap.NativeOriginalB7PhysicalFlux948
import XuGap.NativeOriginalB7PhysicalFit948

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate Classical SchwartzMap FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7PhysicalAnnulus947 NativeOriginalB7ShellQuotient947
set_option maxHeartbeats 1500000
set_option synthInstance.maxHeartbeats 250000
variable {V τ H Λ ι I : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R) (A₀ : SiteData I V) (P₀ : Separated I V)
variable (s : ℕ → ℝ) (pos : ∀ n,0<s n)
local instance measuredShapeAdd : AddCommGroup AnnularShape :=
  Submodule.addCommGroup (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance measuredShapeMod : Module ℂ AnnularShape :=
  Submodule.module (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance measuredFamilyAdd : AddCommGroup (PhysicalShapeFamily s) :=
  Submodule.addCommGroup (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
local instance measuredFamilyMod : Module ℂ (PhysicalShapeFamily s) :=
  Submodule.module (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
local notation "T" => physicalFamilyRotationTests s pos

def nativePhysicalPointEval : V →ₗ[ℂ] I → ℂ := LinearMap.pi P₀.eval

theorem nativePhysicalPointEval_injective : Function.Injective (nativePhysicalPointEval P₀) := by
  intro v w h
  exact P₀.detects (fun i => congrFun h i)

omit [MeasurableSpace Λ] in
theorem nativePhysicalQ_comm (b : Bool) (i : Fin 2) (v : V) :
    F.fields.q (shellFieldDeriv F.fields b i v) =
      shellFieldDeriv F.fields b i (F.fields.q v) := by
  cases b
  · exact F.fields.qp i v
  · change F.bar 1 (F.deriv i 1 v)=F.deriv i 1 (F.bar 1 v)
    apply F.detects
    intro f t
    simp only [F.hbar,F.hd,Z.fields.susy.dotted_deriv]

theorem nativePhysicalSign_comm (b : Bool) (i : Fin 2) (v : V) :
    P.sign (shellFieldDeriv F.fields b i v) =
      shellFieldDeriv F.fields b i (P.sign v) := by
  cases b
  · exact P.translate i 0 v
  · exact P.translate i 1 v

omit [MeasurableSpace Λ] in
theorem nativePhysicalIBP_literal
    (d : A₀.positionLaw (fun j=>F.vectorEnd (euclidAxis j)))
    (n : ℕ) (b : Bool) (i : Fin 2) (h : PhysicalShapeFamily s) (v : V) :
    nativePhysicalRead A₀ s n h (shellFieldDeriv F.fields b i v) =
      -nativePhysicalRead A₀ s n (shellTestDeriv T b i h) v := by
  have e := nativePhysicalRead_ibp F A₀ s pos d n b i h v
  cases b <;> exact e

/-- Assemble exactly the old measured reference shell from the
actual finite Laurent physical annulus and original full SiteWard.
The two remaining primary inputs are the actual all-centre
eventual stress Ward and each fixed original Laurent seed fit. -/
def nativePhysicalReferenceShell
    (d : A₀.positionLaw (fun j=>F.vectorEnd (euclidAxis j)))
    (hs : Tendsto s atTop (𝓝 0))
    (W : SiteWard P₀ A₀ (F.bar 1) P.sign)
    (tb : TensorBasis V) (c : ℂ) (hc : c≠0)
    (stress : ∀ O i, ∀ᶠ n in atTop,
      F.fields.flux annularCartan (annularMeasurement A₀ s O) n i =
        P₀.eval i (c • tb.axis diagonalRate O))
    (fit : ∀ k : ℤ, ∀ (h : AnnularShape) (v y : V),
      ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
        ∀ i, Tendsto (fun n => nativePhysicalRead A₀ s n
          (familyCutoffJet (fun n => (s n : ℂ)) k h) v y i - P₀.eval i (Y n)) atTop (𝓝 0)) :=
  nativeOriginalRotationShell F.fields T (nativePhysicalRead A₀ s)
    (nativePhysicalIBP_literal A₀ s pos d) P.sign (tb.axis diagonalRate)
    nativePhysicalQ_comm (nativePhysicalSign_comm P) (nativePhysicalPointEval P₀)
    (nativePhysicalPointEval_injective P₀) W.move c hc
    (fun y i => W.one i y)
    (nativePhysicalRead_ward A₀ s W pos hs)
    (fun O i => (stress O i).mono (fun n hn => (nativePhysicalRead_flux F A₀ s pos n O i).trans hn))
    (nativePhysicalRead_familyFit A₀ s P₀ fit)

#print axioms XuGap.NativeSchwartz.nativePhysicalPointEval_injective
#print axioms XuGap.NativeSchwartz.nativePhysicalQ_comm
#print axioms XuGap.NativeSchwartz.nativePhysicalSign_comm
#print axioms XuGap.NativeSchwartz.nativePhysicalIBP_literal
#print axioms XuGap.NativeSchwartz.nativePhysicalReferenceShell
end XuGap.NativeSchwartz

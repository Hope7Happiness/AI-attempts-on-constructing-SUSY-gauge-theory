import XuGap.NativeOriginalB7MeasuredReference948
import XuGap.NativeOriginalB7ReferencePointContent947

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
local instance pointShapeAdd : AddCommGroup AnnularShape :=
  Submodule.addCommGroup (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance pointShapeMod : Module ℂ AnnularShape :=
  Submodule.module (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance pointFamilyAdd : AddCommGroup (PhysicalShapeFamily s) :=
  Submodule.addCommGroup (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
local instance pointFamilyMod : Module ℂ (PhysicalShapeFamily s) :=
  Submodule.module (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
variable (d : A₀.positionLaw (fun j=>F.vectorEnd (euclidAxis j)))
    (hs : Tendsto s atTop (𝓝 0))
    (W : SiteWard P₀ A₀ (F.bar 1) P.sign)
    (tb : TensorBasis V) (c : ℂ) (hc : c≠0)
    (stress : ∀ O i, ∀ᶠ n in atTop,
      F.fields.flux annularCartan (annularMeasurement A₀ s O) n i =
        P₀.eval i (c • tb.axis diagonalRate O))
    (fit : ∀ k : ℤ, ∀ (h : AnnularShape) (v y : V),
      ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
        ∀ i, Tendsto (fun n => nativePhysicalRead A₀ s n
          (familyCutoffJet (fun n => (s n : ℂ)) k h) v y i - P₀.eval i (Y n)) atTop (𝓝 0))
local notation "Sh" => nativePhysicalReferenceShell P A₀ P₀ s pos d hs W tb c hc stress fit

/-- The grouped WilsonAction point rotation is the exact same
original measured old shell action, not a second independent choice. -/
def nativeMeasuredPointRotation : PointRotation (F.rightHook.q (spinUnit 1)) :=
  nativeOriginalReferencePointRotation Sh

theorem nativeMeasuredPointRotation_act :
    (nativeMeasuredPointRotation P A₀ P₀ s pos d hs W tb c hc stress fit).act =
      tb.axis diagonalRate := rfl

def nativeMeasuredDottedContent (law : TensorLaw P tb) :=
  nativeOriginalReferenceDottedContent Sh law rfl

#print axioms XuGap.NativeSchwartz.nativeMeasuredPointRotation
#print axioms XuGap.NativeSchwartz.nativeMeasuredPointRotation_act
#print axioms XuGap.NativeSchwartz.nativeMeasuredDottedContent
end XuGap.NativeSchwartz

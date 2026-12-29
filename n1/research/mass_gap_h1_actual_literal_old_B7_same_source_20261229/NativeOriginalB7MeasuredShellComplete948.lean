import XuGap.NativeOriginalB7MeasuredStressWard948
import XuGap.NativeOriginalB7MeasuredPoint948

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
local instance shellShapeAdd : AddCommGroup AnnularShape :=
  Submodule.addCommGroup (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance shellShapeMod : Module ℂ AnnularShape :=
  Submodule.module (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance shellFamilyAdd : AddCommGroup (PhysicalShapeFamily s) :=
  Submodule.addCommGroup (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
local instance shellFamilyMod : Module ℂ (PhysicalShapeFamily s) :=
  Submodule.module (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
variable (d : A₀.positionLaw (fun j=>F.vectorEnd (euclidAxis j)))
    (hs : Tendsto s atTop (𝓝 0))
    (W : SiteWard P₀ A₀ (F.bar 1) P.sign)
    (tb : TensorBasis V) (κ : ℝ) (hk : κ≠0)
    (ward : ∀ O i, ∀ᶠ n in atTop,
      nativeMeasuredMomentG (annularMeasurement A₀ s O) (fzStress F κ) n i =
        P₀.eval i (Complex.I • tb.axis diagonalRate O))
    (fit : ∀ k : ℤ, ∀ (h : AnnularShape) (v y : V),
      ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
        ∀ i, Tendsto (fun n => nativePhysicalRead A₀ s n
          (familyCutoffJet (fun n => (s n : ℂ)) k h) v y i - P₀.eval i (Y n)) atTop (𝓝 0))
/-- Literal original shell with actual measured Cartesian FZ rotation,
not an input spin flux; fixed original Laurent seed supplier. -/
def nativeMeasuredShellComplete :=
  nativePhysicalReferenceShell P A₀ P₀ s pos d hs W tb _
    (nativeMeasuredStressWard_nonzero hk)
    (nativeMeasuredStressWard A₀ P₀ s tb hk ward) fit

def nativeMeasuredPointComplete :=
  nativeMeasuredPointRotation P A₀ P₀ s pos d hs W tb _
    (nativeMeasuredStressWard_nonzero hk)
    (nativeMeasuredStressWard A₀ P₀ s tb hk ward) fit

theorem nativeMeasuredPointComplete_act :
    (nativeMeasuredPointComplete P A₀ P₀ s pos d hs W tb κ hk ward fit).act =
      tb.axis diagonalRate := rfl

def nativeMeasuredDottedComplete (law : TensorLaw P tb) :=
  nativeMeasuredDottedContent P A₀ P₀ s pos d hs W tb _
    (nativeMeasuredStressWard_nonzero hk)
    (nativeMeasuredStressWard A₀ P₀ s tb hk ward) fit law

theorem nativeMeasuredShellComplete_rotation :
    (nativeMeasuredShellComplete P A₀ P₀ s pos d hs W tb κ hk ward fit).rotation =
      tb.axis diagonalRate := rfl

theorem nativeMeasuredCartan (i j : Fin 2) :
    (physicalFamilyRotationTests s pos).M i j = if i=j then leftEigen i else 0 := by
  fin_cases i <;> fin_cases j <;>
    simp [physicalFamilyRotationTests,physicalRotationTests,annularCartan,cartanPath,
      spinUnit,Pi.single_apply,leftEigen,entryWeight]

#print axioms XuGap.NativeSchwartz.nativeMeasuredDottedComplete
#print axioms XuGap.NativeSchwartz.nativeMeasuredShellComplete_rotation
#print axioms XuGap.NativeSchwartz.nativeMeasuredCartan
#print axioms XuGap.NativeSchwartz.nativeMeasuredShellComplete
#print axioms XuGap.NativeSchwartz.nativeMeasuredPointComplete_act
end XuGap.NativeSchwartz

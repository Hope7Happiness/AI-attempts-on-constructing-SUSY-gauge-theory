import XuGap.NativeOriginalB7ReferencePacket948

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
local instance packetShapeAdd : AddCommGroup AnnularShape :=
  Submodule.addCommGroup (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance packetShapeMod : Module ℂ AnnularShape :=
  Submodule.module (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance packetFamilyAdd : AddCommGroup (PhysicalShapeFamily s) :=
  Submodule.addCommGroup (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
local instance packetFamilyMod : Module ℂ (PhysicalShapeFamily s) :=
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
/-- Construct the sole measured packet from actual primary Cartesian
rotation and finite seed fit. The packet is not an extra B2 input. -/
def nativeMeasuredReferencePacket (law : TensorLaw P tb) :
    NativeMeasuredReferencePacket (I:=I) P tb (physicalFamilyRotationTests s pos)
      (shellPhi F.fields (physicalFamilyRotationTests s pos)) where
  shell := nativeMeasuredShellComplete P A₀ P₀ s pos d hs W tb κ hk ward fit
  law := law
  cartan := nativeMeasuredCartan s pos
  rotation := rfl

theorem nativeMeasuredReferencePacket_eval (law : TensorLaw P tb) (i : I) (v : V) :
    (nativeMeasuredReferencePacket P A₀ P₀ s pos d hs W tb κ hk ward fit law).shell.eval v i =
      P₀.eval i v := rfl

theorem nativeMeasuredReferencePacket_move (law : TensorLaw P tb) :
    (nativeMeasuredReferencePacket P A₀ P₀ s pos d hs W tb κ hk ward fit law).shell.move =
      W.move := rfl

theorem nativeMeasuredReferencePacket_point (law : TensorLaw P tb) :
    (nativeMeasuredReferencePacket P A₀ P₀ s pos d hs W tb κ hk ward fit law).point =
      nativeMeasuredPointComplete P A₀ P₀ s pos d hs W tb κ hk ward fit := rfl

#print axioms XuGap.NativeSchwartz.nativeMeasuredReferencePacket_eval
#print axioms XuGap.NativeSchwartz.nativeMeasuredReferencePacket_move
#print axioms XuGap.NativeSchwartz.nativeMeasuredReferencePacket_point
#print axioms XuGap.NativeSchwartz.nativeMeasuredReferencePacket
end XuGap.NativeSchwartz

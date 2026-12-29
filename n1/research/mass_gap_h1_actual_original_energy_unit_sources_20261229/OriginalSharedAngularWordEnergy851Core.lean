import XuGap.OriginalSharedAngularWordEnergy851FromTests
import XuGap.OriginalCanonicalEnergyRaw851
import XuGap.NativeOriginalSpectatorSupports947
import XuGap.OriginalAngularCartesian851Core
import XuGap.ActualTaggedOriginalEnergyUnit851

/-! One finite canonical original coordinate array is the source of
both actual exterior angular Ward and all-cut physical radial words.
Exterior support radius and finite-index Ward transfer are constructed,
not independently chosen data. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
open NativeOriginalSpectatorWord947 NativeOriginalSpectatorRead947 NativeOriginalFreeSpectator947
attribute [local instance] sphere_compact angularHilbert_finite angularProbability_prob
set_option maxHeartbeats 1200000

section General
variable {V τ H Λ ι T : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (Y : SpecialTensor R) (P : PointParity R)
    {s l : V} (src : ScalarSource C s l) (cap : CapLift Z.action)

variable (support:T→Set Momentum)
local notation "adm" => NativeOriginalSpectatorSupports947.admitted support
local notation "rad" => NativeOriginalSpectatorSupports947.radius support
local notation "Word₀" => ActualWord adm P
local notation "radius₀" => wordRadius adm rad
def originalShared_angularWordEnergy
    (one : Word₀ → V →ₗ[ℂ] ℂ)
    (two : Word₀ → SitePair → PairValue V)
    (detects : ∀ v w : V, (∀ g : Word₀, one g v = one g w) → v = w)
    (smooth : ∀ (g : Word₀) (x : SitePair), separatedAt (radius₀ g) x →
      ∀ v w : V, DifferentiableAt ℝ (fun y => two g y v w) x)
    (hOne : ∀ b j (g:Word₀) v,
      one g (originalCharge (F:=F) b j v) =
      ∑ i : Fin g.length,
        (-(-1:ℂ)^(parityCount adm g+prefixCount adm g i)) *
          one (variationWord adm (originalCharge (F:=F) b j)
            (originalCharge_odd P b j) g i) v)
    (hTwo : ∀ b j (g:Word₀) x,
      separatedAt (radius₀ g) x → ∀ v w,
      (∑ i : Fin g.length,
        (-(-1:ℂ)^(parityCount adm g+prefixCount adm g i)) *
          two (variationWord adm (originalCharge (F:=F) b j)
            (originalCharge_odd P b j) g i) x v w) =
        two g x (originalCharge (F:=F) b j v) w+
          two g x (P.sign v) (originalCharge (F:=F) b j w))
    (hPos : ∀ (g:Word₀) x, separatedAt (radius₀ g) x → ∀ v w j,
      fderiv ℝ (fun y=>two g y v w) x (euclidAxis j,0) =
        wickPhase j * two g x (F.vectorEnd (euclidAxis j) v) w ∧
      fderiv ℝ (fun y=>two g y v w) x (0,euclidAxis j) =
        wickPhase j * two g x v (F.vectorEnd (euclidAxis j) w))
    :=
  @originalShared_angularWordEnergyFromTests V τ H Λ ι Word₀ _ _ _ _ _ _ _ J Z F
    C _ B R Y P s l src cap radius₀ (fun g : Word₀ => NativeOriginalSpectatorSupports947.radius_pos support g.safe) one two detects smooth
      (nativeOriginalWordSeparatedTests adm P rad
        (fun _ _ h=>NativeOriginalSpectatorSupports947.radius_pos support h)
        one two detects smooth hOne hTwo hPos)
end General
#print axioms XuGap.originalShared_angularWordEnergy
end XuGap

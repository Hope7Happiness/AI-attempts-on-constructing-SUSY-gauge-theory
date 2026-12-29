import XuGap.ActualOriginalReflectedWard851

/-! The actual original Euclidean common ordered reading has its
primary homogeneous zero Ward and +i time derivative. This theorem
constructs the full formal separated tests, including all signed
moves, in the corresponding reflected Wick coordinates. -/
noncomputable section
open Set Filter Topology
open scoped Classical ComplexConjugate InnerProductSpace
namespace XuGap
open NativeOriginalSpectatorWord947 NativeOriginalSpectatorRead947 NativeOriginalSpectatorSupports947
open NativeOriginalFreeSpectator947

variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    {C:MultipletChart Z F}
    [MeasurableSpace Λ] {B:SpinKinematics Z.action} {R:PointLorentz C B}
    (P:PointParity R)
local notation "ad" => admitted actualProfileSupport
local notation "GW" => ActualWord ad P
local notation "ρ" => wordRadius ad (NativeOriginalSpectatorSupports947.radius actualProfileSupport)
local notation "Q" => originalCharge (F:=F)

def actualOriginalPrimarySeparatedTests
    (one:GW→V→ₗ[ℂ]ℂ) (two:GW→SitePair→PairValue V)
    (detects:∀ v w,(∀ g,one g v=one g w)→v=w)
    (smooth:∀ g x,primaryOriginalSeparated g x→∀ a b,
      DifferentiableAt ℝ (fun y=>two g y a b) x)
    (wardOne:∀ b j g (p:Bool) v,P.sign v=(if p then -v else v)→
      originalOneWardResidual P.sign ad (Q b j) (originalCharge_odd P b j) one g v=0)
    (wardTwo:∀ b j g x,primaryOriginalSeparated g x→∀ (p t:Bool) v w,
      P.sign v=(if p then -v else v)→P.sign w=(if t then -w else w)→
      originalTwoWardResidual P.sign ad (Q b j) (originalCharge_odd P b j) two g x v w=0)
    (position:∀ g x,primaryOriginalSeparated g x→∀ a b j,
      fderiv ℝ (fun y=>two g y a b) x (euclidAxis j,0)=
        (if j=0 then Complex.I else 1)*two g x (F.vectorEnd (euclidAxis j) a) b ∧
      fderiv ℝ (fun y=>two g y a b) x (0,euclidAxis j)=
        (if j=0 then Complex.I else 1)*two g x a (F.vectorEnd (euclidAxis j) b)) :=
  nativeOriginalWordSeparatedTests ad P (NativeOriginalSpectatorSupports947.radius actualProfileSupport)
    (fun _ _ h=>NativeOriginalSpectatorSupports947.radius_pos actualProfileSupport h)
    (actualOriginalReflectedOne one) (actualOriginalReflectedTwo two)
    (actualOriginalReflectedOne_detects one detects)
    (actualOriginalReflectedTwo_smooth two smooth)
    (fun b j=>actualOriginalReflectedWard_one P.invol (Q b j)
      (originalCharge_odd P b j) one (wardOne b j))
    (fun b j=>actualOriginalReflectedWard_two P.invol (Q b j)
      (originalCharge_odd P b j) two (wardTwo b j))
    (actualOriginalReflectedTwo_position two (fun j=>F.vectorEnd (euclidAxis j)) smooth position)

#print axioms XuGap.actualOriginalPrimarySeparatedTests
end XuGap

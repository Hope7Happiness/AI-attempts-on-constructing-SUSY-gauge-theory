import D4Bridge.ScalarMotion
import D4Bridge.MeasuredQuartic
import XuGap.ScalarFrame

/-! Recover the scalar and the normalized unit in the same measured action, including the invariant point forms. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}

variable [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    {P : PointParity R} {Y : SpecialTensor R} {s l : V}

def slotMultiplet (P : PointParity R) (Y : SpecialTensor R) (det : slotDetection C) :
    SpinMultiplet C B Y.table where
  act := R.act
  point := R.field
  axial g x := R.axial g x.1 x.2
  left := R.left
  right := R.right
  base := (quartic_chart Y).1
  quartic g u := unique_image (labels_parity P.label) det (R.field g _) ((quartic_chart Y).2 g u)
  current_even i j := ⟨fun t => by simp [F.hJ],fun f hf => labels_parity P.label false f hf _⟩
  tensor_even := Y.even

theorem fixed_source (P : PointParity R) (Y : SpecialTensor R) (det : slotDetection C)
    (sc : PointScalar F s) (g : Λ) : R.act g s = s :=
  scalar_fixed (slotMultiplet P Y det) sc (labels_parity P.label) det g

theorem fixed_identity (P : PointParity R) (det : slotDetection C)
    (unit : ScalarIdentity F l) (hn : C.normalizedUnit l) (g : Λ) : R.act g l = l := by
  apply unique_image (labels_parity P.label) det (R.field g l)
  intro x y
  rw [C.unit_entry unit hn,C.unit_entry unit hn]
  exact (Z.action.motion g).W.inner_map_map _ _ |>.symm

theorem source_reading (P : PointParity R) (Y : SpecialTensor R) (det : slotDetection C)
    (sc : PointScalar F s) (unit : ScalarIdentity F l) (hn : C.normalizedUnit l) :
    ScalarSource C s l := by
  refine ⟨⟨sc.even,fun f hf => labels_parity P.label false f hf _⟩,C.unit_parity unit hn,
    sc.scalar,unit.trivial,C.unit_entry unit hn,?_⟩
  intro g
  have e := R.field g s
  rwa [fixed_source P Y det sc] at e

#print axioms XuGap.NativeSchwartz.slotMultiplet
#print axioms XuGap.NativeSchwartz.fixed_source
#print axioms XuGap.NativeSchwartz.fixed_identity
#print axioms XuGap.NativeSchwartz.source_reading
end XuGap.NativeSchwartz

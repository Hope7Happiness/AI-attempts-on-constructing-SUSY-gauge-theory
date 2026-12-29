import D4Bridge.ThermalIdentification
import XuGap.WardWords

/-! Only individual cyclic vacuum words are needed to identify a separated pair. All smears and both energy cuts belong to the original sector. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F}
    {s a : V} {p q : Bool} {x y : Spatial}
def exteriorWords (Z : ContinuumSector J Λ ι) : Set H :=
  Set.range fun l => (Z.fields.word l : H)

def exteriorSpan (Z : ContinuumSector J Λ ι) : Set H :=
  (Submodule.span ℂ (exteriorWords Z) : Set H)

theorem exterior_dense (Z : ContinuumSector J Λ ι) : Dense (exteriorSpan Z) :=
  Z.fields.word_dense Z.cyclic

def wordCalibration (C : MultipletChart Z F) (x y : Spatial) (p q : Bool) (s a : V)
    (D : H →L[ℂ] H) : Prop :=
  ∀ u ∈ exteriorWords Z, ∀ v ∈ exteriorWords Z,
    Tendsto (coreObservation C x y p q s a (J.buffered u) (J.buffered v)) atTop (𝓝 ⟪u,D v⟫_ℂ)

theorem pair_consistent (C : MultipletChart Z F) (hs : SingleParity F p s)
    (ha : SingleParity F q a) (h : x ≠ y) :
    CoherentSlice J physicalUnit
      (J.atPair physicalUnit x y (C.scaledPoint physicalUnit s) (C.scaledPoint physicalUnit a)) := by
  have hx : 0 < ‖y-x‖ := norm_pos_iff.mpr (sub_ne_zero.mpr h.symm)
  have hr : 0 < ‖y-x‖/16 := by positivity
  have he : C.scaledPoint physicalUnit s = Z.pointSlice (C.label p s) physicalUnit :=
    funext fun _ => C.single hs _
  have hf : C.scaledPoint physicalUnit a = Z.pointSlice (C.label q a) physicalUnit :=
    funext fun _ => C.single ha _
  rw [he,hf]
  let r := ‖y-x‖/16
  let w : ContDiffBump (0:ℝ) := ⟨r/2,r,by unfold r; positivity,by unfold r; linarith⟩
  have hm : 6*(r+w.rOut) < ‖y-x‖ := by change 6*(r+r) < _; unfold r; linarith
  let u := Z.pointApprox (C.label p s) physicalUnit hr
  let v := Z.pointApprox (C.label q a) physicalUnit hr
  intro _ _ hc hd
  exact coherent_of_limit
    (fun j => ((u.A j).placed physicalUnit x).product ((v.A j).placed physicalUnit y))
    (u.pair_limit v hm) hc hd

theorem from_words (hs : SingleParity F p s) (ha : SingleParity F q a)
    (h : x ≠ y) {D : H →L[ℂ] H} (w : wordCalibration C x y p q s a D) (e : ℝ) (he : 0 < e) :
    J.atPair physicalUnit x y (C.scaledPoint physicalUnit s) (C.scaledPoint physicalUnit a) e =
      heatSandwich (J.read (undoBuffer e)) D :=
  heat_identify (pair_consistent C hs ha h) (heat_observation C hs ha h)
    (S := exteriorWords Z) (T := exteriorWords Z) (exterior_dense Z) (exterior_dense Z) w e he

#print axioms XuGap.NativeSchwartz.exteriorWords
#print axioms XuGap.NativeSchwartz.exteriorSpan
#print axioms XuGap.NativeSchwartz.exterior_dense
#print axioms XuGap.NativeSchwartz.wordCalibration
#print axioms XuGap.NativeSchwartz.pair_consistent
#print axioms XuGap.NativeSchwartz.from_words
end XuGap.NativeSchwartz

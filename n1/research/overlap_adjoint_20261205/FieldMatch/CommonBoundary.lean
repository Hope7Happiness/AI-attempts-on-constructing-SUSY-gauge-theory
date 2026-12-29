import CommonDirections

/-!
# Spatial boundary of two uncentered fields on the original sector
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

open Compose UniformGradient
open Continuum (PointFamily Motion Generators Sector Charges hookTests)

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {L ι : Type} [Group L] [TopologicalSpace L] {J : JointSpectrum H}
    {Z₀ : ContinuumSector J L ι} {F : PointMultiplet Z₀.fields.susy V τ}
    {C : MultipletChart Z₀ F} {Ω : H} {one : V}
    {p : Bool} {X Y : ℝ → ℝ → Op H} {a : ℝ}

open Continuum (Point Ops)
variable {s : Sector J.resolution.smooth} {m : Motion s} {g : Generators m}
    {Λ : Type*} {P : PointFamily m Λ} {q : Charges g P.grade}
    {w : Momentum} {z : Z} {v : ℂ} {ℓ : Fin 4 → Λ}
    {x : ℕ → ℝ → physicalSite q z w}

variable {φ : V} {z₀ : Z}
    [MeasurableSpace L] {B₀ : SpinKinematics Z₀.action}
    {R₀ : SpinSlots 1 5 →ₗ[ℂ] V} {encode : Hook.S → τ}
    {M₀ : SpinMultiplet C B₀ R₀}

theorem common_block (D : GradedLabels M₀ P q encode) (same : q.physical = Z₀.fields.susy)
    (tst : splitTests C encode) {v : V} (hv : SingleParity F p v)
    (e : ℝ) (he : 0 < e) :
    ((resolved P).point (D.label p v)).block e + (0:ℂ) • s.P e = C.full v e := by
  rw [zero_smul,add_zero]
  apply band_match (P := resolved P) q same _ hv he
  apply compact_of_real (P := resolved P) q tst
  intro f
  rw [resolved_read P q]
  exact D.smear p v f

theorem common_boundary (D : GradedLabels M₀ P q encode) (same : q.physical = Z₀.fields.susy)
    (loc : (resolved P).Local g q.positive hookTests) (tst : splitTests C encode)
    {u v : V} {p' : Bool} (hu : SingleParity F p u) (hv : SingleParity F p' v)
    (hw : ‖w‖ = 1) (h₀ : w 0 = 0) (t K : ℝ) (hk : 0 < K) :
    Tendsto (fun a => sep_order C (ordered_coordinates t (wilsonPath w a)) K u v)
      (𝓝[>] (0:ℝ)) (𝓝 (clusterOrdered D p p' u v w t K)) := by
  have h := radial_ray (P₀ := resolved P) (a := D.label p u) (b := D.label p' v)
    q same hk loc (Or.inr ⟨rfl,rfl⟩)
    (common_block D same tst hu) (common_block D same tst hv)
    hw h₀ t (wilson_path w) (wilson_positive h₀)
  dsimp only at h
  rw [edgePlace_equator h₀,← map_neg] at h
  simpa only [edgeSpatial,edgeSite,zero_smul,add_zero,clusterOrdered,orderedWord,
    sitePosition,Bool.false_eq_true,if_false,if_true] using h

omit [MeasurableSpace L] in
theorem common_field (F : PointMultiplet Z₀.fields.susy V τ)
    (R : SpinSlots 1 5 →ₗ[ℂ] V) (φ one : V) (z : Z) (w : Momentum) (i : Fin 4) :
    clusterLabel F R φ one 0 z w i = radialField F R φ z w i := by
  simp only [clusterLabel,zero_smul,sub_zero,radialField]

theorem common_parity (D : GradedLabels M₀ P q encode)
    (law : B₀.chargeLaw) (cap : CapLift Z₀.action)
    (scalar : PointScalar F φ) (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (invar : ∀ r, M₀.act r φ = φ) (z : Z) (w : Momentum) (i : Fin 4) :
    SingleParity F (clusterGrade i) (radialField F R₀ φ z w i) := by
  have h := strict_line M₀ law cap scalar k hn (D.scalar_even invar) rfl z w
  fin_cases i
  · exact (D.scalar_even invar).1
  · exact h.current.parity.1
  · exact h.velocity.parity.1
  exact h.primitive.parity.1

#print axioms XuGap.EnergyUnits.common_block
#print axioms XuGap.EnergyUnits.common_boundary
#print axioms XuGap.EnergyUnits.common_field
#print axioms XuGap.EnergyUnits.common_parity

end EnergyUnits
end XuGap

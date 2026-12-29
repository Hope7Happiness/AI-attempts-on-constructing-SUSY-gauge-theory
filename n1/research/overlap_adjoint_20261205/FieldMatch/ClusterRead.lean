import ClusterPrimitive
import LocalBounds.LineImage

/-!
# Finite combinations of resolved fields on the actual time line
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

open Continuum (Chart)

variable {I : Type} [Fintype I] {u : V} {f : I → V} {c : I → ℂ}

theorem cluster_regular (D : GradedLabels M₀ P q encode) (tst : splitTests C encode)
    (hu : SingleParity F p u) (hf : ∀ i, SingleParity F p (f i))
    (e : ∑ i, c i • f i = u) (x y : J.resolution.smooth) :
    ((resolved P).point (D.label p u)).regular.form x y =
      ∑ i, c i * ((resolved P).point (D.label p (f i))).regular.form x y := by
  have out (v : V) (hv : SingleParity F p v) :
      ((resolved P).point (D.label p v)).regular.form x y = C.formAt x y v :=
    (regular_twice (P.point (D.label p v)) x y).trans (D.output tst hv x y)
  rw [out u hu,← e,map_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [map_smul,smul_eq_mul,out _ (hf i)]

theorem cluster_read (D : GradedLabels M₀ P q encode) (tst : splitTests C encode)
    (hu : SingleParity F p u) (hf : ∀ i, SingleParity F p (f i))
    (e : ∑ i, c i • f i = u) (j : ℕ) (x : Spacetime) :
    siteRead g q.positive ((resolved P).point (D.label p u)) j x =
      ∑ i, c i • siteRead g q.positive ((resolved P).point (D.label p (f i))) j x := by
  apply Subtype.ext
  apply LinearMap.ext
  intro y
  apply ext_inner_left ℂ
  intro z
  let A := fun i => (resolved P).point (D.label p (f i))
  let U := (resolved P).point (D.label p u)
  change ⟪z,(siteRead g q.positive U j x).act y⟫_ℂ =
    ⟪z,(∑ i, c i • siteRead g q.positive (A i) j x).act y⟫_ℂ
  rw [sum_ops_pairing]
  let a (i : I) (t : ℝ) := siteTest j t * (A i).regular.form
    (m.move ((Chart.line x).eval t) z) (m.move ((Chart.line x).eval t) y)
  have hi (i : I) : Integrable (a i) :=
    (Chart.line x).weak_integrable m (A i) (siteTest j) _ _
  change ⟪z,(Chart.line x).smear g q.positive U (siteTest j) y⟫_ℂ =
    ∑ i, c i * ⟪z,(Chart.line x).smear g q.positive (A i) (siteTest j) y⟫_ℂ
  simp_rw [Chart.weak]
  change _ = ∑ i, c i * ∫ t, a i t
  simp_rw [← integral_const_mul]
  rw [← integral_finset_sum _ (fun i _ => (hi i).const_mul (c i))]
  apply integral_congr_ae
  filter_upwards with t
  unfold U
  rw [cluster_regular D tst hu hf e,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  exact mul_left_comm _ _ _

#print axioms XuGap.EnergyUnits.cluster_regular
#print axioms XuGap.EnergyUnits.cluster_read

end EnergyUnits
end XuGap

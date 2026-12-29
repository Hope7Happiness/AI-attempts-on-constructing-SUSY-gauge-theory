import CommonWilson
import CommonRegular

/-!
# Two combined tests at each common spin and direction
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

abbrev commonIndex (d : CommonPairs) := Bool × Fin d.count

def commonReading (d : CommonPairs) (D : GradedLabels M₀ P q encode) (φ : V)
    (i : commonIndex d) (z : clusterSphere × ℝ) :=
  commonDifference D φ i.1 (d.test i.2) z.1.val z.2

def commonRows (d : CommonPairs) (D : GradedLabels M₀ P q encode) (φ : V) : Prop :=
  ∀ i : commonIndex d, clusterDiscrete C s.Ω i.1 (commonReading d D φ i)

theorem common_all (d : CommonPairs) (D : GradedLabels M₀ P q encode)
    (same : q.physical = Z₀.fields.susy) (loc : (resolved P).Local g q.positive hookTests)
    (tst : splitTests C encode)
    (par : ∀ i u, SingleParity F (clusterGrade i) (commonLabel F R₀ φ i u))
    (rows : commonRows d D φ) (p : Bool) (u : clusterParameter)
    (hw : ‖w‖ = 1) (h₀ : w 0 = 0) :
    clusterSpan C s.Ω p (fun t K => halfDistance (-t) • commonDifference D φ p u w t K) := by
  have hg := (heat_shared P q same).2.1
  have h (a : Fin d.count) :
      clusterSpan C s.Ω p (fun t K => halfDistance (-t) •
        commonDifference D φ p (d.test a) w t K) :=
    (common_regular_difference D same loc φ p (d.test a)).apply hg
      (rows (p,a)) ⟨w,h₀,hw⟩
  refine cluster_convert (cluster_sum Finset.univ (d.weights u) h) ?_
  intro t K hk
  rw [common_difference d D loc tst par p u hw h₀ t K hk,Finset.smul_sum]
  exact Finset.sum_congr rfl fun _ _ => smul_comm _ _ _

theorem common_reflected (d : CommonPairs) (D : GradedLabels M₀ P q encode)
    (same : q.physical = Z₀.fields.susy) (loc : (resolved P).Local g q.positive hookTests)
    (law : B₀.chargeLaw) (cap : CapLift Z₀.action)
    (scalar : PointScalar F φ) (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (invar : ∀ r, M₀.act r φ = φ) (tst : splitTests C encode)
    (rows : commonRows d D φ)
    (hz : det z₀ (perp z₀) = 1) (hw : ‖w‖ = 1) (h₀ : w 0 = 0) :
    reflectedRays C s.Ω φ w ∧ reflectedExpansion C s.Ω false (wilsonM C R₀ φ z₀ w) := by
  have par (i : Fin 4) (u : clusterParameter) :
      SingleParity F (clusterGrade i) (commonLabel F R₀ φ i u) :=
    common_parity D law cap scalar k hn invar _ _ i
  have h (p : Bool) (z : Z) (hz : det z (perp z) = 1) :=
    common_all d D same loc tst par rows p ⟨⟨z,hz⟩,w,h₀,hw⟩ hw h₀
  have odd (z : Z) (h' : det z (perp z) = 1) :
      reflectedExpansion C s.Ω true (wilsonN C φ z w) :=
    cluster_basis (cluster_convert (h true z h') fun t K hk =>
      (common_wilson D same loc tst par h' hw h₀ t K hk).1)
  exact ⟨⟨odd (1,0) (by simp [det,perp]),odd (0,1) (by simp [det,perp])⟩,
    cluster_basis (cluster_convert (h false z₀ hz) fun t K hk =>
      (common_wilson D same loc tst par hz hw h₀ t K hk).2)⟩

#print axioms XuGap.EnergyUnits.common_all
#print axioms XuGap.EnergyUnits.common_reflected

end EnergyUnits
end XuGap

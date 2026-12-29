import ClusterRoster

/-!
# The six ordered tests for all normalized spinors and directions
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

theorem cluster_tests (D : GradedLabels M₀ P q encode) (same : q.physical = Z₀.fields.susy)
    (loc : (resolved P).Local g q.positive hookTests)
    (law : B₀.chargeLaw) (cap : CapLift Z₀.action)
    (scalar : PointScalar F φ) (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (invar : ∀ r, M₀.act r φ = φ) (tst : splitTests C encode)
    (rows : clusterRows D φ one)
    (hz : det z₀ (perp z₀) = 1) (hw : ‖w‖ = 1) (h₀ : w 0 = 0)
    (l : Fin 8) (hl : clusterRequired l) : clusterTests D φ one z₀ w l := by
  let v := C.point φ Z₀.fields.vacuum Z₀.fields.vacuum
  let u : clusterParameter := ⟨⟨z₀,hz⟩,w,h₀,hw⟩
  let i := siteTag l false
  let j := siteTag l true
  let L := clusterColumn F R₀ φ one v
  have parity (i : Fin 4) (x : clusterParameter) : SingleParity F (clusterGrade i) (L i x) :=
    cluster_label_parity D law cap scalar k hn invar rfl x.1.val x.2.val i
  obtain ⟨n,f,span,tests⟩ := rows
  obtain ⟨c,e⟩ := span i u
  obtain ⟨c',e'⟩ := span j u
  have pair : clusterPair (resolved P) q (D.probes φ one v z₀ w) w l =
      clusterOrdered D (clusterGrade i) (clusterGrade j) (L i u) (L j u) w :=
    cluster_as_pair D _ _ _ _ l (cluster_label D i) (cluster_label D j)
  change clusterSpan C s.Ω (wilsonParity l)
    (fun t K => halfDistance (-t) • clusterPair (resolved P) q (D.probes φ one v z₀ w) w l t K)
  rw [pair]
  refine cluster_paired (f := fun r => L i (f i r)) (f' := fun r => L j (f j r))
    (c := c) (c' := c') D same loc tst h₀ hw (parity i u) (fun _ => parity _ _)
    (parity j u) (fun _ => parity _ _) e e' ?_
  exact fun r t => tests ⟨⟨l,hl⟩,r,t⟩

theorem cluster_reflected (D : GradedLabels M₀ P q encode) (same : q.physical = Z₀.fields.susy)
    (loc : (resolved P).Local g q.positive hookTests)
    (law : B₀.chargeLaw) (cap : CapLift Z₀.action)
    (scalar : PointScalar F φ) (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (invar : ∀ r, M₀.act r φ = φ) (tst : splitTests C encode)
    (tens : M₀.tensorFields) (rows : clusterRows D φ one)
    (hz : det z₀ (perp z₀) = 1) (hw : ‖w‖ = 1) (h₀ : w 0 = 0) :
    reflectedRays C s.Ω φ w ∧ reflectedExpansion C s.Ω false (wilsonM C R₀ φ z₀ w) := by
  have h (z : Z) (h : det z (perp z) = 1) :=
    cluster_tests D same loc law cap scalar k hn invar tst rows h hw h₀
  have orders (z : Z) (h : det z (perp z) = 1) :=
    cluster_orders D same loc tens law cap scalar k hn invar tst h hw h₀
  have odd (z : Z) (hz : det z (perp z) = 1) :
      reflectedExpansion C s.Ω true (wilsonN C φ z w) :=
    (orders z hz).1 ⟨h z hz 6 (by unfold clusterRequired; decide),
      h z hz 7 (by unfold clusterRequired; decide)⟩
  refine ⟨⟨odd (1,0) (by simp [det,perp]),odd (0,1) (by simp [det,perp])⟩,
    (orders z₀ hz).2 ⟨h z₀ hz 0 ?_,h z₀ hz 1 ?_,h z₀ hz 2 ?_,h z₀ hz 3 ?_⟩⟩ <;>
    unfold clusterRequired <;> decide

#print axioms XuGap.EnergyUnits.cluster_tests
#print axioms XuGap.EnergyUnits.cluster_reflected

end EnergyUnits
end XuGap

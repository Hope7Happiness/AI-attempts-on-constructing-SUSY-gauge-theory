import ClusterPair

/-!
# Keep the two opposite orders and the graded sign for the fermion pair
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

def clusterTests (D : GradedLabels M₀ P q encode) (φ one : V)
    (z : Z) (w : Momentum) (i : Fin 8) : Prop :=
  let v := C.point φ Z₀.fields.vacuum Z₀.fields.vacuum
  clusterSpan C s.Ω (wilsonParity i)
    (fun t K => halfDistance (-t) • clusterPair (resolved P) q (D.probes φ one v z w) w i t K)

def clusterOdd (D : GradedLabels M₀ P q encode) (φ one : V) (z : Z) (w : Momentum) : Prop :=
  clusterTests D φ one z w 6 ∧ clusterTests D φ one z w 7

def clusterEven (D : GradedLabels M₀ P q encode) (φ one : V) (z : Z) (w : Momentum) : Prop :=
  clusterTests D φ one z w 0 ∧ clusterTests D φ one z w 1 ∧
    clusterTests D φ one z w 2 ∧ clusterTests D φ one z w 3

theorem cluster_orders (D : GradedLabels M₀ P q encode) (same : q.physical = Z₀.fields.susy)
    (loc : (resolved P).Local g q.positive hookTests)
    (tens : M₀.tensorFields) (law : B₀.chargeLaw) (cap : CapLift Z₀.action)
    (scalar : PointScalar F φ) (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (invar : ∀ r, M₀.act r φ = φ) (tst : splitTests C encode)
    (hz : det z₀ (perp z₀) = 1) (hw : ‖w‖ = 1) (h₀ : w 0 = 0) :
    (clusterOdd D φ one z₀ w → reflectedExpansion C s.Ω true (wilsonN C φ z₀ w)) ∧
    (clusterEven D φ one z₀ w → reflectedExpansion C s.Ω false (wilsonM C R₀ φ z₀ w)) := by
  let v := C.point φ Z₀.fields.vacuum Z₀.fields.vacuum
  have test := D.probe_fields same tst tens scalar hn v hz w
  let x := compactSite (q := q) (F := resolved P) (same_rotations same (rotations M₀ tens)) test
  have hx : siteComponents (resolved P) (D.probes φ one v z₀ w) v x :=
    compact_components (F := resolved P) (q := q) (same_rotations same (rotations M₀ tens)) test
  obtain ⟨cut,_,_⟩ := heat_shared P q same
  obtain ⟨hs,ha,he,hb⟩ := D.probe_parity φ one v z₀ w
  have h (i : Fin 8) (hi : clusterTests D φ one z₀ w i) :=
    cluster_slot_span (C := C) (fun d hd => cut d hd.le) loc h₀ hw hx hs ha he hb i hi
  have lim (t K : ℝ) (hk : 0 < K) := radial_products (P₀ := P) q same loc M₀ tens law cap
    scalar k hn invar tst D rfl hz hx hw h₀ K hk t (wilson_path w) (wilson_positive h₀)
  constructor
  · rintro ⟨h₆,h₇⟩
    refine cluster_basis (cluster_convert (cluster_sub (h 6 h₆) (h 7 h₇)) ?_)
    intro t K hk
    rw [wilsonN,(lim t K hk).1.limUnder_eq,inwardN,smul_sub]
  rintro ⟨h₀',h₁,h₂,h₃⟩
  refine cluster_basis (cluster_convert
    (cluster_add (cluster_sub (h 0 h₀') (h 1 h₁)) (cluster_add (h 2 h₂) (h 3 h₃))) ?_)
  intro t K hk
  rw [wilsonM,(lim t K hk).2.limUnder_eq,inwardM,smul_add,smul_sub,smul_add]

#print axioms XuGap.EnergyUnits.cluster_orders

end EnergyUnits
end XuGap

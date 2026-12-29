import ClusterSpin
import ClusterOrders

/-!
# The even primitive and the other three probe columns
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

variable {I : Type}

omit [MeasurableSpace L] in
theorem cluster_curl (F : PointMultiplet Z₀.fields.susy V τ)
    (y z : I → WeylPair) {u : I → V} (hu : clusterFinite u)
    (i k : Fin 2) (t : WeylPair) :
    clusterFinite (fun j => F.curlPart (y j) (z j) (u j) i k t) := by
  have e : clusterFinite (fun j : I => if i = k then (0:V) else
      if i = 1 then u j else -u j) := by
    split_ifs
    · exact clusterFinite.fixed _
    · exact hu
    simpa only [neg_one_smul] using hu.mult (fun _ => -1)
  exact (e.mult (fun j => t 0*z j 1-t 1*z j 0)).plus
    ((cluster_mixed F y i k).mult (fun j => y j 0*t 1-y j 1*t 0))

omit [MeasurableSpace L] in
theorem cluster_primitive (F : PointMultiplet Z₀.fields.susy V τ)
    (R : SpinSlots 1 5 →ₗ[ℂ] V) (u z : I → WeylPair) (w : I → Momentum) :
    clusterFinite (fun j => F.movingPrimitive (w j) (u j) (z j) (R (dottedQuartic (u j)))) := by
  unfold PointMultiplet.movingPrimitive
  apply clusterFinite.spin
  intro k
  apply clusterFinite.direction
  intro i
  exact cluster_curl F (fun j => conj (u j)) z
    (clusterFinite.range R (fun j => dottedQuartic (u j))) i.1 k (spinUnit i.2)

def clusterLabel (F : PointMultiplet Z₀.fields.susy V τ) (R : SpinSlots 1 5 →ₗ[ℂ] V)
    (φ one : V) (v : ℂ) (z : Z) (w : Momentum) : Fin 4 → V :=
  ![φ-v • one, F.rayCurrent (components (bar z)), F.oneForm w (components z),
    F.movingPrimitive w (components (bar z)) (components (perp z))
      (R (dottedQuartic (components (bar z))))]

def clusterGrade : Fin 4 → Bool := ![false,true,true,false]

theorem cluster_label (D : GradedLabels M₀ P q encode) (i : Fin 4) :
    D.probes φ one v z₀ w i =
      D.label (clusterGrade i) (clusterLabel F R₀ φ one v z₀ w i) := by
  fin_cases i <;> rfl

omit [MeasurableSpace L] in
theorem cluster_label_finite (F : PointMultiplet Z₀.fields.susy V τ)
    (R : SpinSlots 1 5 →ₗ[ℂ] V) (φ one : V) (v : ℂ) (z : I → Z) (w : I → Momentum)
    (i : Fin 4) : clusterFinite (fun j => clusterLabel F R φ one v (z j) (w j) i) := by
  fin_cases i
  · exact clusterFinite.fixed _
  · exact cluster_current F (fun j => components (bar (z j)))
  · exact cluster_oneform F w (fun j => components (z j))
  exact cluster_primitive F R (fun j => components (bar (z j)))
    (fun j => components (perp (z j))) w

theorem cluster_label_parity (D : GradedLabels M₀ P q encode)
    (law : B₀.chargeLaw) (cap : CapLift Z₀.action)
    (scalar : PointScalar F φ) (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (invar : ∀ r, M₀.act r φ = φ)
    (hv : C.point φ Z₀.fields.vacuum Z₀.fields.vacuum = v) (z : Z) (w : Momentum) (i : Fin 4) :
    SingleParity F (clusterGrade i) (clusterLabel F R₀ φ one v z w i) := by
  have hd := strict_line M₀ law cap scalar k hn (D.scalar_even invar) hv z w
  fin_cases i
  · exact hd.scalar.parity.1
  · exact hd.current.parity.1
  · exact hd.velocity.parity.1
  exact hd.primitive.parity.1

#print axioms XuGap.EnergyUnits.cluster_curl
#print axioms XuGap.EnergyUnits.cluster_primitive
#print axioms XuGap.EnergyUnits.cluster_label
#print axioms XuGap.EnergyUnits.cluster_label_finite
#print axioms XuGap.EnergyUnits.cluster_label_parity

end EnergyUnits
end XuGap

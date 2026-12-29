import ClusterApply

/-!
# Finite selection of physical labels without changing the two positions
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

abbrev clusterParameter := {z : Z // det z (perp z) = 1} × clusterSphere

def clusterColumn (F : PointMultiplet Z₀.fields.susy V τ) (R : SpinSlots 1 5 →ₗ[ℂ] V)
    (φ one : V) (v : ℂ) (i : Fin 4) (u : clusterParameter) :=
  clusterLabel F R φ one v u.1.val u.2.val i

def clusterSpans (F : PointMultiplet Z₀.fields.susy V τ) (R : SpinSlots 1 5 →ₗ[ℂ] V)
    (φ one : V) (v : ℂ) (n : Fin 4 → ℕ) (f : ∀ i, Fin (n i) → clusterParameter) : Prop :=
  ∀ i u, ∃ c : Fin (n i) → ℂ, (∑ j, c j • clusterColumn F R φ one v i (f i j)) =
    clusterColumn F R φ one v i u

omit [MeasurableSpace L] in
theorem cluster_spans (F : PointMultiplet Z₀.fields.susy V τ) (R : SpinSlots 1 5 →ₗ[ℂ] V)
    (φ one : V) (v : ℂ) : ∃ (n : Fin 4 → ℕ) (f : ∀ i, Fin (n i) → clusterParameter),
      clusterSpans F R φ one v n f := by
  have h (i : Fin 4) : clusterFinite (clusterColumn F R φ one v i) :=
    cluster_label_finite F R φ one v (fun u : clusterParameter => u.1.val)
      (fun u => u.2.val) i
  choose n f hf using fun i => (h i).choose
  exact ⟨n,f,hf⟩

def clusterRequired (i : Fin 8) : Prop := i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 6 ∨ i = 7

abbrev clusterIndex (n : Fin 4 → ℕ) :=
  Σ i : {i : Fin 8 // clusterRequired i}, Fin (n (siteTag i.val false)) × Fin (n (siteTag i.val true))

def clusterEntries (D : GradedLabels M₀ P q encode) (φ one : V) (v : ℂ)
    {n : Fin 4 → ℕ} (f : ∀ i, Fin (n i) → clusterParameter) (k : clusterIndex n)
    (z : clusterSphere × ℝ) (d : ℝ) : Op H :=
  let i := siteTag k.1.val false
  let j := siteTag k.1.val true
  clusterOrdered D (clusterGrade i) (clusterGrade j)
    (clusterColumn F R₀ φ one v i (f i k.2.1))
    (clusterColumn F R₀ φ one v j (f j k.2.2)) z.1.val z.2 d

def clusterRows (D : GradedLabels M₀ P q encode) (φ one : V) : Prop :=
  let v := C.point φ Z₀.fields.vacuum Z₀.fields.vacuum
  ∃ (n : Fin 4 → ℕ) (f : ∀ i, Fin (n i) → clusterParameter),
    clusterSpans F R₀ φ one v n f ∧ ∀ k : clusterIndex n,
      clusterDiscrete C s.Ω (wilsonParity k.1.val) (clusterEntries D φ one v f k)

theorem cluster_rows (D : GradedLabels M₀ P q encode)
    (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (hg : J.cut 0 s.Ω = (s.Ω : H)) (hv : C.point φ Z₀.fields.vacuum Z₀.fields.vacuum = v)
    {n : Fin 4 → ℕ} {f : ∀ i, Fin (n i) → clusterParameter}
    (span : clusterSpans F R₀ φ one v n f)
    {grid : ℕ → clusterSphere × ℝ} (dense : DenseRange grid)
    {T : clusterIndex n → ℝ} {ρ : clusterIndex n → ℕ → ℕ → ℝ}
    (matchF : ∀ i, clusterSection C s.Ω (wilsonParity i.1.val)
      (clusterEntries D φ one v f i) grid (T i) (ρ i))
    (err : ∀ i, ∃ (B β : ℝ) (k : ℕ), 0 ≤ B ∧ 0 < β ∧
      ∀ j m : ℕ, T i < (grid j).2 → 6 * (m:ℝ) < (grid j).2 →
        ρ i j m ≤ B * Real.exp ((1-β)*(grid j).2 + (k:ℝ)*m)) :
    clusterRows D φ one := by
  subst v
  refine ⟨n,f,span,fun i => ?_⟩
  obtain ⟨B,β,l,hb,hβ,h⟩ := err i
  exact cluster_section k hn hg dense hb hβ h (matchF i)

#print axioms XuGap.EnergyUnits.cluster_spans
#print axioms XuGap.EnergyUnits.cluster_rows

end EnergyUnits
end XuGap

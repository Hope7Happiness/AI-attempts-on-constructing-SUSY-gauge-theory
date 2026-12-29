import CommonCentral

/-!
# Weak tests of the cut residual in an arbitrary matching sector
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

variable {S : Type} {grid : ℕ → clusterSphere × ℝ}

variable {d : CommonPairs} {T : commonIndex d → ℝ}
    {entries : commonIndex d → ℕ → ℕ → ℕ → S → ℝ}

def commonSection (C : MultipletChart Z₀ F) (Ω : H) (p : Bool)
    (A : clusterSphere × ℝ → ℝ → Op H) (grid : ℕ → clusterSphere × ℝ)
    (T : ℝ) (f : ℕ → ℕ → ℕ → ℝ) : Prop :=
  ∃ U : Submodule ℂ V, FiniteDimensional ℂ U ∧ (∀ v ∈ U, SingleParity F p v) ∧
    ∀ j n : ℕ, T < (grid j).2 → 6 * (n:ℝ) < (grid j).2 →
      ∃ (v : V) (m : ℂ) (z : ℕ → H), v ∈ U ∧ (p = true → m = 0) ∧ DenseRange z ∧
        ∀ l, f j n l = commonTrial (z l)
          (J.read (euclidean_wave (Real.exp (-(n:ℝ)),0))
            (A (grid j) (Real.exp n) Ω - C.full v (Real.exp n) Ω) - m • Ω)

omit [MeasurableSpace L] in
theorem common_section {T : ℝ} {f : ℕ → ℕ → ℕ → ℝ} {A : clusterSphere × ℝ → ℝ → Op H}
    (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (hg : J.cut 0 Ω = Ω) (dense : DenseRange grid)
    (h : commonBounds grid T f) (sect : commonSection C Ω p A grid T f) :
    clusterDiscrete C Ω p A := by
  obtain ⟨U,hu,pu,test⟩ := sect
  obtain ⟨W,hw,pw,extend⟩ := cluster_extend k U hu pu
  obtain ⟨B,β,b,hB,hβ,estimate⟩ := h
  refine ⟨W,grid,B,β,T,b,hw,pw,dense,hB,hβ,?_⟩
  intro j n hj h₆
  obtain ⟨v,m,z,hv,hm,hz,e⟩ := test j n hj h₆
  refine ⟨_,extend v hv m hm,?_⟩
  rw [map_add,map_smul,Pi.add_apply,Pi.smul_apply,ContinuousLinearMap.add_apply,
    ContinuousLinearMap.smul_apply,C.unit_band k hn,J.cut_ground hg (Real.exp_pos _).le,
    ← sub_sub,map_sub,map_smul,cluster_stationary hg]
  apply common_trial_limit (f := z) (by positivity) (hz _)
  intro l
  rw [← e]
  exact estimate j n hj h₆ l

def commonMatch (d : CommonPairs) (D : GradedLabels M₀ P q encode) (φ : V)
    (grid : ℕ → clusterSphere × ℝ) (T : commonIndex d → ℝ)
    (entries : commonIndex d → ℕ → ℕ → ℕ → S → ℝ) (x : S) : Prop :=
  ∀ i : commonIndex d, commonSection C s.Ω i.1 (commonReading d D φ i)
    grid (T i) (fun j n l => entries i j n l x)

theorem common_rows (D : GradedLabels M₀ P q encode) (same : q.physical = Z₀.fields.susy)
    (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (dense : DenseRange grid) {x : S} (h : commonSector d grid T entries x)
    (e : commonMatch d D φ grid T entries x) : commonRows d D φ :=
  fun i => common_section k hn (heat_shared P q same).2.1 dense (h i) (e i)

#print axioms XuGap.EnergyUnits.common_section
#print axioms XuGap.EnergyUnits.common_rows

end EnergyUnits
end XuGap

import ClusterCentral

/-!
# Reading the Euclidean error in a fibre, including the original scalar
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

variable {grid : ℕ → clusterSphere × ℝ} {U : Submodule ℂ V}
    {B β T : ℝ} {k : ℕ} {A : clusterSphere × ℝ → ℝ → Op H}


variable {S E : Type} [MeasurableSpace S] {μ : Measure S} [IsFiniteMeasure μ]
    [NormedAddCommGroup E] [NormedSpace ℂ E]
    {ξ : Set S → E} {R : ℕ → ℕ → E →L[ℂ] E} {ρ : ℕ → ℕ → S → ℝ}

def clusterSection (C : MultipletChart Z₀ F) (Ω : H) (p : Bool)
    (A : clusterSphere × ℝ → ℝ → Op H) (grid : ℕ → clusterSphere × ℝ)
    (T : ℝ) (f : ℕ → ℕ → ℝ) : Prop :=
  ∃ U : Submodule ℂ V, FiniteDimensional ℂ U ∧ (∀ v ∈ U, SingleParity F p v) ∧
    ∀ j n : ℕ, T < (grid j).2 → 6 * (n:ℝ) < (grid j).2 →
      ∃ (v : V) (m : ℂ) (X Y : H), v ∈ U ∧ (p = true → m = 0) ∧
        J.cut (Real.exp n) X = J.read (euclidean_wave (Real.exp (-(n:ℝ)),0))
          (A (grid j) (Real.exp n) Ω) ∧
        J.cut (Real.exp n) Y = J.read (euclidean_wave (Real.exp (-(n:ℝ)),0))
          (C.full v (Real.exp n) Ω) ∧ ‖X - m • Ω - Y‖ = f j n

def clusterDiscrete (C : MultipletChart Z₀ F) (Ω : H) (p : Bool)
    (A : clusterSphere × ℝ → ℝ → Op H) : Prop :=
  ∃ (U : Submodule ℂ V) (grid : ℕ → clusterSphere × ℝ) (B β T : ℝ) (k : ℕ),
    FiniteDimensional ℂ U ∧ (∀ v ∈ U, SingleParity F p v) ∧
    DenseRange grid ∧ 0 ≤ B ∧ 0 < β ∧ clusterSamples C Ω A U grid B β T k

theorem cluster_section (oneId : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (hg : J.cut 0 Ω = Ω) (dense : DenseRange grid) (hB : 0 ≤ B) (hβ : 0 < β)
    {f : ℕ → ℕ → ℝ}
    (h : ∀ j n : ℕ, T < (grid j).2 → 6 * (n:ℝ) < (grid j).2 →
      f j n ≤ B * Real.exp ((1-β)*(grid j).2 + (k:ℝ)*n))
    (matchF : clusterSection C Ω p A grid T f) :
    clusterDiscrete C Ω p A := by
  obtain ⟨U,hu,pu,H₁⟩ := matchF
  obtain ⟨W,hw,pw,extend⟩ := cluster_extend oneId U hu pu
  refine ⟨W,grid,B,β,T,k,hw,pw,dense,hB,hβ,?_⟩
  intro j n hj h₆
  obtain ⟨v,m,x,y,hv,hm,ex,ey,eq⟩ := H₁ j n hj h₆
  refine ⟨_,extend v hv m hm,?_⟩
  rw [← cluster_scalar oneId hn hg (Real.exp_pos _).le m _ ex ey]
  exact ((J.cut (Real.exp n)).le_opNorm _).trans
    ((mul_le_of_le_one_left (norm_nonneg _) (J.cut_band _).contraction).trans
      (eq.trans_le (h j n hj h₆)))

theorem cluster_sectors {σ ε d : ℝ}
    (oneId : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (hg : J.cut 0 Ω = Ω) (dense : DenseRange grid) (hB : 0 ≤ B) (hd : σ+ε < d+2)
    (mass : ∀ s, MeasurableSet s → ‖ξ s‖^2 = μ.real s)
    (h : clusterAmbient μ ξ grid R ρ B σ ε d T k) :
    ∀ᵐ x ∂μ, ∀ (p : Bool) (A : clusterSphere × ℝ → ℝ → Op H),
      clusterSection C Ω p A grid T (fun j n => ρ j n x) → clusterDiscrete C Ω p A := by
  filter_upwards [cluster_common mass h] with x hx
  intro p A
  exact cluster_section oneId hn hg dense hB (by linarith : 0 < d+2-σ-ε) hx

#print axioms XuGap.EnergyUnits.cluster_section
#print axioms XuGap.EnergyUnits.cluster_sectors

end EnergyUnits
end XuGap

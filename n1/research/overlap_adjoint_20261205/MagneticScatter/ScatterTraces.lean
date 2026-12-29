import ScatterIterated

/-!
# Vanishing, finite positive response and divergence are mutually exclusive on the same selection
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
open MeasureTheory Filter Topology
open XuGap.ActualFiniteSU2OverlapU01 (SU2 Mat2 fundamental traceReal collar cutoffBump gaugeHaar
  linkMeasure plaquetteWeight)
open XuGap.ActualU1GaugeAdmissionU01 (fund_mul fund_inv fund_unitaryL fund_norm_one fundamental_chord_sq)
open XuGap.NativePTransitions947 (Mat)
open TopologicalSpace
open scoped CompactlySupported
variable {n : ℕ} [NeZero n] {β C : ℝ} {A : Config n}
open XuGap.ActualFiniteSU2OverlapU01 (Link)
variable {M : ℕ} {ρ : ℝ} {U : Config n}
variable {S : MagneticScales} {b : Micro S} {p : PatchChoice}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
local instance (n : ℕ) : IsProbabilityMeasure (linkMeasure n) := by unfold linkMeasure; infer_instance
open XuGap.MagneticMixedDerivatives947 (MagCoord)
variable {f g : MagCoord → ℝ} {K : ℕ}
variable {h : C(UnitBox,ℝ)} {r : ℝ}
variable {Y : Boxes S} {l : ℕ → ℕ}
variable {I : Type*} {w : I → C(UnitBox,ℝ)} {a : ∀ i, 0 ≤ w i}
variable (L : CutLimits Y l a) (i : I) (m : ℕ)
variable {χ : MagCoord → ℝ}
open scoped ContDiff

def cutProfiles (f g : MagCoord → ℝ) :=
  ContDiff ℝ ∞ f ∧ ContDiff ℝ ∞ g ∧ isPeriodic f ∧ isPeriodic g ∧ 0 ≤ f ∧ 0 ≤ g ∧
    tsupport f ×ˢ tsupport g ⊆ offPeriods

theorem cut_profiles {x y : MagCoord} {δ : ℝ}
    (t : tsupport (cellBump δ x) ×ˢ tsupport (cellBump δ y) ⊆ offPeriods) :
    cutProfiles (cellBump δ x) (cellBump δ y) :=
  ⟨cell_smooth _ _,cell_smooth _ _,cell_periodic _ _,cell_periodic _ _,cell_weight _ _,cell_weight _ _,t⟩

theorem bounded_cut_product (k : readsWindow χ (w i)) (u : cutProfiles f g)
    (d : cutShare L i m < 1) {c : ℝ} (e : successivePair L (χ*f) (χ*g) c) :
    (L.ends i m).val (pairedTest u.1.continuous u.2.1.continuous) /
       (1-cutShare L i m) ≤ c := by
  have q := limit_cut_finite L i m (pairedTest u.1.continuous u.2.1.continuous) d
  have v := (Complex.continuous_re.tendsto _).comp (successive_limit L e)
  rw [Complex.ofReal_re] at v
  apply le_of_tendsto_of_tendsto q v
  exact Eventually.of_forall fun t => cut_product_le (b:=L.readAt t) (fixed_even _ _ _) k (a i) _
    u.1.continuous u.2.1.continuous u.2.2.2.2.1 u.2.2.2.2.2.1

theorem divergent_cut_product (k : readsWindow χ (w i)) (u : cutProfiles f g)
    (d : cutShare L i m = 1)
    (z : 0 < (L.ends i m).val (pairedTest u.1.continuous u.2.1.continuous)) :
    Tendsto (fun t => (normalizedMass (L.readAt t) (χ*f) (χ*g)).re) inOrder atTop := by
  refine tendsto_atTop_mono (fun t => cut_product_le (b:=L.readAt t) (fixed_even _ _ _) k (a i)
    (cutRadius m) u.1.continuous u.2.1.continuous u.2.2.2.2.1 u.2.2.2.2.2.1) ?_
  exact limit_cut_infinite L i m _ d z

theorem divergent_smooth (k : readsWindow χ (w i)) (d : ¬ boundedEscape L i) (p : 0 < ρ) :
    ∃ (x y : MagCoord) (δ : ℝ), 0 < δ ∧ δ < ρ ∧ δ < 1/2 ∧
      cutProfiles (cellBump δ x) (cellBump δ y) ∧
      Tendsto (fun t => (normalizedMass (L.readAt t) (χ*cellBump δ x) (χ*cellBump δ y)).re)
        inOrder atTop := by
  rw [bounded_escape_iff] at d
  push_neg at d
  obtain ⟨m,s⟩ := d
  obtain ⟨x,y,δ,u,v,c,e,z⟩ := cut_bumps L i m (zero_lt_one.trans_le s) p
  exact ⟨x,y,δ,u,v,c,cut_profiles e,divergent_cut_product L i m k
    (cut_profiles e) (le_antisymm (share_interval L i m).2 s) z⟩

theorem positive_cut_smooth (k : readsWindow χ (w i)) (d : boundedEscape L i)
    (b : positiveEscape L i) (p : 0 < ρ) :
    ∃ (x y : MagCoord) (δ : ℝ), 0 < δ ∧ δ < ρ ∧ δ < 1/2 ∧
      cutProfiles (cellBump δ x) (cellBump δ y) ∧
      ∃ c : ℝ, 0 < c ∧ successivePair L (χ*cellBump δ x) (χ*cellBump δ y) c := by
  obtain ⟨m,h⟩ := (positive_escape_iff L i).mp b
  obtain ⟨x,y,δ,u,v,j,e,z⟩ := cut_bumps L i m h p
  obtain ⟨c,q⟩ := successive_separated L i k (cell_smooth _ _).continuous
    (cell_smooth _ _).continuous e d
  have w₀ := (bounded_escape_iff L i).mp d m
  exact ⟨x,y,δ,u,v,j,cut_profiles e,c,(div_pos z (sub_pos.mpr w₀)).trans_le
    (bounded_cut_product L i m k (cut_profiles e) w₀ q),q⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.cut_profiles
#print axioms XuGap.MagneticGrid.bounded_cut_product
#print axioms XuGap.MagneticGrid.divergent_cut_product
#print axioms XuGap.MagneticGrid.divergent_smooth
#print axioms XuGap.MagneticGrid.positive_cut_smooth

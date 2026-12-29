import ScatterMajorant

/-!
# A nonzero escape measurement for every sufficiently fine magnetic regulator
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
open scoped ContDiff

theorem short_cut (u : Continuous f) (v : Continuous g)
    (e : tsupport f ×ˢ tsupport g ⊆ offPeriods) (z : commonBox f g) :
    ∃ (i : shortCharts) (m : ℕ), ∀ S : MagneticScales, ∀ b : Micro S, Even b.side →
      normalizedMass b f g =
        ((cutRead b (shortWeight i) (cutRadius m) (pairedTest u v) : ℝ) : ℂ) := by
  obtain ⟨i,b,d⟩ := short_preserve z
  obtain ⟨m,s⟩ := profile_radius e
  refine ⟨i,m,fun S a t => ?_⟩
  have q := cut_product t (reads_short i) u v s
  rwa [b,d] at q

theorem reading_bound (u : Continuous f) (v : Continuous g)
    (e : tsupport f ×ˢ tsupport g ⊆ offPeriods) (z : commonBox f g) :
    ∃ (i : shortCharts) (r C : ℝ), 0 < r ∧ 0 < C ∧
      ∀ S : MagneticScales, ∀ b : Micro S, Even b.side →
        ‖normalizedMass b f g‖ ≤ C * escapeMass b (shortWeight i) r := by
  obtain ⟨i,m,q⟩ := short_cut u v e z
  refine ⟨i,cutRadius m/2,(‖pairedTest u v‖+1)*2,half_pos (cut_radius_pos m),
    by positivity,fun S b t => ?_⟩
  rw [q S b t,Complex.norm_real,Real.norm_eq_abs,mul_assoc]
  exact (cut_read_bound b (short_weight i) _ _).trans
    (mul_le_mul (lt_add_one _).le (cut_lower_bound b (short_weight i) m)
      (outside_mass_nonnegative b (short_weight i) _) (by positivity))

theorem unit_reading_bound (u : cutProfiles f g) (z : commonBox f g)
    (v : ∀ x, f x ≤ 1) (w : ∀ x, g x ≤ 1) :
    ∃ (i : shortCharts) (r : ℝ), 0 < r ∧
      ∀ S : MagneticScales, ∀ b : Micro S, Even b.side →
        (normalizedMass b f g).re ≤ 2 * escapeMass b (shortWeight i) r := by
  obtain ⟨i,m,q⟩ := short_cut u.1.continuous u.2.1.continuous u.2.2.2.2.2.2 z
  refine ⟨i,cutRadius m/2,half_pos (cut_radius_pos m),fun S b t => ?_⟩
  have p : pairedTest u.1.continuous u.2.1.continuous ≤ 1 :=
    fun x => (mul_le_of_le_one_right (u.2.2.2.2.1 _) (w _)).trans (v _)
  rw [q S b t,Complex.ofReal_re]
  have d := cut_read_mono b (short_weight i) (cutRadius m) p
  rw [cut_read_one] at d
  exact d.trans (cut_lower_bound b (short_weight i) m)

theorem short_finite_witness (p : PatchChoice) :
    ∃ (f g : MagCoord → ℝ) (i : shortCharts) (r ε : ℝ) (M J : ℕ),
      cutProfiles f g ∧ commonBox f g ∧ 0 < r ∧ 0 < ε ∧ 0 < M ∧
      (∀ S : MagneticScales, 0 < profileMass S f * profileMass S g) ∧
      (∀ S : MagneticScales, ∀ Y : Boxes S, ∀ l j, J ≤ j →
        let b := Y.fixed l j
        0 < localFloor b p M ε ∧ localFloor b p M ε ≤ (normalizedMass b f g).re ∧
        (normalizedMass b f g).re ≤ 2 * escapeMass b (shortWeight i) r) := by
  obtain ⟨m,d,t,_,k,n,_,_,_,z,e,u,v,x,y,F,G,h,_,⟨M,b,J,q⟩,_⟩ := short_pair p 0
  letI : NeZero m := d
  have c : cutProfiles (meshCell m (meshPoint k)) (meshCell m (meshPoint n)) :=
    ⟨u,v,x,y,fun i => (F i).1,fun i => (G i).1,e⟩
  obtain ⟨i,r,a,l⟩ := unit_reading_bound c z (fun j => (F j).2) (fun j => (G j).2)
  refine ⟨_,_,i,r,(m:ℝ)⁻¹^8,M,J,c,z,a,by positivity,b,?_,?_⟩
  · intro S
    obtain ⟨s,h₁,h₂⟩ := h S
    rw [h₁,h₂]
    exact mul_pos s s
  intro S Y k j o
  obtain ⟨_,_,A,B,_⟩ := q S Y k j o
  exact ⟨A,B,l S _ (fixed_even _ _ _)⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.short_cut
#print axioms XuGap.MagneticGrid.reading_bound
#print axioms XuGap.MagneticGrid.unit_reading_bound
#print axioms XuGap.MagneticGrid.short_finite_witness

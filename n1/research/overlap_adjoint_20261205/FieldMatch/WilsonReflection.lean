import WilsonReading
import ShortControl

/-!
# Reflected control for a local subtraction of either parity on all bands
-/
noncomputable section
open Matrix MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate Matrix MatrixGroups
namespace XuGap
namespace EnergyUnits
open Compose UniformGradient
open Continuum (PointFamily Motion Generators Sector Charges hookTests)

set_option maxHeartbeats 3000000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5500

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {L ι : Type} [Group L] [TopologicalSpace L] {J : JointSpectrum H}
    {Z : ContinuumSector J L ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F} [MeasurableSpace L] {B : SpinKinematics Z.action}
    {R : SpinSlots 1 5 →ₗ[ℂ] V} (A : SpinMultiplet C B R)
    {s : Sector J.resolution.smooth} {m : Motion s} {g : Generators m}
    {Λ : Type*} {P : PointFamily m Λ} (q : Charges g P.grade)
    {φ one : V} {v : ℂ} {encode : Hook.S → τ} {z : UniformGradient.Z}
    {hz : det z (perp z) = 1} {ℓ : Fin 4 → Λ} {w : Momentum}
variable {A q} (D : GradedLabels A P q encode)

variable {n : ℕ} {p : Bool} {X : ℝ → ℝ → H →L[ℂ] H}

def wilsonLabels (C : MultipletChart Z F) (O : Fin n → V) := fun i => C.full (O i)

omit [MeasurableSpace L] in
theorem wilson_parity (O : Fin n → V) (ho : ∀ i, SingleParity F p (O i))
    (c : Fin n → ℂ) : SingleParity F p (∑ i, c i • O i) := by
  intro u
  simp only [map_sum,map_smul]
  exact Finset.sum_eq_zero fun i _ => by rw [ho i u,smul_zero]

include D in
theorem wilson_space (same : q.physical = Z.fields.susy) (split : splitTests C encode)
    (O : Fin n → V) (ho : ∀ i, SingleParity F p (O i)) (c : Fin n → ℝ → ℂ) :
    ∃ U : Submodule ℂ (Ici (1:ℝ) → H →L[ℂ] H), FiniteDimensional ℂ U ∧
      shortSpace (resolved P) q U ∧
      ∀ t, shortRestrict (wilsonTerms c (wilsonLabels C O) t) ∈ U := by
  obtain ⟨L,hL⟩ := short_restrict_linear (H := H)
  let T := L.comp C.full
  let U := Submodule.span ℂ (Set.range (fun i => T (O i)))
  refine ⟨U,FiniteDimensional.span_of_finite ℂ (Set.finite_range _),?_,?_⟩
  · intro b
    obtain ⟨d,e⟩ := (Submodule.mem_span_range_iff_exists_fun ℂ
      (v := fun i => T (O i))).mp b.property
    refine ⟨p,_,heat_from_label D same split (wilson_parity O ho d) le_rfl,?_⟩
    rw [← hL]
    change T (∑ i, d i • O i) = b.val
    simp only [map_sum,map_smul]
    exact e
  intro t
  have e : wilsonTerms c (wilsonLabels C O) t = C.full (∑ i, c i t • O i) := by
    funext d
    simp only [wilsonTerms,wilsonLabels,map_sum,map_smul,Finset.sum_apply,Pi.smul_apply]
  rw [e,← hL]
  change T (∑ i, c i t • O i) ∈ U
  simp only [map_sum,map_smul]
  exact U.sum_mem fun i _ => U.smul_mem _ (Submodule.subset_span (Set.mem_range_self i))

include D in
theorem wilson_reflection (same : q.physical = Z.fields.susy)
    (split : splitTests C encode) (loc : (resolved P).Local g q.positive hookTests)
    (cyclic : ((resolved P).build g q.positive hookTests loc).HilbertCyclic)
    (hx : wilsonGrowth X) (hm : wilsonMeasurable X)
    (field : ∀ t, 0 ≤ t → heatField (resolved P) q p ((1/2) * Real.exp (-t)) (X t))
    (O : Fin n → V) (ho : ∀ i, SingleParity F p (O i)) (c : Fin n → ℝ → ℂ)
    (h : ∀ i t, 0 ≤ t → IntervalIntegrable (c i) volume 0 t)
    (test : shortTest J s.Ω X (wilsonTerms c (wilsonLabels C O))) :
    ∀ᶠ b : ℕ in atTop, ∃ W : WilsonWord (H →L[ℂ] H),
      (∀ t, W.field t = heatOperator J X b t) ∧
      (∀ t, 0 ≤ t → ∀ d, 0 < d → weightedCut J (b+1) d (W.field t) = X t d) ∧
      (∀ d, 0 < d → ∀ t, weightedCut J (b+1) d (∑ i, W.c i t • W.O i) =
        wilsonTerms c (wilsonLabels C O) t d) ∧
      (∀ fp, W.localPart fp = ∑ i, fp.value (c i) • wilsonLift J b (C.full (O i))) := by
  obtain ⟨cut,hg,time⟩ := heat_shared P q same
  have bands := fun d (hd : 0 < d) => cut d hd.le
  have net := heat_measured_net D same split loc cyclic
  let Y := wilsonTerms c (wilsonLabels C O)
  have diff (t : ℝ) (ht : 0 ≤ t) :
      heatField (resolved P) q p ((1/2) * Real.exp (-t)) ((X-Y) t) := by
    have e : Y t = C.full (∑ i, c i t • O i) := by
      funext d
      simp only [Y,wilsonTerms,wilsonLabels,map_sum,map_smul,Finset.sum_apply,Pi.smul_apply]
    rw [Pi.sub_apply,e]
    exact heat_subtract (field t ht)
      (heat_from_label D same split (wilson_parity O ho fun i => c i t) (by positivity))
  have hc := heat_field_compatible bands diff
  obtain ⟨B,r,hB,hr,ht⟩ := short_test_bound hg hc test
  have base : shortPrice X := by
    obtain ⟨C,N,m,hC,hN,k⟩ := hx
    exact ⟨C,N,m,hN,hC,(eventually_ge_atTop 0).mono k⟩
  obtain ⟨U,fd,hs,mem⟩ := wilson_space D same split O ho c
  obtain ⟨A,N,k,_,price⟩ := short_difference loc hg bands time net hs mem hr hB base hc ht
  have small := heat_short_physical loc hg bands time diff
  obtain ⟨j,ej⟩ := exists_nat_gt (4*(N+r/2))
  have ctrl : heatControl J (X-Y) (r/2) (k+j) :=
    heat_ope hc net small (by norm_num) ht (half_lt_self hr) (half_pos hr) price ej
  refine wilson_assemble c (wilsonLabels C O) h (heat_field_compatible bands field) hx hm ?_
    hc (half_pos hr) ctrl
  intro i
  have ha := heat_from_label D same split (ho i) le_rfl
  have hO (t : ℝ) (_ : 0 ≤ t) :
      heatField (resolved P) q p (0*Real.exp (-t)) (C.full (O i)) := by
    rw [zero_mul]
    exact ha
  exact wilson_lift _ (heat_field_compatible (V := fun _ => C.full (O i)) bands hO) (short_bound ha)

#print axioms XuGap.EnergyUnits.wilson_parity
#print axioms XuGap.EnergyUnits.wilson_space
#print axioms XuGap.EnergyUnits.wilson_reflection

end EnergyUnits
end XuGap

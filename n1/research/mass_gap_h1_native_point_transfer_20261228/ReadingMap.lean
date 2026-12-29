import D4Bridge.ReadingPlan

/-! Linear interpolation of selected outputs. The obstruction at each row is measured modulo its own error subspace. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {ι U : Type} [AddCommGroup U] [Module ℂ U]
variable {f : ι → U} {r : ι → ℕ} {L : Type} [AddCommGroup L] [Module ℂ L]

def interpolateReadings (a : ReadingPlan f r) (g : ι → L) : U →ₗ[ℂ] L :=
  (Finsupp.linearCombination ℂ (g ∘ a.pick)).comp a.coord

theorem interpolation_at (a : ReadingPlan f r) (g : ι → L) (j : a.rows) :
    interpolateReadings a g j.val = g (a.pick j) := by
  rw [interpolateReadings,LinearMap.comp_apply,a.single,Finsupp.linearCombination_single]
  exact one_smul _ _

theorem interpolation_range (a : ReadingPlan f r) {g : ι → L} (E : Submodule ℂ L)
    (h : ∀ j : a.rows, g (a.pick j) ∈ E) (x : U) : interpolateReadings a g x ∈ E := by
  have hh : LinearMap.range (Finsupp.linearCombination ℂ (g ∘ a.pick)) ≤ E := by
    rw [Finsupp.range_linearCombination]
    apply Submodule.span_le.mpr
    rintro _ ⟨j,rfl⟩
    exact h j
  exact hh ⟨a.coord x,rfl⟩

theorem interpolation_transfer (a : ReadingPlan f r) (g : ι → L)
    {D : ℕ → Submodule ℂ L} (hD : Monotone D) (W : U →ₗ[ℂ] L)
    (h : ∀ j : a.rows, g (a.pick j) - W (f (a.pick j)) ∈ D (r (a.pick j))) (i : ι) :
    interpolateReadings a g (f i) - W (f i) ∈ D (r i) := by
  suffices H : Submodule.span ℂ ((fun j : a.rows => j.val) '' {j | r (a.pick j) ≤ r i}) ≤
      (D (r i)).comap (interpolateReadings a g - W) from H (a.covers i)
  apply Submodule.span_le.mpr
  rintro x ⟨j,hj,rfl⟩
  change interpolateReadings a g j.val - W j.val ∈ D (r i)
  rw [interpolation_at]
  apply hD (show r (a.pick j) ≤ r i from hj)
  simpa only [a.source] using h j

theorem interpolation_iff (a : ReadingPlan f r) (g : ι → L)
    {D : ℕ → Submodule ℂ L} (hD : Monotone D) :
    (∃ W : U →ₗ[ℂ] L, ∀ i, g i - W (f i) ∈ D (r i)) ↔
      ∀ i, g i - interpolateReadings a g (f i) ∈ D (r i) := by
  constructor
  · rintro ⟨W,h⟩ i
    have k := interpolation_transfer a g hD W (fun _ => h _) i
    simpa only [sub_sub_sub_cancel_right] using (D (r i)).sub_mem (h i) k
  · exact fun h => ⟨_,h⟩

#print axioms XuGap.NativeSchwartz.interpolateReadings
#print axioms XuGap.NativeSchwartz.interpolation_at
#print axioms XuGap.NativeSchwartz.interpolation_range
#print axioms XuGap.NativeSchwartz.interpolation_transfer
#print axioms XuGap.NativeSchwartz.interpolation_iff
end XuGap.NativeSchwartz

import D4Bridge.FlagSelection

/-! An interpolation plan depends only on the scalar rows and their tolerance levels. It selects one original reading per independent row. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {ι U : Type} [AddCommGroup U] [Module ℂ U]

structure ReadingPlan (f : ι → U) (r : ι → ℕ) where
  rows : Set U
  pick : rows → ι
  coord : U →ₗ[ℂ] rows →₀ ℂ
  independent : LinearIndependent ℂ (fun i : rows => i.val)
  source : ∀ i, f (pick i) = i.val
  single : ∀ i : rows, coord i.val = Finsupp.single i 1
  covers : ∀ i, f i ∈ Submodule.span ℂ
    ((fun j : rows => j.val) '' {j | r (pick j) ≤ r i})

theorem plan_exists (f : ι → U) (r : ι → ℕ) {m : ℕ} (h : ∀ i, r i ≤ m) :
    Nonempty (ReadingPlan f r) := by
  obtain ⟨S,hS,hI,hP⟩ := prefix_basis f r m
  have hi : LinearIndependent ℂ (fun i : S => i.val) := hI
  choose pick he hm using fun j : S => prefix_source f r (hS j.property)
  obtain ⟨a,ha⟩ := hi.repr.exists_extend
  refine ⟨S,pick,a,hi,he,fun i => ?_,fun i => ?_⟩
  · let u : Submodule.span ℂ (range fun j : S => j.val) :=
      ⟨i.val,Submodule.subset_span (mem_range_self i)⟩
    exact (LinearMap.congr_fun ha u).trans (hi.repr_eq_single i u rfl)
  · refine Submodule.span_mono ?_ (hP (r i) (h i) (mem_image_of_mem f (show i ∈ {j | r j ≤ r i} from by simp)))
    rintro x ⟨hx,hx'⟩
    exact ⟨⟨x,hx⟩,hm ⟨x,hx⟩ _ hx',rfl⟩

def plannedReadings (f : ι → U) (r : ι → ℕ) {m : ℕ} (h : ∀ i, r i ≤ m) :=
  Classical.choice (plan_exists f r h)

theorem reading_budget [FiniteDimensional ℂ U] {f : ι → U} {r : ι → ℕ} (a : ReadingPlan f r) :
    a.rows.Finite ∧ Nat.card a.rows ≤ Module.finrank ℂ U := by
  have : Finite a.rows := Cardinal.mk_lt_aleph0_iff.mp
    (lt_of_le_of_lt a.independent.cardinalMk_le_finrank (Cardinal.nat_lt_aleph0 _))
  letI := Fintype.ofFinite a.rows
  exact ⟨Set.toFinite _, by simpa only [Nat.card_eq_fintype_card] using a.independent.fintype_card_le_finrank⟩

#print axioms XuGap.NativeSchwartz.ReadingPlan
#print axioms XuGap.NativeSchwartz.plan_exists
#print axioms XuGap.NativeSchwartz.plannedReadings
#print axioms XuGap.NativeSchwartz.reading_budget
end XuGap.NativeSchwartz

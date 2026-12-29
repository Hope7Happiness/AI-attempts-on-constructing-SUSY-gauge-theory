import D4Bridge.DetectorRange

/-! Select spectator measurements before choosing any subtraction. The entire family of subtracted scalar collisions lies in one subspace of dimension at most the table length plus one. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {V E I : Type} [AddCommGroup V] [Module ℂ V] [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {P₀ : Separated I V}
def meanList (O : WilsonTable E V) (s l : V) : Option (Fin O.n) → V
  | none => l
  | some j => O.op j (1,0) s s

def meanSpan (O : WilsonTable E V) (s l : V) :=
  Submodule.span ℂ (Set.range (meanList O s l))

theorem mean_finite (O : WilsonTable E V) (s l : V) :
    FiniteDimensional ℂ (meanSpan O s l) :=
  FiniteDimensional.span_of_finite _ (Set.finite_range _)

attribute [local instance] mean_finite

def meanSensors (P₀ : Separated I V) (O : WilsonTable E V) (s l : V) :=
  sensors (meanSpan O s l) P₀.eval

theorem mean_count (P₀ : Separated I V) (O : WilsonTable E V) (s l : V) :
    (meanSensors P₀ O s l).card ≤ O.n + 1 := by
  refine (finite_sensors (meanSpan O s l) P₀.eval).choose_spec.1.trans ?_
  simpa only [Fintype.card_option,Fintype.card_fin] using
    (finrank_range_le_card (R := ℂ) (meanList O s l))

theorem mean_mem (O : WilsonTable E V) (c : FinitePart) (s l : V) (v : ℂ) :
    O.collision c s - v^2 • l ∈ meanSpan O s l := by
  apply Submodule.sub_mem
  · apply Submodule.sum_mem
    intro j _
    apply Submodule.smul_mem
    exact Submodule.subset_span (Set.mem_range_self (f := meanList O s l) (some j))
  · apply Submodule.smul_mem
    exact Submodule.subset_span (Set.mem_range_self (f := meanList O s l) none)

#print axioms XuGap.NativeSchwartz.meanList
#print axioms XuGap.NativeSchwartz.meanSpan
#print axioms XuGap.NativeSchwartz.mean_finite
#print axioms XuGap.NativeSchwartz.meanSensors
#print axioms XuGap.NativeSchwartz.mean_count
#print axioms XuGap.NativeSchwartz.mean_mem
end XuGap.NativeSchwartz

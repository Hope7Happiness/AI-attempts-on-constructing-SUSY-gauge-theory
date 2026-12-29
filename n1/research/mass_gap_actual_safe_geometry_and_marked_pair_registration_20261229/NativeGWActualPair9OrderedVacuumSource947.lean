import XuGap.NativeGWActualPair9OrderedFixedSource947
import XuGap.NativePairActualVacuumSource947
namespace XuGap.NativeGWActualPair9OrderedVacuumSource947
noncomputable section
set_option maxHeartbeats 5000000
set_option synthInstance.maxHeartbeats 2000000
open MeasureTheory Filter Topology
open scoped Matrix BigOperators
open XuGap.NativeGWActualPair9OrderedFixedSource947 XuGap.NativePairActualVacuumSource947

variable {X I P Q:Type*} [TopologicalSpace X] [MeasurableSpace X]
    [Fintype I] [Fintype P] [DecidableEq P] [Fintype Q] [DecidableEq Q]
    {μ:Measure X} [IsProbabilityMeasure μ] [Measure.IsOpenPosMeasure μ]
    {A:Set X} {n:ℕ} [NeZero n]
    (S:ActualPair9FixedRoster μ A n I)

/-- Same original P probability Haar space at one fixed n, distinct
actual magnetic numerator and flat vacuum patches. Both positivity
and upper bound of the compensated denominator are derived from the
literal original unmarked vacuum source, not an independent scalar
denominator assumption. The remaining input is original full marked
and unmarked primitive physics and Same Common/Functional limits. -/
theorem actual_ordered_pair9_from_vacuum_and_marked_sources
    {Period Cutoff:Type*} (lPeriod:Filter Period) [NeBot lPeriod]
    (lCutoff:Period→Filter Cutoff) (hCutoff:∀ D,NeBot (lCutoff D))
    (Ω:Period→Cutoff→Type*) [∀ D t,MeasurableSpace (Ω D t)]
    (k:Period→Cutoff→ℕ)
    (Z u:Period→Cutoff→ℝ) (N:I→Period→Cutoff→ℝ)
    (Aflat:Set X) (hAflat:MeasurableSet Aflat) (ho:IsOpen Aflat) (hne:Aflat.Nonempty)
    (Cv cv d:ℝ) (hcv:0<cv) (hd:0<d)
    (hSource:∀ᶠ D in lPeriod,∀ᶠ t in lCutoff D,
      Nonempty (ActualPair9CutoffSource S (k D t) P Q (Ω D t)
        (fun i=>Real.exp (-(u D t))*N i D t)))
    (hVacuum:∀ᶠ D in lPeriod,∀ᶠ t in lCutoff D,
      Nonempty (ActualPairVacuumSource (Ω:=Ω D t) μ Aflat n Cv S.x cv
        (Real.exp (-(u D t))*Z D t)))
    (inner:I→Period→ℝ)
    (hInner:∀ᶠ D in lPeriod,∀ i,
      Tendsto (fun t=>N i D t/Z D t) (lCutoff D) (𝓝 (inner i D)))
    (fMass gMass:I→ℝ) (hf:∀ i,0≤fMass i) (hg:∀ i,0≤gMass i)
    (ξP ξA:ℝ) (hSame:ξP=ξA)
    (hOuter:∀ i,Tendsto (inner i) lPeriod (𝓝 (ξP*(d^8*fMass i*gMass i)))):
    (0<∑ i,d^8*fMass i*gMass i) ∧
    (S.lowerMargin/(vacuumCeiling Cv S.x n*(∑ i,d^8*fMass i*gMass i))≤ξA) ∧ 0<ξA:=by
  have hDenom:∀ᶠ D in lPeriod,∀ᶠ t in lCutoff D,
      0<Real.exp (-(u D t))*Z D t ∧ Real.exp (-(u D t))*Z D t≤vacuumCeiling Cv S.x n:=by
    filter_upwards [hVacuum] with D hV
    filter_upwards [hV] with t ht
    obtain ⟨V⟩:=ht
    exact ActualPairVacuumSource.bounds hAflat ho hne hcv V
  exact actual_ordered_pair9_fixed_source_lower S lPeriod lCutoff hCutoff Ω k Z u N
    (vacuumCeiling Cv S.x n) d (Real.exp_pos _) hd hSource hDenom inner hInner
    fMass gMass hf hg ξP ξA hSame hOuter
end
end XuGap.NativeGWActualPair9OrderedVacuumSource947
#print axioms XuGap.NativeGWActualPair9OrderedVacuumSource947.actual_ordered_pair9_from_vacuum_and_marked_sources

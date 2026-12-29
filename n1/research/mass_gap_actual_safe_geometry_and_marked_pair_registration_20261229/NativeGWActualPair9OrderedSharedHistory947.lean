import XuGap.NativeGWActualPair9OrderedVacuumSource947
import Mathlib.MeasureTheory.Measure.WithDensity
namespace XuGap.NativeGWActualPair9OrderedSharedHistory947
noncomputable section
set_option maxHeartbeats 5000000
set_option synthInstance.maxHeartbeats 2000000
open MeasureTheory Filter Topology
open scoped Matrix BigOperators ENNReal
open XuGap.NativeGWActualPair9OrderedFixedSource947
open XuGap.NativePairActualVacuumSource947 XuGap.NativeGWActualPair9OrderedVacuumSource947

variable {X I P Q:Type*} [TopologicalSpace X] [MeasurableSpace X]
    [Fintype I] [Fintype P] [DecidableEq P] [Fintype Q] [DecidableEq Q]
    {μ:Measure X} {A:Set X} {n:ℕ} [NeZero n]
    (S:ActualPair9FixedRoster μ A n I)

/-- Literal common original microscopic gauge and normalized auxiliary
history measure, both actual undivided original microscopic read
coefficients taken as nonnegative densities (physical Pair/Readings).
The common scalar compensation is already in the one base. Sharing
the history type alone would not enforce this equality of laws.
Only actual gauge/source coefficients may supply the densities. -/
structure ActualPair9SharedRawSourceAt (Aflat:Set X) (Cv cv:ℝ)
    (k:ℕ) (P Q:Type*) [Fintype P] [DecidableEq P] [Fintype Q] [DecidableEq Q]
    (Ω:Type*) [MeasurableSpace Ω] (R:I→ℝ) (Zcomp:ℝ) where
  marked:ActualPair9CutoffSource S k P Q Ω R
  vacuum:ActualPairVacuumSource (Ω:=Ω) μ Aflat n Cv S.x cv Zcomp
  base:Measure Ω
  hBaseFinite:IsFiniteMeasure base
  pairWeight:I→Ω→ℝ≥0∞
  vacuumWeight:Ω→ℝ≥0∞
  hPairMeas:∀ i,Measurable (pairWeight i)
  hVacMeas:Measurable vacuumWeight
  hPairRaw:∀ i,marked.raw i=base.withDensity (pairWeight i)
  hVacRaw:vacuum.raw=base.withDensity vacuumWeight
  hTerminal:marked.terminal=vacuum.terminal

/-- One original history witness per actual retained regulator
supplies both the marked and vacuum sources, sharing actual base law,
terminal map, fixed terminal Haar and same compensator. No use of
separately selected auxiliary histories or numerical lower bound. -/
theorem actual_ordered_pair9_from_shared_history [IsProbabilityMeasure μ]
    [Measure.IsOpenPosMeasure μ]
    {Period Cutoff:Type*} (lPeriod:Filter Period) [NeBot lPeriod]
    (lCutoff:Period→Filter Cutoff) (hCutoff:∀ D,NeBot (lCutoff D))
    (Ω:Period→Cutoff→Type*) [∀ D t,MeasurableSpace (Ω D t)]
    (k:Period→Cutoff→ℕ)
    (Z u:Period→Cutoff→ℝ) (N:I→Period→Cutoff→ℝ)
    (Aflat:Set X) (hAflat:MeasurableSet Aflat) (ho:IsOpen Aflat) (hne:Aflat.Nonempty)
    (Cv cv d:ℝ) (hcv:0<cv) (hd:0<d)
    (hShared:∀ᶠ D in lPeriod,∀ᶠ t in lCutoff D,
      Nonempty (ActualPair9SharedRawSourceAt S Aflat Cv cv (k D t) P Q (Ω D t)
        (fun i=>Real.exp (-(u D t))*N i D t) (Real.exp (-(u D t))*Z D t)))
    (inner:I→Period→ℝ)
    (hInner:∀ᶠ D in lPeriod,∀ i,
      Tendsto (fun t=>N i D t/Z D t) (lCutoff D) (𝓝 (inner i D)))
    (fMass gMass:I→ℝ) (hf:∀ i,0≤fMass i) (hg:∀ i,0≤gMass i)
    (ξP ξA:ℝ) (hSame:ξP=ξA)
    (hOuter:∀ i,Tendsto (inner i) lPeriod (𝓝 (ξP*(d^8*fMass i*gMass i)))):
    (0<∑ i,d^8*fMass i*gMass i) ∧
    (S.lowerMargin/(vacuumCeiling Cv S.x n*(∑ i,d^8*fMass i*gMass i))≤ξA) ∧ 0<ξA:=by
  have hSource:∀ᶠ D in lPeriod,∀ᶠ t in lCutoff D,
      Nonempty (ActualPair9CutoffSource S (k D t) P Q (Ω D t)
        (fun i=>Real.exp (-(u D t))*N i D t)):=by
    filter_upwards [hShared] with D hD
    filter_upwards [hD] with t ht
    obtain ⟨T⟩:=ht
    exact ⟨T.marked⟩
  have hVacuum:∀ᶠ D in lPeriod,∀ᶠ t in lCutoff D,
      Nonempty (ActualPairVacuumSource (Ω:=Ω D t) μ Aflat n Cv S.x cv
        (Real.exp (-(u D t))*Z D t)):=by
    filter_upwards [hShared] with D hD
    filter_upwards [hD] with t ht
    obtain ⟨T⟩:=ht
    exact ⟨T.vacuum⟩
  exact actual_ordered_pair9_from_vacuum_and_marked_sources S lPeriod lCutoff hCutoff Ω k Z u N
    Aflat hAflat ho hne Cv cv d hcv hd hSource hVacuum inner hInner fMass gMass hf hg
    ξP ξA hSame hOuter
end
end XuGap.NativeGWActualPair9OrderedSharedHistory947
#print axioms XuGap.NativeGWActualPair9OrderedSharedHistory947.actual_ordered_pair9_from_shared_history

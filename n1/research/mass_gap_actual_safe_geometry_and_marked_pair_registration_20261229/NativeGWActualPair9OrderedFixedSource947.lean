import XuGap.NativeGWActualPair9FloorSampleRawHistorySourcePatch947
import XuGap.NativePairActualOrderedScalarLimit947
namespace XuGap.NativeGWActualPair9OrderedFixedSource947
noncomputable section
set_option maxHeartbeats 6000000
set_option synthInstance.maxHeartbeats 3000000
open MeasureTheory Filter Topology
open scoped Matrix BigOperators InnerProductSpace
open XuGap.NativeGWActualPairRankSourcePatch947
open XuGap.NativeGWActualPairGraphSourcePatch947
open XuGap.NativeGWActualPairAllSourcePatch947
open XuGap.NativeGWActualPair9FloorSampleRawHistorySourcePatch947
open XuGap.NativePair9ActualMarkedBinder947 XuGap.NativePair9MeasuredFloor947
open XuGap.NativePairBand7LiteralSampleBinder947 XuGap.NativePairContinuumTraceBound947
open XuGap.NativePairSafeMargin947 XuGap.NativeReflectedGrid947
open XuGap.ActualNativePhysicalSignMatrix XuGap.ActualNativeQColor
open XuGap.NativeActualEucFieldCore947
open XuGap.NativePairActualOrderedScalarLimit947

variable {X I P Q:Type*} [TopologicalSpace X] [MeasurableSpace X]
    [Fintype I] [Fintype P] [DecidableEq P] [Fintype Q] [DecidableEq Q]

/-- Literal fixed terminal P geometry, profile roster, source error
budget and primitive positive measured floors, fixed BEFORE both the
original cutoff and selected larger A period limits. -/
structure ActualPair9FixedRoster (μ:Measure X) (A:Set X) (n:ℕ) [NeZero n]
    (I:Type*) [Fintype I] where
  hA:MeasurableSet A
  hAopen:IsOpen A
  hAne:A.Nonempty
  f:I→Grid n→ℝ
  g:I→Grid n→ℝ
  Hf:I→Matrix (Fin 4) (Fin 4) ℂ
  Hg:I→Matrix (Fin 4) (Fin 4) ℂ
  Sref:Fin 4→PiLp 2 (fun _:Grid n=>ActualNativeQColor.SC)
  Cs:ℝ
  Cr:ℝ
  Cd:ℝ
  ε:ℝ
  a₀:ℝ
  h:ℝ
  δ:ℝ
  B:ℝ
  εPair:ℝ
  Ms:ℝ
  δs:ℝ
  δr:ℝ
  C:ℝ
  x:ℝ
  c:ℝ
  hs0:0≤Cs
  hr0:0≤Cr
  hd0:0≤Cd
  hf:∀ i x,0≤f i x
  hg:∀ i x,0≤g i x
  hcover:∀ x y:Grid n,
      (∃ j:Fin 4,safeMargin (16*(Cs+Cd*Cr))/2≤((min ((y-x) j).val (n-((y-x) j).val):ℕ):ℝ)/n) →
      (∀ j:Fin 4,((min ((y-x) j).val (n-((y-x) j).val):ℕ):ℝ)/n≤1/2-safeMargin (16*(Cs+Cd*Cr))/2) →
      1≤∑ i,f i x*g i y
  h2:2≤safeMargin (16*(Cs+Cd*Cr))*n
  ha₀:0<a₀
  hh:0<h
  hc:0<c
  hδ:0≤δ
  hB:0≤B
  hBoundF:∀ i a b,‖Hf i a b‖≤B
  hfBound:∀ i x,‖(f i x:ℂ)‖≤B
  hgBound:∀ i x,‖(g i x:ℂ)‖≤B
  hBandErr:B*(δs+Ms*δs)+δr≤δ
  hError:εPair+24*δ*B≤ε
  hsmall:(Fintype.card I:ℝ)*ε≤1/2

variable {μ:Measure X} {A:Set X} {n:ℕ} [NeZero n]
    (S:ActualPair9FixedRoster μ A n I)

def ActualPair9FixedRoster.lowerMargin:ℝ:=
  pair9WeightFloor S.C S.x n S.c S.a₀ S.h * μ.real A

theorem ActualPair9FixedRoster.lowerMargin_pos [IsFiniteMeasure μ]
    [Measure.IsOpenPosMeasure μ]:0<S.lowerMargin:=by
  exact mul_pos (pair9_weight_floor_pos S.C S.x n S.c S.a₀ S.h S.hc S.ha₀ S.hh)
    (ENNReal.toReal_pos (S.hAopen.measure_ne_zero μ S.hAne) (measure_ne_top μ A))

/-- Actual per-cutoff, per-retained-period source evidence, all on this
same fixed terminal geometry. R is the compensated original raw
numerator, identified to the actual positive history mass by Readings
(1),(2), not a lower bound introduced as a new independent field. -/
structure ActualPair9CutoffSource (k:ℕ) (P Q:Type*) [Fintype P] [DecidableEq P]
    [Fintype Q] [DecidableEq Q] (Ω:Type*) [MeasurableSpace Ω] (R:I→ℝ) where
  F:X→Matrix (FullIndex n) (FullIndex n) ℂ
  raw:I→Measure Ω
  terminal:Ω→X
  K:I→X→ℝ
  Gweight:X→ℝ
  Aweight:X→ℝ
  hGraph:∀ U∈A,Nonempty (ActualOccupiedGraphSourceAt n (F U))
  hSource:∀ U∈A,Nonempty (ActualRank4SourceAt n k P Q (F U))
  hCap:∀ U∈A,∃ V:ActualProjectedCapSourceAt n (F U) S.Cs S.Cr S.Cd,
    ∀ a,V.s a=fieldHilbertEuc n (S.Sref a)
  hfinite:∀ i,IsFiniteMeasure (raw i)
  hterminal:Measurable terminal
  hAC:∀ i,(raw i).map terminal ≪ μ
  hDensity:∀ i,K i =ᵐ[μ] fun U=>(((raw i).map terminal).rnDeriv μ U).toReal
  hRawMass:∀ i,R i=(raw i).real Set.univ
  hGfloor:∀ U∈A,Real.exp (-S.C*(1+S.x)*(n:ℝ)^4)≤Gweight U
  hAfloor:∀ U∈A,(S.c/(n:ℝ))^(6*n^4-4)≤Aweight U
  hPair:∀ U∈A,∃ e:I→ℝ,
      (∀ i,K i U=pair9MeasuredWeight (Gweight U) (Aweight U) S.a₀ S.h*
        ((continuumPairPolar (S.Hf i) (S.Hg i)).re+e i)) ∧
      (∀ i,|e i|≤S.εPair)
  hBand:∀ U∈A,∃ B:ActualBand7SampleAt n (F U) I S.f S.g S.Hf S.Hg S.Ms S.δs S.δr,
    B.S=S.Sref

theorem ActualPair9CutoffSource.lower [IsFiniteMeasure μ] [Measure.IsOpenPosMeasure μ]
    {k:ℕ} {Ω:Type*} [MeasurableSpace Ω] {R:I→ℝ}
    (T:ActualPair9CutoffSource S k P Q Ω R):S.lowerMargin≤∑ i,R i:=by
  simp_rw [T.hRawMass]
  have hCap:∀ U∈A,Nonempty (ActualProjectedCapSourceAt n (T.F U) S.Cs S.Cr S.Cd):=by
    intro U hU
    obtain ⟨V,_⟩:=T.hCap U hU
    exact ⟨V⟩
  have hBand:∀ U∈A,Nonempty (ActualBand7SampleAt n (T.F U) I S.f S.g S.Hf S.Hg S.Ms S.δs S.δr):=by
    intro U hU
    obtain ⟨B,_⟩:=T.hBand U hU
    exact ⟨B⟩
  exact (actual_terminal_pair9_floor_sample_raw_history_source_patch_roster
    μ A S.hA S.hAopen S.hAne n k T.F S.Cs S.Cr S.Cd S.ε S.hs0 S.hr0 S.hd0
    T.hGraph T.hSource hCap S.f S.g S.hf S.hg S.hcover S.h2
    T.raw T.hfinite T.terminal T.hterminal T.hAC T.K T.hDensity S.Hf S.Hg
    T.Gweight T.Aweight S.a₀ S.h S.δ S.B S.εPair S.Ms S.δs S.δr S.C S.x S.c
    S.ha₀ S.hh S.hc S.hδ S.hB S.hBoundF S.hfBound S.hgBound
    T.hGfloor T.hAfloor T.hPair hBand S.hBandErr S.hError S.hsmall).2

/-- The uniform lower in the ordered physical scalar limit is derived
from the actual positive terminal history source, not inserted on a
limit or assumed independently. Actual denominator bounds and the
original Common/Functional scalar identity/limits are retained. -/
theorem actual_ordered_pair9_fixed_source_lower [IsFiniteMeasure μ]
    [Measure.IsOpenPosMeasure μ]
    {Period Cutoff:Type*} (lPeriod:Filter Period) [NeBot lPeriod]
    (lCutoff:Period→Filter Cutoff) (hCutoff:∀ D,NeBot (lCutoff D))
    (Ω:Period→Cutoff→Type*) [∀ D t,MeasurableSpace (Ω D t)]
    (k:Period→Cutoff→ℕ)
    (Z u:Period→Cutoff→ℝ) (N:I→Period→Cutoff→ℝ)
    (C d:ℝ) (hC:0<C) (hd:0<d)
    (hSource:∀ᶠ D in lPeriod,∀ᶠ t in lCutoff D,
      Nonempty (ActualPair9CutoffSource S (k D t) P Q (Ω D t)
        (fun i=>Real.exp (-(u D t))*N i D t)))
    (hDenom:∀ᶠ D in lPeriod,∀ᶠ t in lCutoff D,
      0<Real.exp (-(u D t))*Z D t ∧ Real.exp (-(u D t))*Z D t≤C)
    (inner:I→Period→ℝ)
    (hInner:∀ᶠ D in lPeriod,∀ i,
      Tendsto (fun t=>N i D t/Z D t) (lCutoff D) (𝓝 (inner i D)))
    (fMass gMass:I→ℝ) (hf:∀ i,0≤fMass i) (hg:∀ i,0≤gMass i)
    (ξP ξA:ℝ) (hSame:ξP=ξA)
    (hOuter:∀ i,Tendsto (inner i) lPeriod (𝓝 (ξP*(d^8*fMass i*gMass i)))):
    (0<∑ i,d^8*fMass i*gMass i) ∧
    (S.lowerMargin/(C*(∑ i,d^8*fMass i*gMass i))≤ξA) ∧ 0<ξA:=by
  have hBound:∀ᶠ D in lPeriod,∀ᶠ t in lCutoff D,
      0<Real.exp (-(u D t))*Z D t ∧ Real.exp (-(u D t))*Z D t≤C ∧
      S.lowerMargin≤∑ i,Real.exp (-(u D t))*N i D t:=by
    filter_upwards [hSource,hDenom] with D hS hD
    filter_upwards [hS,hD] with t ht htD
    obtain ⟨T⟩:=ht
    exact ⟨htD.1,htD.2,ActualPair9CutoffSource.lower S T⟩
  exact actual_ordered_selected_scalar_lower lPeriod lCutoff hCutoff Z u N
    C S.lowerMargin d hC S.lowerMargin_pos hd hBound inner hInner fMass gMass hf hg ξP ξA hSame hOuter

end
end XuGap.NativeGWActualPair9OrderedFixedSource947
#print axioms XuGap.NativeGWActualPair9OrderedFixedSource947.ActualPair9FixedRoster.lowerMargin_pos
#print axioms XuGap.NativeGWActualPair9OrderedFixedSource947.ActualPair9CutoffSource.lower
#print axioms XuGap.NativeGWActualPair9OrderedFixedSource947.actual_ordered_pair9_fixed_source_lower

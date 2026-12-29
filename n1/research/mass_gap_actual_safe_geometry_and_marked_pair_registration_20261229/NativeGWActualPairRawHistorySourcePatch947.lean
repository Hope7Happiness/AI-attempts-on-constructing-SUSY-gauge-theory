import XuGap.NativeGWActualPairAllSourcePatch947
import XuGap.NativePairActualRawMarginalRN947
namespace XuGap.NativeGWActualPairRawHistorySourcePatch947
noncomputable section
set_option maxHeartbeats 5000000
set_option synthInstance.maxHeartbeats 2000000
open scoped Matrix BigOperators InnerProductSpace
open XuGap.NativeGWActualSampleSpan947 XuGap.NativeGWActualInterpUpper947
open XuGap.NativeGWActualInterpolatedRank947
open XuGap.NativeGWFieldChirality947 XuGap.NativeGWOCCBinding947 XuGap.NativeGWMatrixProjection947
open XuGap.NativeActualEucFieldCore947 XuGap.NativeReflectedGrid947 XuGap.NativeReflectedTransportedBand947
open XuGap.NativeActualBandFieldApply947
open XuGap.ActualNativeQColor XuGap.ActualNativeSpinColorLift XuGap.ActualNativePhysicalSignComparator
open XuGap.ActualNativeTorusWeight XuGap.ActualMagneticSignedPaths XuGap.ActualNativePhysicalSignPath
open XuGap.ActualNativePhysicalSignMatrix XuGap.ActualNativeHalfOverlapComparator XuGap.ActualNativeOccupiedComparison
open MeasureTheory
open XuGap.NativeGWActualRank4Sources947 XuGap.NativeGWActualPairFloorMarginPatch947
open XuGap.NativeGWActualPairedKernel947 XuGap.NativeGWActualAntiunitary947
open XuGap.NativePairProfileRead947 XuGap.NativePairSafeMargin947
open XuGap.ActualNativePhysicalSignJ XuGap.ActualNativeQuaternionicMatrix
open XuGap.ActualU2QuaternionicBasis

open XuGap.NativeGWActualPairRankSourcePatch947
open XuGap.ActualNativeQuaternionicGraph XuGap.ActualMagneticGraphBound
open XuGap.ActualMagneticGraphProjector XuGap.ActualNativePhysicalSignSize
open XuGap.ActualNativeBandSignHaar

open XuGap.NativeGWActualPairGraphSourcePatch947
open XuGap.NativeGWActualProjectedSampleCap947

open XuGap.NativeGWActualPairAllSourcePatch947 XuGap.NativePairActualRawMarginalRN947

/-- The actual compensated finite raw history measure per profile is
nonnegative and finite by the original all-rank word and normalized
auxiliary-history source. Its SAME measurable terminal read gives the
density K. The exact RN identity supplies integrability and positivity,
and the physical total equals its true raw measure mass. Together with
the actual stationary graph, sample rank and reduced point estimates,
this yields the fixed roster lower bound on the raw totals without
assuming a sign of any individual stationary term or a measurable
kernel frame. Actual source laws and full marked coefficient identity
remain explicit. -/
theorem actual_terminal_raw_history_source_patch_roster {X Ω I P Q:Type*} [MeasurableSpace X] [MeasurableSpace Ω] [Fintype I]
    [Fintype P] [DecidableEq P] [Fintype Q] [DecidableEq Q]
    (μ:Measure X) [IsFiniteMeasure μ] (A:Set X) (hA:MeasurableSet A)
    (n:ℕ) [NeZero n] (k:ℕ) (F:X→Matrix (FullIndex n) (FullIndex n) ℂ)
    (Cs Cr Cd w0 ε:ℝ) (hs0:0≤Cs) (hr0:0≤Cr) (hd0:0≤Cd) (w0p:0<w0)
    (hGraph:∀ U∈A,Nonempty (ActualOccupiedGraphSourceAt n (F U)))
    (hSource:∀ U∈A,Nonempty (ActualRank4SourceAt n k P Q (F U)))
    (hCapSource:∀ U∈A,Nonempty (ActualProjectedCapSourceAt n (F U) Cs Cr Cd))
    (f g:I→Grid n→ℝ) (hf:∀ i x,0≤f i x) (hg:∀ i x,0≤g i x)
    (hcover:∀ x y:Grid n,
      (∃ j:Fin 4,safeMargin (16*(Cs+Cd*Cr))/2≤((min ((y-x) j).val (n-((y-x) j).val):ℕ):ℝ)/n) →
      (∀ j:Fin 4,((min ((y-x) j).val (n-((y-x) j).val):ℕ):ℝ)/n≤1/2-safeMargin (16*(Cs+Cd*Cr))/2) →
      1≤∑ i,f i x*g i y)
    (h2:2≤safeMargin (16*(Cs+Cd*Cr))*n)
    (raw:I→Measure Ω) (hfinite:∀ i,IsFiniteMeasure (raw i))
    (terminal:Ω→X) (hterminal:Measurable terminal)
    (hAC:∀ i,(raw i).map terminal ≪ μ)
    (K:I→X→ℝ)
    (hDensity:∀ i,K i =ᵐ[μ] fun U=>(((raw i).map terminal).rnDeriv μ U).toReal)
    (hmarked:∀ U∈A,∀ u v:PiLp 2 (fun _:Grid n=>ActualNativeQColor.SC),
      GoodPairs (@nativeJ n _) (kernel n (F U))
        [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
         (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))] →
      ∃ w:ℝ,∃ e:I→ℝ,w0≤w ∧
        (∀ i,K i U=w*((profilePairRead u v (f i) (g i)).re+e i)) ∧
        (∀ i,|e i|≤ε))
    (hsmall:(Fintype.card I:ℝ)*ε≤1/2):
    w0*μ.real A≤∑ i,(raw i).real Set.univ:=by
  obtain ⟨hInt,hNon,hTotal⟩:=actual_raw_terminal_marginal μ raw hfinite terminal hterminal hAC K hDensity
  calc
    _≤∑ i,∫ U,K i U ∂μ:=actual_terminal_all_source_patch_roster
      μ A hA n k F Cs Cr Cd w0 ε hs0 hr0 hd0 w0p
      hGraph hSource hCapSource f g hf hg hcover h2 K hInt hNon hmarked hsmall
    _=∑ i,(raw i).real Set.univ:=Finset.sum_congr rfl (fun i _=>hTotal i)

end
end XuGap.NativeGWActualPairRawHistorySourcePatch947
#print axioms XuGap.NativeGWActualPairRawHistorySourcePatch947.actual_terminal_raw_history_source_patch_roster

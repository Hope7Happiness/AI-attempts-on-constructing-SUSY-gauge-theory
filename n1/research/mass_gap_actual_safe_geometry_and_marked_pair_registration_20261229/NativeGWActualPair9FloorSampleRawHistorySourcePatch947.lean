import XuGap.NativeGWActualPairRawHistorySourcePatch947
import XuGap.NativePairBand7LiteralSampleBinder947
import XuGap.NativePair9MeasuredFloor947
import Mathlib.MeasureTheory.Measure.OpenPos
namespace XuGap.NativeGWActualPair9FloorSampleRawHistorySourcePatch947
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

open XuGap.NativeGWActualPairRawHistorySourcePatch947
open XuGap.NativePair9ActualMarkedBinder947 XuGap.NativePairContinuumTraceBound947
open XuGap.NativePairBand7LiteralSampleBinder947 XuGap.NativePair9MeasuredFloor947

/-- The original full Pair(9) continuum formula, literal Band(7)
projected reference compression, common measured determinant/gauge
weight and finite fixed errors supply the actual marked row. Together
with the original graph, rank, projected sample cap, fixed real
profile coverage and raw history pushforward, this gives the finite
same-source raw total lower with no independent hmarked, hcap,
hRank, hF, hInt or hNon. Physical source laws remain named inputs. -/
theorem actual_terminal_pair9_floor_sample_raw_history_source_patch_roster {X Ω I P Q:Type*} [TopologicalSpace X] [MeasurableSpace X] [MeasurableSpace Ω] [Fintype I]
    [Fintype P] [DecidableEq P] [Fintype Q] [DecidableEq Q]
    (μ:Measure X) [IsFiniteMeasure μ] [Measure.IsOpenPosMeasure μ] (A:Set X) (hA:MeasurableSet A)
    (hAopen:IsOpen A) (hAne:A.Nonempty)
    (n:ℕ) [NeZero n] (k:ℕ) (F:X→Matrix (FullIndex n) (FullIndex n) ℂ)
    (Cs Cr Cd ε:ℝ) (hs0:0≤Cs) (hr0:0≤Cr) (hd0:0≤Cd)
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
    (Hf Hg:I→Matrix (Fin 4) (Fin 4) ℂ)
    (Gweight Aweight:X→ℝ) (a₀ h δ M₀ εPair Ms δs δr C x c:ℝ)
    (ha₀:0<a₀) (hh:0<h) (hc:0<c)
    (hδ:0≤δ) (hM:0≤M₀) (hBoundF:∀ i a b,‖Hf i a b‖≤M₀)
    (hfBound:∀ i x,‖(f i x:ℂ)‖≤M₀) (hgBound:∀ i x,‖(g i x:ℂ)‖≤M₀)
    (hGfloor:∀ U∈A,Real.exp (-C*(1+x)*(n:ℝ)^4)≤Gweight U)
    (hAfloor:∀ U∈A,(c/(n:ℝ))^(6*n^4-4)≤Aweight U)
    (hPair:∀ U∈A,∃ e:I→ℝ,
      (∀ i,K i U=pair9MeasuredWeight (Gweight U) (Aweight U) a₀ h*
        ((continuumPairPolar (Hf i) (Hg i)).re+e i)) ∧
      (∀ i,|e i|≤εPair))
    (hBand:∀ U∈A,Nonempty (ActualBand7SampleAt n (F U) I f g Hf Hg Ms δs δr))
    (hBandErr:M₀*(δs+Ms*δs)+δr≤δ)
    (hError:εPair+24*δ*M₀≤ε)
    (hsmall:(Fintype.card I:ℝ)*ε≤1/2):
    0<pair9WeightFloor C x n c a₀ h*μ.real A ∧
      pair9WeightFloor C x n c a₀ h*μ.real A≤∑ i,(raw i).real Set.univ:=by
  let w0:=pair9WeightFloor C x n c a₀ h
  have w0p:0<w0:=pair9_weight_floor_pos C x n c a₀ h hc ha₀ hh
  have hWeight:∀ U∈A,w0≤pair9MeasuredWeight (Gweight U) (Aweight U) a₀ h:=by
    intro U hU
    exact pair9_weight_floor_le C x n c a₀ h (Gweight U) (Aweight U) hc ha₀ hh
      (hGfloor U hU) (hAfloor U hU)
  have hMarked:=actual_pair9_hmarked_from_samples A n F f g K Hf Hg
    Gweight Aweight a₀ h w0 δ M₀ εPair ε Ms δs δr hδ hM hfBound hgBound hBoundF
    hWeight hPair hBand hBandErr hError
  have hPatch:0<μ.real A:=ENNReal.toReal_pos (hAopen.measure_ne_zero μ hAne) (measure_ne_top μ A)
  refine ⟨mul_pos w0p hPatch,?_⟩
  exact actual_terminal_raw_history_source_patch_roster μ A hA n k F
    Cs Cr Cd w0 ε hs0 hr0 hd0 w0p hGraph hSource hCapSource f g hf hg hcover h2
    raw hfinite terminal hterminal hAC K hDensity hMarked hsmall

end
end XuGap.NativeGWActualPair9FloorSampleRawHistorySourcePatch947
#print axioms XuGap.NativeGWActualPair9FloorSampleRawHistorySourcePatch947.actual_terminal_pair9_floor_sample_raw_history_source_patch_roster

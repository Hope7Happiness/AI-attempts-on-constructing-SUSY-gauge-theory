import XuGap.NativeGWActualPairRankSourcePatch947
import XuGap.ActualNativeQuaternionicGraph
import XuGap.ActualNativePhysicalSignSize
namespace XuGap.NativeGWActualPairGraphSourcePatch947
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
open XuGap.ActualNativeBandSignHaar XuGap.ActualNativePhysicalSignDefect
open XuGap.ActualMagneticGraphClosure

/-- Literal stationary graph certificate of the SAME occupied F. The
matrix reality and small weighted row/column norms are original H,C0
data; F itself has no separately assumed charge-conjugation reality. -/
structure ActualOccupiedGraphSourceAt (n:ℕ) [NeZero n]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ) where
  H:Matrix (FullIndex n) (FullIndex n) ℂ
  C0:Matrix (FullIndex n) (FullIndex n) ℂ
  hH:jReal (jMatrix n) H
  hC:jReal (jMatrix n) C0
  b:ℝ
  hb0:0≤b
  hb1:b<1
  hCr:rowBound (fullWeight n) C0 b
  hCc:colBound (fullWeight n) C0 b
  hGraph:F=graphF H C0

theorem ActualOccupiedGraphSourceAt.reality {n:ℕ} [NeZero n]
    {F:Matrix (FullIndex n) (FullIndex n) ℂ}
    (S:ActualOccupiedGraphSourceAt n F):jReal (jMatrix n) F:=by
  rw [S.hGraph]
  exact graphF_jReal (fullWeight n)
    (fun i j=>torusWeight_ge n nativeRate nativeRate_nonneg i.1 j.1)
    (fun i=>torusWeight_diagonal n nativeRate i.1)
    (fun i j k=>torusWeight_triangle n nativeRate nativeRate_nonneg i.1 j.1 k.1)
    (fun i j=>torusWeight_symm n nativeRate i.1 j.1)
    (jMatrix n) S.H S.C0 (nativeJ_transpose n) S.hH S.hC
    S.b S.hb0 S.hb1 S.hCr S.hCc

/-- Both exact finite rank and quaternionic reality of the same F are
derived in the fixed terminal patch from their original actual source
certificates. The physical marginal, cap and common marked source
callback remain the original ones. -/
theorem actual_terminal_graph_rank_source_patch_roster {X I P Q:Type*} [MeasurableSpace X] [Fintype I]
    [Fintype P] [DecidableEq P] [Fintype Q] [DecidableEq Q]
    (μ:Measure X) [IsFiniteMeasure μ] (A:Set X) (hA:MeasurableSet A)
    (n:ℕ) [NeZero n] (k:ℕ) (F:X→Matrix (FullIndex n) (FullIndex n) ℂ)
    (C w0 ε:ℝ) (w0p:0<w0)
    (hGraph:∀ U∈A,Nonempty (ActualOccupiedGraphSourceAt n (F U)))
    (hSource:∀ U∈A,Nonempty (ActualRank4SourceAt n k P Q (F U)))
    (hcap:∀ U∈A,∀ z∈kernel n (F U),‖z‖=1→∀ x:Grid n,‖(fieldHilbertEuc n).symm z x‖≤C*((n:ℝ)⁻¹)^2)
    (f g:I→Grid n→ℝ) (hf:∀ i x,0≤f i x) (hg:∀ i x,0≤g i x)
    (hcover:∀ x y:Grid n,
      (∃ j:Fin 4,safeMargin C/2≤((min ((y-x) j).val (n-((y-x) j).val):ℕ):ℝ)/n) →
      (∀ j:Fin 4,((min ((y-x) j).val (n-((y-x) j).val):ℕ):ℝ)/n≤1/2-safeMargin C/2) →
      1≤∑ i,f i x*g i y)
    (h2:2≤safeMargin C*n)
    (K:I→X→ℝ) (hInt:∀ i,Integrable (K i) μ)
    (hNon:∀ᵐ U ∂μ,∀ i,0≤K i U)
    (hmarked:∀ U∈A,∀ u v:PiLp 2 (fun _:Grid n=>ActualNativeQColor.SC),
      GoodPairs (@nativeJ n _) (kernel n (F U))
        [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
         (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))] →
      ∃ w:ℝ,∃ e:I→ℝ,w0≤w ∧
        (∀ i,K i U=w*((profilePairRead u v (f i) (g i)).re+e i)) ∧
        (∀ i,|e i|≤ε))
    (hsmall:(Fintype.card I:ℝ)*ε≤1/2):
    w0*μ.real A≤∑ i,∫ U,K i U ∂μ:=by
  have hF:∀ U∈A,jReal (jMatrix n) (F U):=by
    intro U hu
    obtain ⟨S⟩:=hGraph U hu
    exact S.reality
  exact actual_terminal_rank_source_patch_roster μ A hA n k F C w0 ε w0p
    hF hSource hcap f g hf hg hcover h2 K hInt hNon hmarked hsmall

end
end XuGap.NativeGWActualPairGraphSourcePatch947
#print axioms XuGap.NativeGWActualPairGraphSourcePatch947.ActualOccupiedGraphSourceAt.reality
#print axioms XuGap.NativeGWActualPairGraphSourcePatch947.actual_terminal_graph_rank_source_patch_roster

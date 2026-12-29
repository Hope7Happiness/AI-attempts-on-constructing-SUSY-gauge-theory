import XuGap.NativeGWActualPairGraphSourcePatch947
import XuGap.NativeGWActualProjectedSampleCap947
namespace XuGap.NativeGWActualPairAllSourcePatch947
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

/-- Literal same-F projected samples. The constants are fixed uniformly
over the actual terminal patch before the fixed profile roster. The
kernel point cap is NOT an additional field. -/
structure ActualProjectedCapSourceAt (n:ℕ) [NeZero n]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ) (Cs Cr Cd:ℝ) where
  s:Fin 4→Euc (FullIndex n)
  v:Fin 4→kernel n F
  ε:ℝ
  hε:0≤ε
  hε1:ε≤1
  hsmall:(4:ℝ)*ε≤1/2
  hGram:∀ p q,‖(if p=q then (1:ℂ) else 0)-⟪v p,v q⟫_ℂ‖≤ε
  hCompl:∀ p,s p-(v p:Euc (FullIndex n))∈(kernel n F)ᗮ
  hSmooth:∀ p x,‖actualSiteRead n x (s p)‖≤Cs*((n:ℝ)⁻¹)^2
  hRes:∀ p,‖Matrix.toEuclideanLin (occupiedHalfOverlap n F) (s p)‖≤Cr*((n:ℝ)⁻¹)^2
  hReduced:∀ u∈(kernel n F)ᗮ,∀ x:Grid n,
    ‖actualSiteRead n x u‖≤Cd*‖Matrix.toEuclideanLin (occupiedHalfOverlap n F) u‖

theorem ActualProjectedCapSourceAt.cap {n:ℕ} [NeZero n]
    {F:Matrix (FullIndex n) (FullIndex n) ℂ} {Cs Cr Cd:ℝ}
    (S:ActualProjectedCapSourceAt n F Cs Cr Cd)
    (hrank:Module.finrank ℂ (kernel n F)=4)
    (hs0:0≤Cs) (hr0:0≤Cr) (hd0:0≤Cd):
    ∀ z∈kernel n F,‖z‖=1→∀ x:Grid n,
      ‖(fieldHilbertEuc n).symm z x‖≤(16*(Cs+Cd*Cr))*((n:ℝ)⁻¹)^2:=
  actual_kernel_cap_from_projected_samples n F hrank S.s S.v Cs Cr Cd S.ε
    hs0 hr0 hd0 S.hε S.hε1 S.hsmall S.hGram S.hCompl S.hSmooth S.hRes S.hReduced

/-- All three exact same-F finite facts (actual charge reality, rank four,
sharp mesh cap up to a fixed constant) derived from original stationary,
band/interpolation and projected-reference source data. The genuine
marked marginal source and fixed real geometric coverage remain the
original explicit physical inputs. This does not prove the underlying
analytic source estimates or common selected ξ by itself. -/
theorem actual_terminal_all_source_patch_roster {X I P Q:Type*} [MeasurableSpace X] [Fintype I]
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
  let C:=16*(Cs+Cd*Cr)
  have hcap:∀ U∈A,∀ z∈kernel n (F U),‖z‖=1→∀ x:Grid n,
      ‖(fieldHilbertEuc n).symm z x‖≤C*((n:ℝ)⁻¹)^2:=by
    intro U hu
    obtain ⟨R⟩:=hSource U hu
    obtain ⟨T⟩:=hCapSource U hu
    exact T.cap R.rank4 hs0 hr0 hd0
  exact actual_terminal_graph_rank_source_patch_roster μ A hA n k F C w0 ε w0p
    hGraph hSource hcap f g hf hg hcover h2 K hInt hNon hmarked hsmall

end
end XuGap.NativeGWActualPairAllSourcePatch947
#print axioms XuGap.NativeGWActualPairAllSourcePatch947.ActualProjectedCapSourceAt.cap
#print axioms XuGap.NativeGWActualPairAllSourcePatch947.actual_terminal_all_source_patch_roster

import XuGap.NativeGWActualRank4Sources947
import XuGap.NativeGWActualPairFloorMarginPatch947
namespace XuGap.NativeGWActualPairRankSourcePatch947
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

/-- The exact original same-F rank source at one terminal field. These are
the literal reference/perturbed matrices, six/two sampled chiral rows,
full upper and opposite-floor estimates, and actual occupied errors of
the already checked rank theorem; no independent kernel rank field. -/
structure ActualRank4SourceAt (n:ℕ) [NeZero n] (k:ℕ)
    (I J:Type*) [Fintype I] [DecidableEq I] [Fintype J] [DecidableEq J]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ) where
  V0:ActualNativeTorusWeight.Site n → ActualMagneticSignedPaths.Step → ActualNativePhysicalSignPath.ColorMat
  V:ActualNativeTorusWeight.Site n → ActualMagneticSignedPaths.Step → ActualNativePhysicalSignPath.ColorMat
  hV0:∀ x a,‖(colorLift (V0 x a):FieldOp)‖≤1
  hF:F.IsHermitian
  hFF:F*F=F
  a:ℝ
  c:ℝ
  e:ℝ
  d:ℝ
  cOpp:ℝ
  ε:ℝ
  aP:ℝ
  aQ:ℝ
  hc:0≤c
  hc1:c<1
  hcOpp:0<cOpp
  he:0≤e
  hd:0≤d
  hgap1:a+e<c
  hε:0≤ε
  hε1:ε≤1
  haP:0≤aP
  haQ:0≤aQ
  vP:I→PiLp 2 (fun _:Grid n=>ActualNativeQColor.SC)
  vQ:J→PiLp 2 (fun _:Grid n=>ActualNativeQColor.SC)
  hcardP:Fintype.card I=6
  hcardQ:Fintype.card J=2
  hsmallP:(Fintype.card I:ℝ)*ε≤1/2
  hsmallQ:(Fintype.card J:ℝ)*ε≤1/2
  hsmallAP:4*(Fintype.card I:ℝ)*aP≤a
  hsmallAQ:4*(Fintype.card J:ℝ)*aQ≤a
  hChP:∀ p x,gammaColor (vP p x)=vP p x
  hChQ:∀ p x,gammaColor (vQ p x)= -vQ p x
  hGramP:∀ p q,‖(if p=q then (1:ℂ) else 0)-⟪vP p,vP q⟫_ℂ‖≤ε
  hGramQ:∀ p q,‖(if p=q then (1:ℂ) else 0)-⟪vQ p,vQ q⟫_ℂ‖≤ε
  hResP:∀ p,∑ x:Grid n,‖nativeTransportedApply k (fun r y=>matrixOrderTransport n V0 y r) (fun x=>vP p x) x‖^2≤aP^2
  hResQ:∀ p,∑ x:Grid n,‖nativeTransportedApply k (fun r y=>matrixOrderTransport n V0 y r) (fun x=>vQ p x) x‖^2≤aQ^2
  hUpperP:∀ W:Submodule ℂ (actualPlus n),(∀ u∈W,‖Matrix.toEuclideanLin (bandMatrix n k V0) (u:Euc (FullIndex n))‖≤(c+e)*‖u‖)→Module.finrank ℂ W≤6
  hUpperQ:∀ W:Submodule ℂ (actualPlus n)ᗮ,(∀ u∈W,‖Matrix.toEuclideanLin (bandMatrix n k V0) (u:Euc (FullIndex n))‖≤(c+e)*‖u‖)→Module.finrank ℂ W≤2
  hOpp:∀ u:(actualPlus n)ᗮ,(cOpp+d)*‖u‖≤‖Matrix.toEuclideanLin (bandMatrix n k V) (u:Euc (FullIndex n))‖
  hError0:∀ v:FullIndex n→ℂ,∑ i,‖(occupiedHalfOverlap n F-bandMatrix n k V0).mulVec v i‖^2≤e^2*∑ i,‖v i‖^2
  hError:∀ v:FullIndex n→ℂ,∑ i,‖(occupiedHalfOverlap n F-bandMatrix n k V).mulVec v i‖^2≤d^2*∑ i,‖v i‖^2

theorem ActualRank4SourceAt.rank4 {n:ℕ} [NeZero n] {k:ℕ}
    {I J:Type*} [Fintype I] [DecidableEq I] [Fintype J] [DecidableEq J]
    {F:Matrix (FullIndex n) (FullIndex n) ℂ}
    (S:ActualRank4SourceAt n k I J F):
    Module.finrank ℂ (kernel n F)=4:=by
  exact actual_rank4_from_sample_interpolation n k
    S.V0 S.V S.hV0 F S.hF S.hFF S.a S.c S.e S.d S.cOpp S.ε S.aP S.aQ
    S.hc S.hc1 S.hcOpp S.he S.hd S.hgap1 S.hε S.hε1 S.haP S.haQ
    S.vP S.vQ S.hcardP S.hcardQ S.hsmallP S.hsmallQ S.hsmallAP S.hsmallAQ
    S.hChP S.hChQ S.hGramP S.hGramQ S.hResP S.hResQ
    S.hUpperP S.hUpperQ S.hOpp S.hError0 S.hError

/-- No measurable auxiliary frame is needed: the literal same-F source
certificates supply rank pointwise in the actual patch. All physical
point cap, marked marginal and fixed chart coverage premises are those
of the original source, unchanged. -/
theorem actual_terminal_rank_source_patch_roster {X I P Q:Type*} [MeasurableSpace X] [Fintype I]
    [Fintype P] [DecidableEq P] [Fintype Q] [DecidableEq Q]
    (μ:Measure X) [IsFiniteMeasure μ] (A:Set X) (hA:MeasurableSet A)
    (n:ℕ) [NeZero n] (k:ℕ) (F:X→Matrix (FullIndex n) (FullIndex n) ℂ)
    (C w0 ε:ℝ) (w0p:0<w0)
    (hF:∀ U∈A,jReal (jMatrix n) (F U))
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
  have hRank:∀ U∈A,Module.finrank ℂ (kernel n (F U))=4:=by
    intro U hU
    obtain ⟨S⟩:=hSource U hU
    exact S.rank4
  exact actual_terminal_floor_margin_patch_roster μ A hA n F C w0 ε w0p
    hF hRank hcap f g hf hg hcover h2 K hInt hNon hmarked hsmall

end
end XuGap.NativeGWActualPairRankSourcePatch947
#print axioms XuGap.NativeGWActualPairRankSourcePatch947.ActualRank4SourceAt.rank4
#print axioms XuGap.NativeGWActualPairRankSourcePatch947.actual_terminal_rank_source_patch_roster

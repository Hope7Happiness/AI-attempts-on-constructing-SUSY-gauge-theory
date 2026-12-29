import XuGap.NativeGWActualPairFixedMarginPatch947
import XuGap.NativePairSafeRealGeometry947
namespace XuGap.NativeGWActualPairFloorMarginPatch947
noncomputable section
open scoped BigOperators Matrix InnerProductSpace
set_option maxHeartbeats 2000000
set_option synthInstance.maxHeartbeats 1000000
open MeasureTheory
open XuGap.NativeGWActualPairFixedMarginPatch947
open XuGap.NativePairSafeRealGeometry947
open XuGap.NativePairSafeMargin947
open XuGap.NativeGWActualPairedKernel947 XuGap.NativeGWActualAntiunitary947
open XuGap.NativeActualEucFieldCore947 XuGap.NativePairProfileRead947
open XuGap.NativeReflectedGrid947 XuGap.ActualNativeQColor
open XuGap.NativeGWMatrixProjection947 XuGap.ActualNativePhysicalSignMatrix
open XuGap.ActualNativePhysicalSignJ XuGap.ActualNativeQuaternionicMatrix
open XuGap.ActualU2QuaternionicBasis

/-- Actual same-F terminal patch, with the original marked coefficient
identity and scalar/error controls still explicit. The pointwise frame
need not be selected measurably; only the genuine marginal K is integrated. -/
theorem actual_terminal_floor_margin_patch_roster {X I:Type*} [MeasurableSpace X] [Fintype I]
    (μ:Measure X) [IsFiniteMeasure μ] (A:Set X) (hA:MeasurableSet A)
    (n:ℕ) [NeZero n] (F:X→Matrix (FullIndex n) (FullIndex n) ℂ)
    (C w0 ε:ℝ) (w0p:0<w0)
    (hF:∀ U∈A,jReal (jMatrix n) (F U))
    (hRank:∀ U∈A,Module.finrank ℂ (kernel n (F U))=4)
    (hcap:∀ U∈A,∀ z∈kernel n (F U),‖z‖=1→∀ x:Grid n,‖(fieldHilbertEuc n).symm z x‖≤C*((n:ℝ)⁻¹)^2)
    (f g:I→Grid n→ℝ) (hf:∀ i x,0≤f i x) (hg:∀ i x,0≤g i x)
    (hcover:∀ x y:Grid n,
      (∃ j:Fin 4,safeMargin C/2≤((min ((y-x) j).val (n-((y-x) j).val):ℕ):ℝ)/n) →
      (∀ j:Fin 4,((min ((y-x) j).val (n-((y-x) j).val):ℕ):ℝ)/n≤1/2-safeMargin C/2) →
      1≤∑ i,f i x*g i y)
    (h2:2≤safeMargin C*n)
    (K:I→X→ℝ) (hInt:∀ i,Integrable (K i) μ)
    (hNon:∀ᵐ U ∂μ,∀ i,0≤K i U)
    (hmarked:∀ U∈A,∀ u v:PiLp 2 (fun _:Grid n=>SC),
      GoodPairs (@nativeJ n _) (kernel n (F U))
        [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
         (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))] →
      ∃ w:ℝ,∃ e:I→ℝ,w0≤w ∧
        (∀ i,K i U=w*((profilePairRead u v (f i) (g i)).re+e i)) ∧
        (∀ i,|e i|≤ε))
    (hsmall:(Fintype.card I:ℝ)*ε≤1/2):
    w0*μ.real A≤∑ i,∫ U,K i U ∂μ:=by
  let r:=Nat.floor (safeMargin C*(n:ℝ))
  have hreal:0<(n:ℝ):=Nat.cast_pos.mpr (NeZero.pos n)
  have hr:(r:ℝ)≤safeMargin C*n:=
    (floor_margin n (safeMargin C) (safeMargin_pos C).le h2).2
  have hc:∀ x y,XuGap.NativePairTorusCount947.safePair n r x y=true→1≤∑ i,f i x*g i y:=by
    intro x y hs
    obtain ⟨hnear,hhalf⟩:=safePair_real_clearance n (safeMargin C) hreal
      (safeMargin_pos C).le h2 x y hs
    exact hcover x y hnear hhalf
  exact actual_terminal_fixed_margin_patch_roster μ A hA n r F C w0 ε w0p
    hF hRank hcap f g hf hg hc hr h2 K hInt hNon hmarked hsmall

end
end XuGap.NativeGWActualPairFloorMarginPatch947
#print axioms XuGap.NativeGWActualPairFloorMarginPatch947.actual_terminal_floor_margin_patch_roster

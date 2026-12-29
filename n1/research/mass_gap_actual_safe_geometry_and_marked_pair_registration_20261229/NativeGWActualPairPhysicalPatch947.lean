import XuGap.NativeGWActualPairTerminalPatch947
import XuGap.NativePairSafeLoss947
namespace XuGap.NativeGWActualPairPhysicalPatch947
noncomputable section
open scoped BigOperators Matrix InnerProductSpace
set_option maxHeartbeats 2000000
set_option synthInstance.maxHeartbeats 1000000
open MeasureTheory
open XuGap.NativeGWActualPairTerminalPatch947
open XuGap.NativeGWActualPairedKernel947 XuGap.NativeGWActualAntiunitary947
open XuGap.NativeActualEucFieldCore947 XuGap.NativePairProfileRead947
open XuGap.NativeReflectedGrid947 XuGap.ActualNativeQColor
open XuGap.NativeGWMatrixProjection947 XuGap.ActualNativePhysicalSignMatrix
open XuGap.ActualNativePhysicalSignJ XuGap.ActualNativeQuaternionicMatrix
open XuGap.ActualU2QuaternionicBasis

/-- Actual same-F terminal patch, with the original marked coefficient
identity and scalar/error controls still explicit. The pointwise frame
need not be selected measurably; only the genuine marginal K is integrated. -/
theorem actual_terminal_physical_patch_roster {X I:Type*} [MeasurableSpace X] [Fintype I]
    (μ:Measure X) [IsFiniteMeasure μ] (A:Set X) (hA:MeasurableSet A)
    (n r:ℕ) [NeZero n] (F:X→Matrix (FullIndex n) (FullIndex n) ℂ)
    (C δ w0 ε:ℝ) (w0p:0<w0)
    (hF:∀ U∈A,jReal (jMatrix n) (F U))
    (hRank:∀ U∈A,Module.finrank ℂ (kernel n (F U))=4)
    (hcap:∀ U∈A,∀ z∈kernel n (F U),‖z‖=1→∀ x:Grid n,‖(fieldHilbertEuc n).symm z x‖≤C*((n:ℝ)⁻¹)^2)
    (f g:I→Grid n→ℝ) (hf:∀ i x,0≤f i x) (hg:∀ i x,0≤g i x)
    (hcover:∀ x y,XuGap.NativePairTorusCount947.safePair n r x y=true→1≤∑ i,f i x*g i y)
    (hδ0:0≤δ) (hδ1:δ≤1) (hr:(r:ℝ)≤δ*n) (h2:2≤δ*n)
    (hloss:112*C^4*δ≤1/2)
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
  have hl : 4*C^4*((n:ℝ)⁻¹)^8*((n^4*((2*r)^4+4*(2*r+2)*n^3):ℕ):ℝ)≤1/2:=by
    push_cast
    exact XuGap.NativePairSafeLoss947.physical_safe_loss_bound n r C δ
      (Nat.cast_pos.mpr (NeZero.pos n)) (Nat.cast_nonneg r) hδ0 hδ1 hr h2 hloss
  exact actual_terminal_patch_roster μ A hA n r F C ((n:ℝ)⁻¹) w0 ε w0p
    hF hRank hcap f g hf hg hcover hl K hInt hNon hmarked hsmall

end
end XuGap.NativeGWActualPairPhysicalPatch947
#print axioms XuGap.NativeGWActualPairPhysicalPatch947.actual_terminal_physical_patch_roster

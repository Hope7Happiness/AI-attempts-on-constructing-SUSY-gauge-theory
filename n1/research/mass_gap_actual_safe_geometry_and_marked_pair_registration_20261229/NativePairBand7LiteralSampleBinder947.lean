import XuGap.NativePairBand7ActualSampleRead947
import XuGap.NativePair9ActualMarkedBinder947
namespace XuGap.NativePairBand7LiteralSampleBinder947
noncomputable section
set_option maxHeartbeats 4000000
set_option synthInstance.maxHeartbeats 2000000
open scoped Matrix BigOperators InnerProductSpace
open XuGap.NativePairBand7WeightedRead947 XuGap.NativePairBand7ActualSampleRead947
open XuGap.NativePair9ActualMarkedBinder947 XuGap.NativePairComplexTrace947
open XuGap.NativePairContinuumTraceBound947 XuGap.NativePairProfileRead947
open XuGap.NativeGWActualPairedKernel947 XuGap.NativeGWActualAntiunitary947
open XuGap.NativeActualEucFieldCore947 XuGap.NativeGWMatrixProjection947
open XuGap.NativeReflectedGrid947 XuGap.ActualNativeQColor
open XuGap.ActualNativePhysicalSignMatrix XuGap.ActualU2QuaternionicBasis

/-- Literal source data of original Band(7): actual projected paired
sample frame of same F, fixed smooth sampled reference S (already
scaled by n^-2 in the original raw Hilbert), and continuum profile
Riemann compression on the SAME S. There is no independent
weighted Gram estimate or separate frame-change assumption. -/
structure ActualBand7SampleAt (n:ℕ) [NeZero n]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ)
    (I:Type*) [Fintype I] (f g:I→Grid n→ℝ)
    (Hf Hg:I→Matrix (Fin 4) (Fin 4) ℂ) (M δs δr:ℝ) where
  u:Field (Grid n) SC
  v:Field (Grid n) SC
  S:Fin 4→Field (Grid n) SC
  hBase:GoodPairs (@nativeJ n _) (kernel n F)
    [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
     (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))]
  hNorm:∀ a,‖S a‖≤M
  hSample:∀ a,‖actualFieldSlots u v a-S a‖≤δs
  hRiemannF:∀ i a b,‖(∑ x,(f i x:ℂ)*⟪S a x,S b x⟫_ℂ)-Hf i a b‖≤δr
  hRiemannG:∀ i a b,‖(∑ x,(g i x:ℂ)*⟪S a x,S b x⟫_ℂ)-Hg i a b‖≤δr

def ActualBand7SampleAt.toRead {n:ℕ} [NeZero n]
    {F:Matrix (FullIndex n) (FullIndex n) ℂ}
    {I:Type*} [Fintype I] {f g:I→Grid n→ℝ}
    {Hf Hg:I→Matrix (Fin 4) (Fin 4) ℂ} {M δs δr δ B:ℝ}
    (A:ActualBand7SampleAt n F I f g Hf Hg M δs δr)
    (hB:0≤B) (hf:∀ i x,‖(f i x:ℂ)‖≤B) (hg:∀ i x,‖(g i x:ℂ)‖≤B)
    (hErr:B*(δs+M*δs)+δr≤δ):
    ActualBand7PairReadAt n F I f g Hf Hg δ B:=by
  refine ⟨A.u,A.v,A.hBase,?_,?_,?_⟩
  · intro i a b
    exact ((actual_band7_sample_read F A.u A.v A.hBase A.S
      (fun x=>(f i x:ℂ)) (Hf i) B M δs δr hB (hf i) A.hNorm A.hSample
      (A.hRiemannF i)).1 a b).trans hErr
  · intro i a b
    exact ((actual_band7_sample_read F A.u A.v A.hBase A.S
      (fun x=>(g i x:ℂ)) (Hg i) B M δs δr hB (hg i) A.hNorm A.hSample
      (A.hRiemannG i)).1 a b).trans hErr
  · intro i a b
    exact (actual_band7_sample_read F A.u A.v A.hBase A.S
      (fun x=>(g i x:ℂ)) (Hg i) B M δs δr hB (hg i) A.hNorm A.hSample
      (A.hRiemannG i)).2 a b

/-- The original same fixed profile roster full marked Pair(9) formula
now uses Band(7) actual sampled source itself. The original error and
positive measured G,A weight are unchanged. -/
theorem actual_pair9_hmarked_from_samples {X I:Type*} [Fintype I]
    (patch:Set X) (n:ℕ) [NeZero n]
    (F:X→Matrix (FullIndex n) (FullIndex n) ℂ)
    (f g:I→Grid n→ℝ) (K:I→X→ℝ)
    (Hf Hg:I→Matrix (Fin 4) (Fin 4) ℂ)
    (G A:X→ℝ) (a₀ h w0 δ B εPair ε M δs δr:ℝ)
    (hδ:0≤δ) (hB:0≤B)
    (hf:∀ i x,‖(f i x:ℂ)‖≤B) (hg:∀ i x,‖(g i x:ℂ)‖≤B)
    (hBoundF:∀ i a b,‖Hf i a b‖≤B)
    (hWeight:∀ U∈patch,w0≤pair9MeasuredWeight (G U) (A U) a₀ h)
    (hPair:∀ U∈patch,∃ e:I→ℝ,
      (∀ i,K i U=pair9MeasuredWeight (G U) (A U) a₀ h*
        ((continuumPairPolar (Hf i) (Hg i)).re+e i)) ∧
      (∀ i,|e i|≤εPair))
    (hSample:∀ U∈patch,Nonempty (ActualBand7SampleAt n (F U) I f g Hf Hg M δs δr))
    (hSampleErr:B*(δs+M*δs)+δr≤δ) (hError:εPair+24*δ*B≤ε):
    ∀ U∈patch,∀ u v:Field (Grid n) SC,
      GoodPairs (@nativeJ n _) (kernel n (F U))
        [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
         (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))] →
      ∃ w:ℝ,∃ e:I→ℝ,w0≤w ∧
        (∀ i,K i U=w*((profilePairRead u v (f i) (g i)).re+e i)) ∧
        (∀ i,|e i|≤ε):=by
  apply actual_pair9_hmarked_from_band7 patch n F f g K Hf Hg G A a₀ h w0 δ B εPair ε
    hδ hB hBoundF hWeight hPair _ hError
  intro U hU
  obtain ⟨S⟩:=hSample U hU
  exact ⟨S.toRead hB hf hg hSampleErr⟩
end
end XuGap.NativePairBand7LiteralSampleBinder947
#print axioms XuGap.NativePairBand7LiteralSampleBinder947.ActualBand7SampleAt.toRead
#print axioms XuGap.NativePairBand7LiteralSampleBinder947.actual_pair9_hmarked_from_samples

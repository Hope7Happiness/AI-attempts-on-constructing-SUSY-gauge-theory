import XuGap.NativePairContinuumTraceBound947
import XuGap.NativePairProfileRead947
import XuGap.NativePairBasisIndependence947
import XuGap.NativePairActualBasisChange947
namespace XuGap.NativePair9ActualMarkedBinder947
noncomputable section
set_option maxHeartbeats 4000000
set_option synthInstance.maxHeartbeats 2000000
open scoped Matrix BigOperators InnerProductSpace
open XuGap.NativePairContinuumTraceBound947
open XuGap.NativePairProfileRead947 XuGap.NativePairComplexTrace947
open XuGap.NativePairBasisIndependence947 XuGap.NativePairActualBasisChange947
open XuGap.NativeGWActualPairedKernel947 XuGap.NativeGWActualAntiunitary947
open XuGap.NativeActualEucFieldCore947 XuGap.NativeGWMatrixProjection947
open XuGap.NativeReflectedGrid947 XuGap.ActualNativeQColor
open XuGap.ActualNativePhysicalSignMatrix XuGap.ActualU2QuaternionicBasis

/-- The original actual Band(7) reference frame at one held terminal
field: the literal paired projected smooth sample frame, fixed continuum
profile compressions, and actual grid entry closeness. Same-subspace
orthonormal comparison gives one simultaneous unitary W for every
profile; that comparison is not a new marked coefficient. -/
structure ActualBand7PairReadAt (n:ℕ) [NeZero n]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ)
    (I:Type*) [Fintype I] (f g:I→Grid n→ℝ)
    (Hf Hg:I→Matrix (Fin 4) (Fin 4) ℂ) (δ M₀:ℝ) where
  u0:PiLp 2 (fun _:Grid n=>SC)
  v0:PiLp 2 (fun _:Grid n=>SC)
  hBase:GoodPairs (@nativeJ n _) (kernel n F)
    [(fieldHilbertEuc n u0,-nativeJ (fieldHilbertEuc n u0)),
     (fieldHilbertEuc n v0,-nativeJ (fieldHilbertEuc n v0))]
  hCloseF:∀ i a b,‖weightedSiteGram u0 v0 (fun x=>(f i x:ℂ)) a b-Hf i a b‖≤δ
  hCloseG:∀ i a b,‖weightedSiteGram u0 v0 (fun x=>(g i x:ℂ)) a b-Hg i a b‖≤δ
  hBoundG:∀ i a b,‖weightedSiteGram u0 v0 (fun x=>(g i x:ℂ)) a b‖≤M₀

theorem ActualBand7PairReadAt.read_error {n:ℕ} [NeZero n]
    {F:Matrix (FullIndex n) (FullIndex n) ℂ}
    {I:Type*} [Fintype I] {f g:I→Grid n→ℝ}
    {Hf Hg:I→Matrix (Fin 4) (Fin 4) ℂ} {δ M₀:ℝ}
    (S:ActualBand7PairReadAt n F I f g Hf Hg δ M₀)
    (hδ:0≤δ) (hM:0≤M₀) (hBoundF:∀ i a b,‖Hf i a b‖≤M₀)
    (u v:PiLp 2 (fun _:Grid n=>SC))
    (hp:GoodPairs (@nativeJ n _) (kernel n F)
      [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
       (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))])
    (i:I):
    |(profilePairRead u v (f i) (g i)).re-(continuumPairPolar (Hf i) (Hg i)).re|≤24*δ*M₀:=by
  obtain ⟨W,hW,hWfg⟩:=actual_goodPairs_weighted_change n F S.u0 S.v0 u v S.hBase hp
  have hWf (i:I):=hWfg (fun x=>(f i x:ℂ))
  have hWg (i:I):=hWfg (fun x=>(g i x:ℂ))
  let B:=weightedSiteGram S.u0 S.v0 (fun x=>(f i x:ℂ))
  let C:=weightedSiteGram S.u0 S.v0 (fun x=>(g i x:ℂ))
  have he:profilePairRead u v (f i) (g i)=continuumPairPolar B C:=by
    simpa only [profilePairRead,hWf i,hWg i,continuumPairPolar,halfTrace,B,C] using
      (pair_trace_basis_independent W B C hW)
  rw [he]
  have h:=continuum_pair_entry_diff_bound B C (Hf i) (Hg i) δ δ M₀ M₀
    hδ hδ hM hM (S.hCloseF i) (S.hCloseG i) (hBoundF i) (S.hBoundG i)
  calc
    _≤‖continuumPairPolar B C-continuumPairPolar (Hf i) (Hg i)‖:=by
      rw [←Complex.sub_re]
      exact Complex.abs_re_le_norm _
    _≤12*(δ*M₀+M₀*δ):=h
    _=24*δ*M₀:=by ring

/-- Literal common measured scalar factor of original Pair(9).
G is the compensated gauge/stationary factor outside the regular
exponent and A is the positive Band(9) occupied determinant. -/
def pair9MeasuredWeight (G A a₀ h:ℝ):ℝ:=G*A*a₀^8*(h⁻¹)^4

/-- The ACTUAL original Pair(9) continuum formula and ACTUAL Band(7)
grid compression data imply the all-frame marked callback used by the
raw-history terminal patch. One common measured weight, fixed profile
roster, and a sum of only the two original error budgets. No independent
measurable frame choice or assumed final hmarked. -/
theorem actual_pair9_hmarked_from_band7 {X I:Type*} [Fintype I]
    (patch:Set X) (n:ℕ) [NeZero n]
    (F:X→Matrix (FullIndex n) (FullIndex n) ℂ)
    (f g:I→Grid n→ℝ) (K:I→X→ℝ)
    (Hf Hg:I→Matrix (Fin 4) (Fin 4) ℂ)
    (G A:X→ℝ) (a₀ h w0 δ M₀ εPair ε:ℝ)
    (hδ:0≤δ) (hM:0≤M₀) (hBoundF:∀ i a b,‖Hf i a b‖≤M₀)
    (hWeight:∀ U∈patch,w0≤pair9MeasuredWeight (G U) (A U) a₀ h)
    (hPair:∀ U∈patch,∃ e:I→ℝ,
      (∀ i,K i U=pair9MeasuredWeight (G U) (A U) a₀ h*
        ((continuumPairPolar (Hf i) (Hg i)).re+e i)) ∧
      (∀ i,|e i|≤εPair))
    (hBand:∀ U∈patch,Nonempty (ActualBand7PairReadAt n (F U) I f g Hf Hg δ M₀))
    (hError:εPair+24*δ*M₀≤ε):
    ∀ U∈patch,∀ u v:PiLp 2 (fun _:Grid n=>SC),
      GoodPairs (@nativeJ n _) (kernel n (F U))
        [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
         (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))] →
      ∃ w:ℝ,∃ e:I→ℝ,w0≤w ∧
        (∀ i,K i U=w*((profilePairRead u v (f i) (g i)).re+e i)) ∧
        (∀ i,|e i|≤ε):=by
  intro U hU u v hp
  obtain ⟨S⟩:=hBand U hU
  obtain ⟨e,hK,he⟩:=hPair U hU
  refine ⟨pair9MeasuredWeight (G U) (A U) a₀ h,
    fun i=>e i+((continuumPairPolar (Hf i) (Hg i)).re-
      (profilePairRead u v (f i) (g i)).re),hWeight U hU,?_,?_⟩
  · intro i
    rw [hK i]
    ring
  · intro i
    have hRead:=S.read_error hδ hM hBoundF u v hp i
    calc
      _≤|e i|+|(continuumPairPolar (Hf i) (Hg i)).re-
        (profilePairRead u v (f i) (g i)).re|:=abs_add_le _ _
      _≤εPair+24*δ*M₀:=add_le_add (he i) (by simpa only [abs_sub_comm] using hRead)
      _≤ε:=hError
end
end XuGap.NativePair9ActualMarkedBinder947
#print axioms XuGap.NativePair9ActualMarkedBinder947.ActualBand7PairReadAt.read_error
#print axioms XuGap.NativePair9ActualMarkedBinder947.actual_pair9_hmarked_from_band7
